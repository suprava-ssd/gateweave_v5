"""
gw_sim.py - GateWeave-Lite v4: packet-level discrete-event simulator (pure Python, Windows-safe).
Topology: R ToRs x HPR GPUs, A aggregation switches (packet spraying) + lateral agg-agg links.
Traffic : one MoE All-to-All Dispatch per "layer"; one token-expert copy = one 4 KB packet.
Detection / path-avoidance state PERSISTS across layers.

MODES (each an explicit, parameterised ABSTRACTION of the published mechanism, NOT the authors' code):
  lossless   RoCE + PFC (infinite buffer + pause counter); gray losses retransmitted after RTO
  taildrop   finite buffer, tail-drop, RTO retransmit
  trim       NDP / Ultra-Ethernet payload trimming + NACK retransmit (importance-agnostic)
  capacity   host-side capacity factor; cap_order = token (Switch/GShard) | weight (V-MoE BPR) | random
  mlt        MLT-style: priority classes by router rank, class-wise selective drop, bounded-loss tolerance (bl_p)
  besteffort OptiReduce / Celeris style: tail-drop, no retransmission, receiver stops at tb_factor x ideal CCT
  gateweave  gate-aware shedding (policy gate|slot|random) + optional z-test + lateral failover + stubs
Failure-handling modifiers (combine with lossless/trim):
  avoid='timeout'                endpoint learns a bad path from a timeout and avoids it (REPS / SHIFT / Varuna style)
  detect=True, avoid='ztest'     passive z-test at destination ToR, sources then avoid the path (SpraySense style)
  lg>0                           link-local retransmission on the failing link (LinkGuardian style)
  log_bytes>0                    per-operation completion-log write on the host link (Varuna style)
ASSUMPTIONS to declare: fixed RTO/NACK/gap timeouts, no congestion control, PFC abstracted, stubs 64 B, per-layer link reset,
contiguous expert->GPU placement, endpoint knowledge per source ToR.
"""
import heapq, math, random
from dataclasses import dataclass
import numpy as np

@dataclass
class Cfg:
    R:int=8; HPR:int=4; A:int=4
    bw:float=400e9; pkt:int=4096; hdr:int=64; prop:float=1e-6
    buf:int=256; q_lo:int=64; q_hi:int=192; xoff:int=200
    rto:float=500e-6; nack:float=20e-6; gap_to:float=30e-6
    mode:str="lossless"; policy:str="gate"
    failover:bool=True; zthr:float=3.09; mwin:int=40000; t_react:float=5e-6
    cap_factor:float=1.25; cap_order:str="token"
    gray_p:float=0.0; gray_link:tuple=(0,0)
    bl_p:float=0.10; tb_factor:float=1.5
    detect:bool=False; avoid:str="none"; avoid_delay:float=10e-6
    lg:int=0; lg_delay:float=3e-6; log_bytes:int=0

class Link:
    __slots__=("busy","bw","prop","ser_full")
    def __init__(s,bw,prop,pkt): s.busy=0.0; s.bw=bw; s.prop=prop; s.ser_full=pkt*8/bw
    def depth(s,t):
        d=s.busy-t
        return d/s.ser_full if d>0 else 0.0
    def send(s,t,size):
        st=t if t>s.busy else s.busy
        s.busy=st+size*8/s.bw
        return s.busy+s.prop

def make_traffic(rng, G, E, k, tpg, zipf_s):
    pop=1/np.arange(1,E+1)**zipf_s; pop=pop[rng.permutation(E)]
    T=G*tpg
    logit=np.log(pop)[None,:]+rng.gumbel(size=(T,E))
    idx=np.argpartition(-logit,k,axis=1)[:,:k]
    lg=np.take_along_axis(logit,idx,1)
    o=np.argsort(-lg,1); idx=np.take_along_axis(idx,o,1); lg=np.take_along_axis(lg,o,1)
    w=np.exp(lg-lg.max(1,keepdims=True)); w/=w.sum(1,keepdims=True)
    return idx,w

