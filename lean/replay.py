"""Run in a fresh copy with the Lean 4.35 tools on PATH."""
from pathlib import Path
import subprocess as sp
import os
import sys
os.chdir(Path(__file__).resolve().parent)
os.environ.update(LEAN_NUM_THREADS="1", LEAN_PATH=str(Path.cwd()))
def run(*args, out=None):
    proc=sp.run(args,stdout=out or sp.PIPE,check=True,
                creationflags=0x4000 if os.name=="nt" else 0)
    if out is None:
        txt=proc.stdout.decode()
        print(txt,flush=True)
        return txt

version=run("lean","--version")
if "4.35.0" not in version:
    sys.exit("Use Lean 4.35.0")
for name in ("StripRecurrence","NegativeWeights","BoundaryFacts","Check"):
    msg=run("lean","-j1","-DwarningAsError=true","-o",name+".olean",name+".lean")
names=[line.split()[-1] for line in Path('Check.lean').read_text().splitlines()
       if line.startswith("#print axioms")]
if len(names)!=22 or msg.count("does not depend on any axioms")!=22:
    sys.exit("Axiom check failed")
run("leanchecker","--fresh","Check")
with open("proofs.ndjson","wb") as f:
    run("leanexport","NegativeWeights","BoundaryFacts","--",*names,out=f)
run("leanchecker","--from-export","proofs.ndjson")
run("nanoda_bin","nanoda.json")
print("Replay complete")
