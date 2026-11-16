#!/usr/bin/env python3
"""predict.py -- PRINT THE PREDICTIONS AND COMPARE. With the corpus's OWN grades attached.

CO `161100Z`: *"So we can print a physics prediction then.... and compare"*

⛔⛔ THE RULE THIS FILE EXISTS TO ENFORCE: **NOT EVERY NUMBER IS A PREDICTION, AND THE CORPUS
  SAYS WHICH IS WHICH.** F11 grades `G_nat` a DEFINITION. F15's map to SM masses is COMPARISON.
  F17 marks two rows INVERSION-THEN-MATCH, where agreement is guaranteed by construction. A
  table that printed all of them as "predictions" would be the overclaim the whole stack is
  built to prevent. Every row below carries its grade.

⚑ Native columns are EXACT and come from the tops. Measured columns and sigmas come from the
  GATED benches in icosian-pf2, CALLED not restated (`131149Z`: a native cell CALLS the
  derivation that owns the claim).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PF = os.environ.get("ICOSIAN_PF2") or os.path.abspath(os.path.join(HERE, "..", "icosian-pf2"))
if not os.path.isdir(PF):
    raise SystemExit("icosian-pf2 not found at %r; set ICOSIAN_PF2." % PF)
if PF not in sys.path:
    sys.path.insert(0, PF)

from fractions import Fraction as F                                  # noqa: E402
from tops.top_coupling import TopCoupling, PHI, ONE                  # noqa: E402
from tops.top_mass import TopMass, MATTER, lam, gal, norm            # noqa: E402
from pf.exact import Q5                                              # noqa: E402

PHI_F = (1 + 5 ** 0.5) / 2


def rule(w=104):
    print("-" * w)


def row(q, native, grade, measured="", agree=""):
    print("  %-26s %-22s %-14s %-14s %s" % (q, native, measured, agree, grade))


# ------------------------------------------------------------------ NATIVE, EXACT
def native_block():
    print("\n=== WHAT THE ENGINE COMPUTES, EXACTLY -- no float, no measured input ===")
    print("  %-26s %-22s %-14s %-14s %s"
          % ("quantity", "native (exact)", "measured", "agreement", "GRADE (corpus's own)"))
    rule()
    t = TopCoupling()
    chis = t.sectors()
    t2 = [c for c in chis if (t.read(c) - Q5(2, 0) * PHI * PHI).is_zero()][0]

    row("Lambda = theta_dev", "10 ticks", "DEFINITION (F11)")
    row("kappa", "25 tick^2", "THEOREM as a number (F10)")
    row("kappa / Lambda", "5/2 ticks", "F10's own relation")
    row("tau_2 (spinor retention)", "2.phi^2", "THEOREM (R40 C2)")
    row("G_nat = kappa . tau_2", "%s tick^2" % t.G_nat_native(t2),
        "DEFINITION, NOT a prediction (F11)")
    rule()
    print("  ⚑ pi is ABSENT from every native cell: the tick closes at 30, so a full turn IS")
    print("    30 ticks and pi was only the radian conversion. 5, 10, 25, 5/2 are counts.")
    print("  ⚠ EXACT IS NOT HOSTED: N(50.phi^2) = 2500, not +-4^k.")
    print("  ⛔ F11 CALLS G_nat A DEFINITION. Printing it here does NOT make it a prediction.")

    print("\n=== F15 MASS SPECTRUM -- the mass IS a norm, m_d = sqrt|N(lambda_d)| ===")
    print("  %-8s %-14s %-14s %-10s %s" % ("plet", "lambda", "N(lambda)", "mass", "GRADE"))
    rule(70)
    tm = TopMass()
    for lbl, L in zip(MATTER, tm.lattice()):
        print("  %-8s %-14s %-14s %-10s %s"
              % (lbl, L, norm(L), tm.read(L), "THEOREM (F15, 'clean, no mass input')"))
    rule(70)
    print("  ⛔ MAPPING TO SPECIFIC SM MASSES IS **COMPARISON** -- the corpus says so:")
    print("     '12-state vector lattice vs 15-state chiral generation'.")


# ------------------------------------------------------------- PREDICTION vs MEASURED
def bench_block():
    print("\n=== PREDICTION vs MEASURED -- run live from the GATED benches ===")
    for mod in ("host/predictive_bench.py", "host/native_vs_sm.py"):
        r = subprocess.run([sys.executable, mod], cwd=PF, capture_output=True, text=True)
        tag = "PASS" if r.returncode == 0 else "rc=%d" % r.returncode
        print("\n  --- %s  [%s] ---" % (mod, tag))
        for line in r.stdout.splitlines():
            s = line.strip()
            if not s:
                continue
            if (("sigma" in s or "%" in s) and any(ch.isdigit() for ch in s)
                    and not s.startswith("[")):
                print("   " + s)
        if r.returncode != 0:
            print("   ⛔ BENCH DID NOT PASS -- numbers above are NOT to be used.")


def verdict():
    print("""
=== HOW TO READ THIS, AND THE PART I WILL NOT SOFTEN ===
 PREDICTS / SM IS SILENT  Koide Q = 2/3 exactly; m_mu/m_e and m_tau/m_e from delta = 2/9.
                          THE SM MAKES NO PREDICTION HERE -- its Yukawas are FREE -- and the
                          native route consumes NO MASS INPUT.
 DERIVES / SM ASSIGNS     N_c = 3 from the ramified prime of Q(sqrt-3); charge quantisation
                          from the three prime factors of the tick order.
 DEFINITION, NOT A        G_nat = kappa.tau_2. F11 says so in its own derivation row. Exact
 PREDICTION               and native in ticks -- still not a prediction.
 COMPARISON ONLY          the map from the {12,4,4,0} matter lattice to SM masses.
 ⛔ FAILS, AND CLEANLY    sin^2 theta_W = 1/phi^3 is 121.20 sigma out. The gate's own words:
                          A CATEGORY ERROR, NOT A BAD FIT -- the framework has NO ENERGY
                          SCALE, so anything that RUNS is outside it. That row carries a leak
                          detector: if it ever reads <10 sigma, an SM value has entered a
                          native cell.
 ⛔ PRINTED, NEVER SCORED sin^2 theta_W and Q_down are INVERSION-THEN-MATCH in F17's own
                          words. Agreement there is GUARANTEED BY CONSTRUCTION.

⚑⚑ AND THE FENCE IS WHAT MAKES ANY OF IT MEAN SOMETHING: native_vs_sm sets EVERY SM input to
   NONSENSE and requires EVERY native cell to stay BIT-IDENTICAL. Without it, "the framework
   predicts X" could be the SM's own number laundered through our code.
⚠ AGREEMENT DOES NOT VALIDATE. Where the SM is silent, "we predict and it does not" is a
  statement about SCOPE, not correctness.""")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "native"):
        native_block()
    if which in ("all", "bench"):
        bench_block()
    if which in ("all", "verdict"):
        verdict()