_TRACE_CACHE={}
def load_trace(path):
    path=str(path)
    if path not in _TRACE_CACHE:
        z=np.load(path,allow_pickle=False)
        _TRACE_CACHE[path]=dict(idx=z["idx"],w=z["w"].astype(np.float32),layers=z["layers"],E=int(z["E"]))
    return _TRACE_CACHE[path]

def make_traffic_trace(rng, trace, layer_i, G, tpg):
    li=layer_i%len(trace["layers"]); idx=trace["idx"][li]; w=trace["w"][li]
    T=G*tpg; N=idx.shape[0]
    rows=rng.choice(N,T,replace=(N<T))
    i2=idx[rows].astype(np.int64); w2=w[rows]
    o=np.argsort(-w2,1); i2=np.take_along_axis(i2,o,1); w2=np.take_along_axis(w2,o,1)
    return i2,w2

def build_packets(idx,w,G,E,tpg):
    T,k=idx.shape
    tok=np.repeat(np.arange(T),k); slot=np.tile(np.arange(k),T)
    src=tok//tpg; dst=(idx.reshape(-1)*G)//E
    ww=w.reshape(-1).astype(np.float64); keep=src!=dst; expf=idx.reshape(-1)
    tok,slot,src,dst,ww,exp=tok[keep],slot[keep],src[keep],dst[keep],ww[keep],expf[keep]
    prim=(slot==0)
    qs=np.quantile(ww[~prim],np.linspace(0,1,17)[1:-1])
    wq=np.searchsorted(qs,ww)
    return dict(tok=tok,slot=slot,src=src,dst=dst,w=ww,prim=prim,wq=wq,exp=exp,k=k)

