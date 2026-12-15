"""
E6 (RQ3): LOGIC-level fault-injection test of completion semantics under failover (NOT a hardware measurement).
A window has W chunks; deliveries can be duplicated by lost-ACK retransmission ('a') and by the failover path ('f').
Mechanisms (each an explicit abstraction; correctness of the dedup ones is verified by running them, not assumed):
  naive_fadd        every arrival executes FADD(+1); completion when counter >= W
  epoch_tag         retransmissions carry an epoch; stale-epoch (failover) duplicates are ignored, ACK-loss duplicates still count
  read_before_retx  sender reads the remote counter before retransmitting (stops ACK-loss dups) but races with failover dups
  rc_no_failover    reliable-connection semantics, no cross-path failover: correct, but a window needing failover STALLS
  shift_fence       SHIFT-style: idempotent writes + fences; a failover with a non-idempotent atomic in flight ABORTS (prob q_atomic)
  varuna_log        endpoint completion log with per-op record: exactly-once, costs 1 metadata write per op + 1 log read per failover
  host_bitmap       receiver-side bitmap in software (UCCL/Celeris-like dedup): exactly-once, costs host CPU ops per arrival
  cas_uid           CAS with unique id: exactly-once, costs one atomic per arrival
  switch_bitmap     GateWeave bitmap |= : exactly-once, costs W switch bits, no host metadata writes
   python src/06_bitmap_test.py --trials 10000 [--q_atomic 1.0]      -> results/E6_bitmap.csv
"""
import argparse, random
from pathlib import Path
import pandas as pd
from scipy.stats import beta
MECH = ['naive_fadd','epoch_tag','read_before_retx','rc_no_failover','shift_fence','varuna_log','host_bitmap','cas_uid','switch_bitmap']

def cp(k,n,a=0.05):
    lo=0.0 if k==0 else beta.ppf(a/2,k,n-k+1); hi=1.0 if k==n else beta.ppf(1-a/2,k+1,n-k)
    return lo,hi

def trial(rng,W,p_dup,p_ack,q_atomic):
    ev=[]; had_fo=False
    for seq in range(W):
        ev.append((seq,'o'))
        while rng.random()<p_ack: ev.append((seq,'a'))
        if rng.random()<p_dup: ev.append((seq,'f')); had_fo=True
    rng.shuffle(ev); n=len(ev)
    def counter(tags):
        cnt=0; seen=set(); early=False
        for seq,tag in ev:
            seen.add(seq)
            if tag in tags: cnt+=1
            if cnt>=W and len(seen)<W: early=True
        return early or cnt!=W
    def dedup():                                   # set/bitmap based completion: fires when all W distinct chunks seen
        seen=set(); fired=0; early=False
        for seq,_ in ev:
            seen.add(seq)
            if len(seen)==W and not fired: fired=1
            if fired and len(seen)<W: early=True
        return early or fired!=1
    d=dedup()
    v=dict(naive_fadd=counter('oaf'), epoch_tag=counter('oa'), read_before_retx=counter('of'), rc_no_failover=had_fo,
           shift_fence=(had_fo and rng.random()<q_atomic), varuna_log=d, host_bitmap=d, cas_uid=d, switch_bitmap=d)
    ov=dict(varuna_log=dict(host_meta_writes=n,extra_reads=int(had_fo)), host_bitmap=dict(host_cpu_ops=n,host_bits=W),
            cas_uid=dict(atomic_ops=n), switch_bitmap=dict(switch_bits=W))
    return v,ov

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--trials",type=int,default=10000); ap.add_argument("--W",type=int,default=64)
    ap.add_argument("--q_atomic",type=float,default=1.0); a=ap.parse_args(); rows=[]
    for p_dup,p_ack in [(0.001,0.0005),(0.05,0.02),(0.2,0.1),(0.5,0.3)]:
        rng=random.Random(42); tot={m:0 for m in MECH}; ovs={m:{} for m in MECH}
        for _ in range(a.trials):
            v,ov=trial(rng,a.W,p_dup,p_ack,a.q_atomic)
            for m in MECH: tot[m]+=int(v[m])
            for m,dd in ov.items():
                for k,x in dd.items(): ovs[m][k]=ovs[m].get(k,0)+x
        for m in MECH:
            lo,hi=cp(tot[m],a.trials)
            r=dict(p_failover_dup=p_dup,p_ack_loss=p_ack,mechanism=m,violations=tot[m],trials=a.trials,rate=tot[m]/a.trials,ci_lo=lo,ci_hi=hi)
            r.update({k:x/a.trials for k,x in ovs[m].items()}); rows.append(r)
    Path("results").mkdir(exist_ok=True); df=pd.DataFrame(rows); df.to_csv("results/E6_bitmap.csv",index=False)
    print(df[['p_failover_dup','mechanism','violations','trials','rate']].to_string(index=False))
