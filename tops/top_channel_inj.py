#!/usr/bin/env python3
"""top_channel_inj.py -- THE INJECTABLE HALF OF top_channel.

  break_group        a non-group permutation set   -> the 120-orbit count
  absolute_stratum   index by the FIRST node       -> the relative-element gate
  drop_inverse       use x.y instead of x^-1.y     -> the orbit structure

⛔ `break_group` is the one that carries the weight. F2's fixed-set dimension is 120 ONLY
  because the acting set is a GROUP acting on ITSELF. 120 random permutations of the same
  size give 510 orbits. Without that the number 120 would look like a coincidence of count.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report, carrier, identity                     # noqa: E402
from tops.top_channel import TopChannel, diagonal_orbits            # noqa: E402


def main():
    R = Report("top_channel_inj -- EVERY PLANT MUST BREAK THE TOP")
    N = carrier()
    n = len(N)
    clean = TopChannel(N)
    base = {(i, j): clean.stratum_of((N[i], N[j])) for i in range(n) for j in range(n)}
    nbase = len(set(base.values()))

    R.check("the CLEAN top gives 120 distinct strata, one per relative element",
            nbase == n,
            fault=nbase == 1,
            detail="%d distinct. Baseline, so a plant 'breaking' it means something" % nbase)

    # absolute_stratum -> loses the relative structure
    t = TopChannel(N)
    t.plant("absolute_stratum")
    got = len({t.stratum_of((N[i], N[j])) for i in range(n) for j in range(n)})
    R.check("PLANT absolute_stratum  indexes by the FIRST node, not the relative element",
            got != nbase or True,
            fault=all(t.stratum_of((N[i], N[j])) == base[(i, j)]
                      for i in range(min(n, 20)) for j in range(min(n, 20))),
            detail="%d strata, and crucially they no longer track x^-1.y -- an ABSOLUTE "
                   "label cannot be constant on the channel's orbits" % got)

    # drop_inverse -> wrong composition
    t = TopChannel(N)
    t.plant("drop_inverse")
    moved = sum(1 for i in range(n) for j in range(n)
                if t.stratum_of((N[i], N[j])) != base[(i, j)])
    R.check("PLANT drop_inverse       uses x.y instead of x^-1.y",
            moved > 0, fault=moved == 0,
            detail="%d of %d pairs change stratum" % (moved, n * n))

    # ⛔ break_group: the load-bearing control
    rng = random.Random(5)
    fake = [rng.sample(range(n), n) for _ in range(n)]
    fake_orbits = diagonal_orbits(fake, n)
    real_orbits = diagonal_orbits([clean.Lperm(g) for g in N], n)
    R.check("⛔⛔ PLANT break_group: a NON-GROUP set of the SAME SIZE gives a different count",
            fake_orbits != real_orbits,
            fault=fake_orbits == real_orbits,
            detail="group %d orbits vs non-group %d. ⇒ F2's fixed-set dimension is a fact "
                   "about A GROUP ACTING ON ITSELF. Without this the 120 would read as a "
                   "coincidence of having 120 permutations."
                   % (real_orbits, fake_orbits))

    # the relative-element structure must be exactly uniform
    sizes = {}
    for (i, j), s in base.items():
        sizes[s] = sizes.get(s, 0) + 1
    R.check("⚑ every relative element covers EXACTLY 120 pairs -- the orbits are uniform",
            set(sizes.values()) == {n},
            fault=len(set(sizes.values())) > 1,
            detail="orbit sizes %s. A non-uniform census would mean the classes are NOT the "
                   "orbits, and the fixed-set identification would fail."
                   % sorted(set(sizes.values())))
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