class Sim:
    def __init__(s,cfg,seed):
        s.c=cfg; s.rng=random.Random(seed); c=cfg
        mk=lambda:Link(c.bw,c.prop,c.pkt); G=c.R*c.HPR
        s.hup=[mk() for _ in range(G)]; s.hdn=[mk() for _ in range(G)]
        s.U=[[mk() for _ in range(c.A)] for _ in range(c.R)]
        s.D=[[mk() for _ in range(c.R)] for _ in range(c.A)]
        s.L=[[mk() for _ in range(c.A)] for _ in range(c.A)]
        s.cnt=[[0]*c.A for _ in range(c.R)]; s.tot=[0]*c.R; s.active={}; s.avoid_t={}
    def reset_links(s):
        for l in s.hup+s.hdn: l.busy=0.0
        for grp in (s.U,s.D,s.L):
            for r in grp:
                for l in r: l.busy=0.0
    def avoided(s,r,a,d,t):
        c=s.c
        if c.avoid=='timeout':
            tt=s.avoid_t.get((r,a,d)); return tt is not None and t>=tt
        act=s.active.get((a,d)); return act is not None and t>=act+c.avoid_delay
    def admit(s,link,i,t,P,st):
        c=s.c; d=link.depth(t); m=c.mode
        if st['stub'][i]: return 'ok'
        if m in('lossless','capacity'):
            if d>c.xoff: st['pfc']+=1
            return 'ok'
        if m in('taildrop','besteffort'): return 'drop' if d>=c.buf else 'ok'
        if m=='trim': return 'trim' if d>=c.buf else 'ok'
        if m=='mlt':
            if P['prim'][i] or st['exempt'][i]: return 'trim' if d>=c.buf else 'ok'
            sl=int(P['slot'][i]); cls=1 if sl<=2 else (2 if sl<=4 else 3)
            if d>=c.buf: return 'trim'
            return 'mltdrop' if d>=(1.0,0.9,0.8,0.7)[cls]*c.buf else 'ok'
        if d>=c.q_lo and not P['prim'][i]:
            f=min(1.0,(d-c.q_lo)/(c.q_hi-c.q_lo))
            if c.policy=='gate': shed=(P['wq'][i] < f*16)
            elif c.policy=='slot': shed=(P['slot'][i] > 1+(P['k']-1)*(1-f))
            else: shed=(s.rng.random()<f)
            if shed: return 'shed'
        return 'trim' if d>=c.buf else 'ok'
    def run_layer(s,P,t0=0.0):
        c=s.c; n=len(P['src']); G=c.R*c.HPR; H=[]; seq=0
        st=dict(stub=[0]*n,exempt=[0]*n,state=[0]*n,pfc=0,retx=0,fin=[0.0]*G,lost=0,missing=set(),mlt_lost=0)
        src=P['src'].tolist(); dst=P['dst'].tolist(); tok=P['tok'].tolist(); prim=P['prim'].tolist()
        send_mask=[True]*n; deadline=None
        if c.mode=='besteffort':
            ideal=np.bincount(P['dst'],minlength=G).max()*c.pkt*8/c.bw
            deadline=t0+c.tb_factor*ideal+10e-6
        if c.mode=='capacity':
            E=int(P['exp'].max())+1; capv=c.cap_factor*n/E; seen=np.zeros(E)
            if c.cap_order=='weight': order=np.argsort(-P['w'],kind='stable').tolist()
            elif c.cap_order=='random': order=list(range(n)); s.rng.shuffle(order)
            else: order=list(range(n))
            for i in order:
                e=P['exp'][i]; seen[e]+=1
                if seen[e]>capv: send_mask[i]=False; st['state'][i]=2
        for i in np.argsort(np.array(tok),kind='stable').tolist():
            if not send_mask[i]: continue
            H.append((s.hup[src[i]].send(t0,c.pkt+c.log_bytes),seq,0,i)); seq+=1
        heapq.heapify(H); gl=c.gray_link
        def push(t,stage,i):
            nonlocal seq; heapq.heappush(H,(t,seq,stage,i)); seq+=1
        def handle_loss(t,i):
            st['lost']+=1
            if c.mode=='gateweave' and not prim[i]: push(t+c.gap_to,6,i)
            elif c.mode=='mlt' and not prim[i] and st['mlt_lost']+1<=c.bl_p*n:
                st['mlt_lost']+=1; push(t+c.gap_to,6,i)
            elif c.mode=='besteffort':
                st['state'][i]=2; st['missing'].add(dst[i])
            else: st['retx']+=1; push(t+c.rto,5,i)
        def do(link,i,t,nxt,lossy=False,ad=None):
            a=s.admit(link,i,t,P,st)
            if a=='drop': handle_loss(t,i); return
            if a=='trim': st['retx']+=1; push(t+c.nack,5,i); return
            if a=='mltdrop':
                st['lost']+=1
                if st['mlt_lost']+1<=c.bl_p*n: st['mlt_lost']+=1; push(t+c.gap_to,6,i)
                else: st['retx']+=1; push(t+c.nack,5,i)          # bound exhausted: fast retransmit (generous to the baseline)
                return
            if a=='shed': st['stub'][i]=1
            if lossy and c.gray_p>0:
                size=c.hdr if st['stub'][i] else c.pkt
                ok=False; tt=t
                for _ in range(1+c.lg):
                    if s.rng.random()>=c.gray_p: ok=True; break
                    if c.lg==0: break
                    link.send(tt,size); tt+=c.lg_delay
                if not ok:
                    if c.avoid=='timeout' and ad is not None:
                        key=(src[i]//c.HPR,ad[0],ad[1])
                        if key not in s.avoid_t: s.avoid_t[key]=t+c.rto+c.avoid_delay
                    handle_loss(t,i); return
                t=tt
            push(link.send(t,c.hdr if st['stub'][i] else c.pkt),nxt,i)
        aggof={}
        while H:
            t,_,stg,i=heapq.heappop(H)
            if stg==0:
                r=src[i]//c.HPR
                if c.avoid=='none': a=s.rng.randrange(c.A)
                else:
                    d0=dst[i]//c.HPR; cand=[x for x in range(c.A) if not s.avoided(r,x,d0,t)]
                    a=cand[s.rng.randrange(len(cand))] if cand else s.rng.randrange(c.A)
                aggof[i]=a; do(s.U[r][a],i,t,1)
            elif stg==1:
                a=aggof[i]; d=dst[i]//c.HPR; act=s.active.get((a,d)) if c.mode=='gateweave' else None
                if act is not None and t>=act:
                    b=(a+1)%c.A; aggof[i]=b; do(s.L[a][b],i,t,2)
                else: do(s.D[a][d],i,t,3,lossy=((a,d)==gl),ad=(a,d))
            elif stg==2:
                do(s.D[aggof[i]][dst[i]//c.HPR],i,t,3)
            elif stg==3:
                d=dst[i]//c.HPR; a=aggof[i]
                if (c.mode=='gateweave' and c.failover) or c.detect:
                    s.cnt[d][a]+=1; s.tot[d]+=1
                    if s.tot[d]>=c.mwin:
                        N=s.tot[d]; sd=math.sqrt(N/c.A*(1-1/c.A))
                        for aa in range(c.A):
                            if (N/c.A-s.cnt[d][aa])/sd>c.zthr and (aa,d) not in s.active:
                                s.active[(aa,d)]=t+c.t_react
                        s.cnt[d]=[0]*c.A; s.tot[d]=0
                do(s.hdn[dst[i]],i,t,4)
            elif stg==4:
                if deadline is not None and t>deadline:
                    st['state'][i]=2; st['missing'].add(dst[i])
                else:
                    st['state'][i]=2 if st['stub'][i] else 1
                    st['fin'][dst[i]]=max(st['fin'][dst[i]],t)
            elif stg==5:
                st['stub'][i]=0; st['exempt'][i]=1; push(s.hup[src[i]].send(t,c.pkt+c.log_bytes),0,i)
            elif stg==6:
                st['state'][i]=2; st['fin'][dst[i]]=max(st['fin'][dst[i]],t)
        if deadline is not None:
            for d in st['missing']: st['fin'][d]=max(st['fin'][d],deadline)
        state=np.array(st['state']); w=P['w']; full=state==1
        fin=np.array([f for f in st['fin'] if f>0])
        npm=~P['prim']; shed=(state==2)&npm
        tot_wq=np.bincount(P['wq'][npm],minlength=16).astype(float)
        shd_wq=np.bincount(P['wq'][shed],minlength=16).astype(float)
        swq=np.divide(shd_wq,tot_wq,out=np.zeros(16),where=tot_wq>0)
        return dict(cct=float(fin.max()-t0), p50=float(np.median(fin)-t0),
                    surv=float(full.mean()), mass=float(w[full].sum()/w.sum()),
                    prim_surv=float(full[P['prim']].mean()), retx=st['retx'], lost=st['lost'],
                    pfc=st['pfc'], npk=n, active=len(s.active)+len(s.avoid_t), swq=swq.tolist())

def run(mode,seed=0,zs=1.0,layers=1,tpg=256,E=64,k=8,trace=None,**kw):
    cfg=Cfg(mode=mode,**kw); G=cfg.R*cfg.HPR
    rng=np.random.default_rng(seed); sim=Sim(cfg,seed); res=[]
    for L in range(layers):
        if trace is not None:
            idx,w=make_traffic_trace(rng,trace,L,G,tpg); Ee=trace["E"]
        else:
            idx,w=make_traffic(rng,G,E,k,tpg,zs); Ee=E
        P=build_packets(idx,w,G,Ee,tpg)
        sim.reset_links(); res.append(sim.run_layer(P))
    return res
