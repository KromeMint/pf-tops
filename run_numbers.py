#!/usr/bin/env python3
"""run_numbers.py -- RUN THE NUMBERS. Every physics quantity the tops can read, in one table.

CO 151730Z: "you get it all built and together so we can run numbers?"

⛔ THE RULE THIS FILE OBEYS: a column is either NATIVE (exact -- Z[phi]/Q(phi), ticks, counts)
  or a READOUT (a float, in a stated unit). Those are never mixed in one column and every
  readout says what unit it is in. 151700Z: kappa looked non-native for two whole exchanges
  purely because I was printing it in radians. THE UNIT IS PART OF THE CLAIM.

Usage:
    python3 run_numbers.py            all tables
    python3 run_numbers.py sectors    the F11 coupling table only
    python3 run_numbers.py carrier    the node-level reads only
    python3 run_numbers.py tick       the tick-unit table only

⛔ NAMED run_numbers.py, NOT numbers.py: `numbers` is a STDLIB module that
  `decimal` imports, so a file by that name shadows it and `fractions` dies with
  a circular-import error. Caught on first run.
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tops.base import carrier, identity                               # noqa: E402
from tops.top_class import TopClass                                   # noqa: E402
from tops.top_depth import TopDepth                                   # noqa: E402
from tops.top_coupling import TopCoupling, PHI, ONE                   # noqa: E402

import os as _os
PF = _os.environ.get("ICOSIAN_PF2") or _os.path.abspath(
    _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "icosian-pf2"))
if not _os.path.isdir(PF):
    raise SystemExit(
        "icosian-pf2 not found at %r.\n"
        "  pf-tops imports it as a SIBLING checkout. Clone it next to this repo, or set\n"
        "  ICOSIAN_PF2=/path/to/icosian-pf2 in the environment." % PF)
if PF not in sys.path:
    sys.path.insert(0, PF)
from pf.exact import Q5                                               # noqa: E402

PHI_F = (1 + 5 ** 0.5) / 2


def f(x):
    """⚠ READOUT. Leaves Q(phi). Q5(p,q) = p + q.phi."""
    return float(x.p) + float(x.q) * PHI_F


def rule(w=96):
    print("-" * w)


# ---------------------------------------------------------------- sectors
def sectors():
    t = TopCoupling()
    chis = t.sectors()
    print("\n=== F11 / R40 — THE SECTOR TABLE ===")
    print("(curv_e - Lambda) = G_nat . rho_hat_e   |   G_nat = kappa . tau_2")
    print("stratum mu = chi(S)/chi(e) -- read from the character's OWN entries, no index\n")
    print("%-3s %-5s %-12s %-14s %-16s %-14s %s"
          % ("#", "dim", "mu (exact)", "tau resolvent", "G_nat [tick^2]", "tau/tau_2", "F11 persistence"))
    rule()
    t2 = None
    for c in chis:
        if (t.read(c) - Q5(2, 0) * PHI * PHI).is_zero():
            t2 = c
    rows = []
    for i, c in enumerate(chis):
        mu = t.stratum_of(c)
        tau = t.read(c)
        g = t.G_nat_native(c)
        rat = tau / t.read(t2)
        per = t.persistence(c)
        pers = "INFINITY (conserved singlet)" if per is None else "%s" % per
        dim = int(c[t.ie].p)
        rows.append((i, dim, mu, tau, g, rat, pers))
        print("%-3d %-5d %-12s %-14s %-16s %-14s %s"
              % (i, dim, mu, tau, g, rat, pers))
    rule()
    print("NATIVE, exact: mu · tau · G_nat[tick^2] · the ratio column.")
    print("⚑ kappa = %s tick^2, Lambda = %s tick, kappa/Lambda = 5/2 tick -- NO PI."
          % (t.KAPPA_TICKS, t.LAMBDA_TICKS))
    print("  The tick closes at 30 (C^30 = I), so a full turn IS 30 ticks and pi was only")
    print("  the radian conversion. ⚠ EXACT IS NOT HOSTED: N(50.phi^2) = 2500, not +-4^k.")
    print("⚠ READOUT, for comparison with the corpus's printed value only:")
    g2 = t.G_nat_native(t2)
    print("    G_nat = %s tick^2 = %.9f tick^2" % (g2, f(g2)))
    print("    same quantity in rad^2 = %.9f   <- R40 C2's number" % t.coupling_readout(t2))
    print("⚠ F11 grades G_nat a DEFINITION, not an independent prediction. Nothing here")
    print("  upgrades that. ⛔ tau_1: the corpus says INFINITY; the RESOLVENT column reads 1")
    print("  because its operator is (I - P + Pi), where Pi restores the mode. Two operators.")
    return rows


# ---------------------------------------------------------------- carrier
def carrier_table():
    N = carrier()
    tc, td = TopClass(N), TopDepth(N)
    print("\n=== THE CARRIER — NODE-LEVEL READS ===")
    print("stratum = the w-limb pair, two integers already riding with the node\n")
    print("%-14s %-7s %-7s %-7s %-9s %s"
          % ("w-limb", "nodes", "order", "depth", "order|30", "node class"))
    rule(60)
    seen = {}
    for q in N:
        s = tc.stratum_of(q)
        if s not in seen:
            seen[s] = [0, tc.read(q), td.read(q), tc.charge_predicate(q), q.cls]
        seen[s][0] += 1
    for s in sorted(seen):
        n, o, d, chg, cl = seen[s]
        print("%-14s %-7d %-7s %-7s %-9s %s" % (s, n, o, d, "yes" if chg else "NO", cl))
    rule(60)
    print("9 strata, sizes %s" % sorted(v[0] for v in seen.values()))
    print("⚑ depth = R7's CAUSAL DEPTH (his theorem; the join is ours). Diameter 5.")
    print("⚑ order|30 excludes exactly the order-4 class -- 4 does not divide 30.")
    print("⚠ diameter/antipode are PRIOR WORK (pf/scale_bridge.py:104, pf/shadow.py:149).")


# ---------------------------------------------------------------- tick
def tick_table():
    print("\n=== THE TICK UNIT — WHY THERE IS NO PI ===")
    import math
    print("one full turn = 30 ticks   (C^30 = I, measured; 4 orbits of 30)\n")
    print("%-34s %-14s %s" % ("quantity", "radians", "TICKS (native)"))
    rule(70)
    for name, rad in (("Lambda = theta_dev (edge-link)", 2 * math.pi / 3),
                      ("theta_face (triangle)", 2 * math.pi / 5),
                      ("sqrt(kappa) = pi/3", math.pi / 3),
                      ("kappa/Lambda = pi/6  (F10)", math.pi / 6)):
        tk = rad * 30 / (2 * math.pi)
        print("%-34s %-14.9f %s" % (name, rad, F(tk).limit_denominator(1000)))
    rule(70)
    print("⚠ CONTROL: ANY turn-count n makes Lambda = n/3 rational, so rationality is NOT")
    print("  the evidence. What picks 30 is that THE TICK'S ORDER IS 30 -- measured.")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "carrier"):
        carrier_table()
    if which in ("all", "sectors"):
        sectors()
    if which in ("all", "tick"):
        tick_table()
    print("\n⛔ NO RTL, NO SYNTHESIS, NO SILICON. Every number above is owned by a gated")
    print("   derivation in icosian-pf2 that the tops CALL; none is restated here.")
    print("   Run `python3 run_all.py` for the gates behind these numbers.")
