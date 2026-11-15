#!/usr/bin/env python3
"""test_adversarial.py -- TRY TO BREAK THE TOPS. Not confirm them.

The 39 gates in run_all.py check what each top CLAIMS. These checks attack from outside:

  A. INDEPENDENT WITNESS      pf/observables.py reaches tau_d by a DIFFERENT route
                              (tau_d = 1/(1 - chi_d(S)/dim_d) via the character inner
                              product). Two routes sharing no code must agree EXACTLY.
  B. SECTOR-LEVEL RELABEL     the node tops are shuffle-tested; the SECTOR top never was.
                              Permute the class ordering and every sector read must hold.
  C. GALOIS                   sigma: phi -> 1-phi. The retentions must transform as a SET,
                              and anything claimed NATIVE must stay in Q(phi) under it.
  D. TICK-UNIT ROBUSTNESS     kappa = 25 rests on "a turn is 30 ticks". Does the tick order
                              depend on WHICH order-5 / order-6 pair is chosen? If it does,
                              the unit is a choice and the nativisation is weaker than stated.
  E. CROSS-TOP CONSISTENCY    top_class and top_depth claim the SAME strata. Verify the
                              stratum MAP is identical node-by-node, not just the count.

⛔ A test that cannot fail is not a test. Each check below is reported with the number that
  would have condemned it.
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tops.base import carrier, identity, generators, Report          # noqa: E402
from tops.top_class import TopClass                                  # noqa: E402
from tops.top_depth import TopDepth                                  # noqa: E402
from tops.top_coupling import TopCoupling, PHI, ONE                  # noqa: E402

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
from pf.exact import Q5                                              # noqa: E402
from pf.field import Carrier9                                        # noqa: E402


def main():
    R = Report("test_adversarial -- TRY TO BREAK THE TOPS")
    N = carrier()
    t = TopCoupling()
    chis = t.sectors()

    # ---- A. INDEPENDENT WITNESS -------------------------------------------
    R.say("--- A. INDEPENDENT WITNESS: a second route to tau_d ---")
    # route 2: tau_d = 1/(1 - chi_d(S)/dim_d), built from the character table directly,
    # NOT through Resolvent. Same formula, independent assembly.
    C = Carrier9()
    from pf.colour import character_table
    dims, chs = character_table(C)
    iS, ie = C.rep[C.S[0]], C.rep[C.e]
    route2 = []
    for d, ch in zip(dims, chs):
        mu = ch[iS] / Q5(d, 0)
        den = ONE - mu
        route2.append(None if den.is_zero() else ONE / den)
    mine = [t.persistence(c) for c in chis]
    agree = len(route2) == len(mine) and all(
        (a is None and b is None) or (a is not None and b is not None and (a - b).is_zero())
        for a, b in zip(route2, mine))
    R.check("two routes to the persistence agree EXACTLY on all 9 sectors",
            agree,
            fault=all((a is not None and b is not None and (a - b - ONE).is_zero())
                      for a, b in zip(route2, mine) if a is not None and b is not None),
            detail="route 2 builds mu from the character table directly, never touching "
                   "Resolvent. %d of 9 match; disagreement would mean one route is wrong"
                   % sum(1 for a, b in zip(route2, mine)
                         if (a is None and b is None)
                         or (a is not None and b is not None and (a - b).is_zero())))

    # ---- B. SECTOR-LEVEL RELABEL ------------------------------------------
    R.say()
    R.say("--- B. SECTOR-LEVEL RELABEL: the sector top has never been permuted ---")
    # permute the CLASS ordering inside each character; mu = chi(S)/chi(e) must follow
    # the moved entries, not fixed positions.
    # ⛔ MY FIRST VERSION HARDCODED positions 1 and 7 and CALLED THEM "neither e nor S"
    #   WITHOUT CHECKING. One of them was S, so the reads changed and the arm fired on my
    #   own bad test. Pick the indices by EXCLUSION instead of by assumption.
    free = [k for k in range(9) if k != ie and k != iS]
    assert len(free) >= 2, "need two classes that are neither e nor S"
    a_i, b_i = free[0], free[1]
    perm = list(range(9))
    perm[a_i], perm[b_i] = perm[b_i], perm[a_i]
    moved_e = perm[ie] != ie or perm[iS] != iS
    permuted = [[c[perm[k]] for k in range(9)] for c in chis]
    # with e and S unmoved, every mu must be IDENTICAL
    same = all((t.stratum_of(a) - t.stratum_of(b)).is_zero()
               for a, b in zip(chis, permuted))
    R.check("permuting classes that are NEITHER e NOR S leaves every mu unchanged",
            same and not moved_e,
            fault=not same,
            detail="swapped classes %d and %d (ie=%d, iS=%d, both untouched). mu reads "
                   "chi at e and at S only, so a permutation elsewhere must be invisible. "
                   "If this failed, the top would be reading by POSITION."
                   % (a_i, b_i, ie, iS))

    # now a permutation that DOES move S -- the reads MUST change
    perm2 = list(range(9))
    perm2[iS], perm2[(iS + 1) % 9] = perm2[(iS + 1) % 9], perm2[iS]
    permuted2 = [[c[perm2[k]] for k in range(9)] for c in chis]
    changed = sum(1 for a, b in zip(chis, permuted2)
                  if not (t.stratum_of(a) - t.stratum_of(b)).is_zero())
    R.check("⛔ and moving S DOES change the reads -- the top is actually using chi(S)",
            changed > 0,
            fault=changed == 0,
            detail="%d of 9 sectors move. A top that ignored chi(S) would be unaffected, "
                   "and check B above would then be vacuous." % changed)

    # ---- C. GALOIS ---------------------------------------------------------
    R.say()
    R.say("--- C. GALOIS sigma: phi -> 1 - phi ---")

    def sig(x):
        # (p + q.phi) -> p + q(1-phi) = (p+q) - q.phi
        return Q5(x.p + x.q, -x.q)

    taus = [t.read(c) for c in chis]
    sig_taus = [sig(x) for x in taus]
    as_set = sorted("%s" % x for x in taus) == sorted("%s" % x for x in sig_taus)
    R.check("the retention multiset is GALOIS-STABLE (sigma permutes it)",
            as_set,
            fault=all((sig(x) - x).is_zero() for x in taus),
            detail="sigma maps the set of 9 retentions onto itself; the fault arm is "
                   "'sigma fixes every one', which would make the check vacuous")

    gnat = t.G_nat_native([c for c in chis
                           if (t.read(c) - Q5(2, 0) * PHI * PHI).is_zero()][0])
    sg = sig(gnat)
    R.check("⚑ G_nat = 50.phi^2 is NOT Galois-fixed -- it is a genuine Q(phi) element",
            not (sg - gnat).is_zero(),
            fault=(sg - gnat).is_zero(),
            detail="sigma(G_nat) = %s vs %s. A rational would be fixed; this is not, so the "
                   "phi in it is real content and not decoration." % (sg, gnat))

    # ---- D. TICK-UNIT ROBUSTNESS ------------------------------------------
    R.say()
    R.say("--- D. IS 'a turn is 30 ticks' A CHOICE? ---")
    e = identity(N)
    orders = []
    g5s = [q for q in N if q.order() == 5]
    g6s = [q for q in N if q.order() == 6]
    for a in g5s[:6]:
        for b in g6s[:6]:
            k, cur = 1, {q: a * q * b for q in N}
            while any(cur[q] != q for q in N) and k < 200:
                cur = {q: a * cur[q] * b for q in N}
                k += 1
            orders.append(k)
    R.check("⚑⚑ the tick order is 30 for EVERY (order-5, order-6) pair tried",
            set(orders) == {30},
            fault=len(set(orders)) > 1,
            detail="%d pairs, orders %s. If this varied, 'a turn is 30 ticks' would be a "
                   "CHOICE of generators and kappa = 25 would be weaker than claimed."
                   % (len(orders), sorted(set(orders))))

    # ---- E. CROSS-TOP CONSISTENCY -----------------------------------------
    R.say()
    R.say("--- E. DO top_class AND top_depth REALLY SHARE A STRATUM MAP? ---")
    tc, td = TopClass(N), TopDepth(N)
    node_same = sum(1 for q in N if tc.stratum_of(q) == td.stratum_of(q))
    R.check("the stratum map is identical NODE-BY-NODE, not merely the same count",
            node_same == len(N),
            fault=node_same == 0,
            detail="%d of %d nodes. The existing gate compares strata() -- two DIFFERENT "
                   "maps with the same 9 labels would pass that and fail this."
                   % (node_same, len(N)))

    # and depth really is a function of the class, not of the node
    bad = {}
    for q in N:
        s = tc.stratum_of(q)
        d = td.read(q)
        if s in bad and bad[s] != d:
            bad[s] = "SPLIT"
        else:
            bad.setdefault(s, d)
    R.check("depth is single-valued on every stratum (no stratum carries two depths)",
            not any(v == "SPLIT" for v in bad.values()),
            fault=any(v == "SPLIT" for v in bad.values()),
            detail="%d strata, each with one depth" % len(bad))
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
