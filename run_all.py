#!/usr/bin/env python3
"""run_all.py -- the whole stack, stating tops AND their injectable twins.

⛔ THE RULE THIS RUNNER ENFORCES: a stating top is not accepted unless its twin ran and
  PASSED -- meaning every planted fault actually broke something. A green stating top with
  no twin, or with a twin that never fired, is a ritual.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAIRS = [("tops/top_class.py", "tops/top_class_inj.py"),
         ("tops/top_depth.py", "tops/top_depth_inj.py"),
         ("tops/top_coupling.py", "tops/top_coupling_inj.py"),
         ("tops/top_retention.py", "tops/top_retention_inj.py"),
         ("tops/top_chiral.py", "tops/top_chiral_inj.py"),
         ("tops/top_mass.py", "tops/top_mass_inj.py"),
         ("tops/top_charge.py", "tops/top_charge_inj.py"),
         ("tops/top_channel.py", "tops/top_channel_inj.py")]


def run(rel):
    r = subprocess.run([sys.executable, os.path.join(HERE, rel)],
                       capture_output=True, text=True, cwd=HERE)
    last = [l for l in r.stdout.splitlines() if "PASS " in l and "FAIL " in l]
    return r.returncode, (last[-1].strip() if last else "NO SUMMARY LINE"), r.stdout + r.stderr


bad = 0
print("=== pf-tops :: STATING / INJECTABLE PAIRS ===")
for stating, inj in PAIRS:
    rc_s, sum_s, out_s = run(stating)
    rc_i, sum_i, out_i = run(inj)
    ok = (rc_s == 0 and rc_i == 0)
    if not ok:
        bad += 1
    print("\n  %-26s rc=%d  %s" % (os.path.basename(stating), rc_s, sum_s))
    print("  %-26s rc=%d  %s" % (os.path.basename(inj), rc_i, sum_i))
    print("  PAIR %s" % ("ACCEPTED -- twin fired on every planted site" if ok
                         else "⛔ REJECTED"))
    if not ok:
        print(out_s[-1500:])
        print(out_i[-1500:])

print("\n=== %d pair(s), %d rejected ===" % (len(PAIRS), bad))
print("PF_TOPS_%s" % ("VERIFIED" if bad == 0 else "FAIL"))
sys.exit(1 if bad else 0)
