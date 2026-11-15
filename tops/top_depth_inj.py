#!/usr/bin/env python3
"""top_depth_inj.py -- THE INJECTABLE HALF OF top_depth.

Each named fault site is tripped and must break a DIFFERENT gate, because a plant that only
breaks the gate it was designed for proves nothing about the others.

  break_class_function  per-NODE value not constant on the class -> the CLASS-FUNCTION gate
  off_by_one            every depth +1                           -> the CENSUS gate
  collapse              one constant depth                       -> SHUFFLE (as DEGENERATE)

⛔ `collapse` is the one worth staring at: a constant IS shuffle-invariant in the naive sense.
  It is caught only because shuffle_invariant rejects a degenerate output -- a rule added at
  151519Z after a plant returning None for all 120 passed the invariance test outright.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report, shuffle_invariant, carrier, identity   # noqa: E402
from tops.top_depth import TopDepth                                  # noqa: E402


def planted(site, nodes=None):
    t = TopDepth(nodes)
    t.plant(site)
    return t


def main():
    R = Report("top_depth_inj -- EVERY PLANT MUST BREAK THE TOP")
    nodes = carrier()
    clean = TopDepth(nodes)
    truth = {q: clean.read(q) for q in nodes}

    R.check("the CLEAN top gives the diameter-5 census",
            sorted(set(truth.values())) == [0, 1, 2, 3, 4, 5],
            fault=sorted(set(truth.values())) == [0],
            detail="baseline, so that 'a plant broke it' means something")

    # off_by_one -> census gate
    t = planted("off_by_one", nodes)
    cen = {}
    for q in nodes:
        d = t.read(q)
        cen[d] = cen.get(d, 0) + 1
    R.check("PLANT off_by_one           breaks the DEPTH CENSUS",
            dict(sorted(cen.items())) != {0: 1, 1: 12, 2: 32, 3: 42, 4: 32, 5: 1},
            fault=dict(sorted(cen.items())) == {0: 1, 1: 12, 2: 32, 3: 42, 4: 32, 5: 1},
            detail="census became %s" % dict(sorted(cen.items())))

    # break_class_function -> class-function gate
    t = planted("break_class_function", nodes)
    bad = 0
    for q in nodes:
        v = t.read(q)
        for g in nodes[:30]:
            if t.read(g * q * g.conj()) != v:
                bad += 1
    R.check("PLANT break_class_function breaks CLASS-FUNCTION-NESS",
            bad > 0, fault=bad == 0,
            detail="%d violations appear (clean top has 0)" % bad)

    # collapse -> shuffle, as DEGENERATE
    R.check("⛔⛔ PLANT collapse is caught by SHUFFLE as DEGENERATE",
            not shuffle_invariant(lambda ns=None: planted("collapse", ns)),
            fault=shuffle_invariant(lambda ns=None: planted("collapse", ns)),
            detail="a CONSTANT is invariant under any permutation. It is rejected only "
                   "because a top that says nothing must not pass -- the 151519Z rule.")

    R.check("the CLEAN top SURVIVES shuffle",
            shuffle_invariant(lambda ns=None: TopDepth(ns)),
            fault=not shuffle_invariant(lambda ns=None: TopDepth(ns)),
            detail="content-addressed")
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
