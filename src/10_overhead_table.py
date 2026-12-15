"""
RQ4: overhead comparison.  python src/10_overhead_table.py [--W 4096] [--k 8] [--windows 64]
GateWeave rows are COMPUTED. Rows for other systems contain ONLY facts stated in your literature review (verify each against the paper);
unknown quantities are left as 'not stated' - do NOT invent numbers.  Output: results/E_overhead_comparison.csv
"""
import argparse, pandas as pd
from pathlib import Path
ap=argparse.ArgumentParser(); ap.add_argument("--W",type=int,default=4096); ap.add_argument("--k",type=int,default=8); ap.add_argument("--windows",type=int,default=64)
ap.add_argument("--ports",type=int,default=32); a=ap.parse_args()
bits=a.W*a.windows; ctr=a.k*32*a.ports
R=[dict(mechanism="GateWeave (computed)",switch_state=f"bitmap {a.W} bits x {a.windows} windows = {bits} bits ({bits/8/1024:.1f} KiB); z-test counters {a.k} x 32 bit x {a.ports} ports = {ctr} bits",
        host_state="none beyond shim insertion",per_packet=f"4-byte shim = {4/4096:.2%} of a 4 KiB packet (+64 B stub when shed)",source="computed"),
   dict(mechanism="REPS",switch_state="none stated",host_state="under 25 bytes per connection",per_packet="entropy value recycling",source="your literature review (verify)"),
   dict(mechanism="Celeris",switch_state="none stated",host_state="20 bytes per QP NIC context; FPGA BRAM utilisation cut by over 63%",per_packet="offset-based DMA placement",source="your literature review (verify)"),
   dict(mechanism="Varuna",switch_state="none stated",host_state="completion log on requester and responder",per_packet="one inline completion-record write per non-idempotent operation (microsecond-scale)",source="your literature review (verify)"),
   dict(mechanism="ConWeave",switch_state="reorder queues in switch registers; capacity limited by ASIC SRAM (no figure stated)",host_state="none stated",per_packet="none stated",source="your literature review (verify)"),
   dict(mechanism="LinkGuardian",switch_state="switch memory buffers transmitted frames; dummy packets (no figure stated)",host_state="none",per_packet="dummy packets for tail ACKs",source="your literature review (verify)"),
   dict(mechanism="SpraySense",switch_state="per-upstream arrival counters at the destination leaf",host_state="none",per_packet="none (passive)",source="your literature review (verify)"),
   dict(mechanism="MLT",switch_state="commodity switch priority queues and ECN/RED; no extra state stated",host_state="library changes",per_packet="DSCP priority marking",source="your literature review (verify)"),
   dict(mechanism="OptiReduce",switch_state="none (user-space)",host_state="user-space transport state",per_packet="none stated",source="your literature review (verify)"),
   dict(mechanism="SHIFT",switch_state="none (user-space shim)",host_state="WQE copies, CQ handshakes",per_packet="fences",source="your literature review (verify)"),
   dict(mechanism="NDP / Ultra Ethernet trimming",switch_state="trimming plus a high-priority queue; no per-flow state",host_state="NACK handling",per_packet="trimmed header",source="general knowledge (verify)"),
   dict(mechanism="Capacity factor (Switch/GShard/V-MoE)",switch_state="none",host_state="per-expert counters per batch",per_packet="none",source="general knowledge (verify)")]
Path("results").mkdir(exist_ok=True); df=pd.DataFrame(R); df.to_csv("results/E_overhead_comparison.csv",index=False); print(df.to_string(index=False))
