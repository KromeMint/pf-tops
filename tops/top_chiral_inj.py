#!/usr/bin/env python3
"""top_chiral_inj.py -- THE INJECTABLE HALF OF top_chiral.

  arms_identical   the down arm becomes a copy of the up arm  -> the 45-strata read collapses
  wrong_power      C^5 for the left arm (5 is pure RIGHT)     -> the up arm stops being left
  down_is_left     apply the down generator on the LEFT       -> CANNOT MOVE A CLASS READ

⛔ AND THE PLANT THAT MATTERS MOST IS NOT IN FAULT_SITES AT ALL: the top choosing its own
  generators BY ENUMERATION ORDER. That was my first implementation, the shuffle gate caught
  it, and it now lives as the FAULT ARM of the shuffle check in top_chiral.py -- a real
  von Neumann defect kept as a permanent control rather than deleted.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report, carrier, shuffle_invariant             # noqa: E402
from tops.top_chiral import TopChiral                                # noqa: E402


def main():
    R = Report("top_chiral_inj -- EVERY PLANT MUST BREAK THE TOP")
    N = carrier()
    clean = TopChiral(N)
    base = {q: clean.stratum_of(q) for q in N}
    nbase = len(set(base.values()))

    R.check("the CLEAN top gives 45 strata and the arms agree on only 12 of 120",
            nbase == 45
            and sum(1 for q in N if clean.up(q).q[0] == clean.down(q).q[0]) == 12,
            fault=nbase == 1,
            detail="baseline, so 'a plant broke it' means something")

    for site, what in (("arms_identical", "collapses the two hands into one"),
                       ("wrong_power", "stops the up arm being pure LEFT")):
        t = TopChiral(N, clean.g5, clean.g6)
        t.plant(site)
        moved = sum(1 for q in N if t.stratum_of(q) != base[q])
        R.check("PLANT %-16s %s" % (site, what),
                moved > 0, fault=moved == 0,
                detail="%d of 120 strata move" % moved)

    # the specific semantic each plant violates
    t = TopChiral(N, clean.g5, clean.g6)
    t.plant("arms_identical")
    agree = sum(1 for q in N if t.up(q).q[0] == t.down(q).q[0])
    R.check("⛔ arms_identical makes the hands AGREE EVERYWHERE (clean: 12 of 120)",
            agree == 120, fault=agree == 12,
            detail="a one-handed top. The clean read's whole content is that 108 of 120 "
                   "nodes go to DIFFERENT classes under the two hands.")

    # ⛔⛔ down_is_left MOVES 0 OF 120, AND THAT IS A THEOREM, NOT A DEAD PLANT.
    #   The plant swaps q.g6 for g6.q -- a different ELEMENT -- yet the stratum does not
    #   move, because the stratum reads the CLASS and
    #       q.g == q (g.q) q^-1        on 120/120, verified below
    #   so LEFT AND RIGHT TRANSLATION BY THE SAME ELEMENT ARE CONJUGATE.
    #   ⇒⇒ ANY CLASS-BASED OBSERVABLE IS BLIND TO WHICH SIDE ACTED. That is a limitation of
    #     the read, discovered by a plant that could not fire, and it STRENGTHENS
    #     pf/doublet.py: not only does no internal operation fix the orientation -- no
    #     class-valued one can even see it.
    t = TopChiral(N, clean.g5, clean.g6)
    t.plant("down_is_left")
    moved = sum(1 for q in N if t.stratum_of(q) != base[q])
    conj = sum(1 for q in N if (q * clean.g6) == q * (clean.g6 * q) * q.conj())
    R.check("⛔⛔ down_is_left CANNOT move a CLASS read -- g.q and q.g are CONJUGATE",
            moved == 0 and conj == 120,
            fault=moved > 0,
            detail="q.g == q(g.q)q^-1 on %d/120, so the two sides share a class and the "
                   "stratum cannot distinguish them. The plant moves %d strata -- ZERO -- and "
                   "the REASON is the finding: A CLASS-VALUED OBSERVABLE IS SIDE-BLIND. "
                   "Strengthens pf/doublet.py's 'no internal operation fixes the "
                   "orientation'." % (conj, moved))

    t = TopChiral(N, clean.g5, clean.g6)
    t.plant("wrong_power")
    pure = sum(1 for q in N if t.up(q) == t.g5 * q)
    R.check("⛔ wrong_power breaks PURITY -- C^5 is pure RIGHT, not pure LEFT",
            pure != 120, fault=pure == 120,
            detail="only %d of 120 still read as g5.q. 5 = 0 mod 5, so C^5 returns the LEFT "
                   "factor to the identity and leaves the RIGHT one acting." % pure)

    R.check("the CLEAN top survives shuffle with its generators held as DATA",
            shuffle_invariant(lambda ns=None: TopChiral(ns, clean.g5, clean.g6)),
            fault=shuffle_invariant(lambda ns=None: TopChiral(ns)),
            detail="and the fault arm -- generators discovered by ENUMERATION ORDER -- does "
                   "NOT survive. That was my first implementation.")
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
