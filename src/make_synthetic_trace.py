"""Creates traces/synthetic_zipf.npz in the SAME format as the real OLMoE trace (to test the pipeline without a GPU)."""
import numpy as np, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import gw_sim as gs
rng=np.random.default_rng(0); E,k=64,8; layers=[2,6,10,14]; N=40000
I=[];Wt=[]
for l in layers:
    idx,w=gs.make_traffic(rng,1,E,k,N,1.0+0.1*(l%3))
    I.append(idx.astype(np.int16)); Wt.append(w.astype(np.float16))
out=Path(__file__).parent.parent/"traces"/"synthetic_zipf.npz"
out.parent.mkdir(exist_ok=True)
np.savez_compressed(out,idx=np.stack(I),w=np.stack(Wt),layers=np.array(layers),E=E)
print("wrote",out)
