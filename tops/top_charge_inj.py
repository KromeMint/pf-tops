#!/usr/bin/env python3
"""top_charge_inj.py -- THE INJECTABLE HALF OF top_charge.

  currency_additive   force f(xy) = f(x)+f(y)        -> the NOT-ADDITIVE gate
  ignore_phi_limb     drop the b-limb                -> the three-currency census
  belt_carries        order-4 belt reads nonzero     -> the `order | 30` predicate
  index_addressable   key on ENUMERATION POSITION    -> SHUFFLE

⛔⛔ THE PAIRING OF PLANT TO GATE IS ITSELF A CONTROL, AND I GOT IT WRONG FIRST.
  I aimed the SHUFFLE gate at `ignore_phi_limb` and it DID NOT FIRE. That plant corrupts the
  VALUE while staying CONTENT-DERIVED, and shuffle tests POSITION-INDEPENDENCE, not
  correctness. ⇒ SHUFFLE IS BLIND TO VALUE CORRUPTION BY CONSTRUCTION. Only a position-keyed
  plant can trip it. A gate aimed at a plant that cannot trip it is a control that cannot fire,
  dressed as one that can.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report, carrier, shuffle_invariant             # noqa: E402
from tops.top_charge import TopCharge, commutator_subgroup           # noqa: E402


def planted(site, nodes=None):
    t = TopCharge(nodes)
    t.plant(site)
    return t


def main():
    R = Report("top_charge_inj -- EVERY PLANT MUST BREAK THE TOP")
    N = carrier()
    clean = TopCharge(N)
    base = {q: clean.read(q) for q in N}
    base_bad = sum(1 for x in N for y in N if not clean.adds(x, y))

    R.check("the CLEAN top: currency NOT additive, and the order-4 belt reads ZERO",
            base_bad == 13140
            and all(base[q] == "ZERO" for q in N if q.order() == 4),
            fault=base_bad == 0,
            detail="%d of 14400 non-additive. Baseline, so a plant 'breaking' it means "
                   "something." % base_bad)

    t = planted("currency_additive", N)
    bad = sum(1 for x in N for y in N if not t.adds(x, y))
    R.check("PLANT currency_additive  hides the non-additivity entirely",
            bad == 0, fault=bad > 0,
            detail="%d of 14400 -- the plant forces additivity, so the gate that found "
                   "13,140 violations must now find none" % bad)

    t = planted("belt_carries", N)
    zeros = sum(1 for q in N if t.read(q) == "ZERO")
    R.check("PLANT belt_carries       breaks the `order | 30` predicate",
            zeros == 0, fault=zeros > 0,
            detail="the 30 order-4 seats now read as carrying currency; clean reads %d zeros"
                   % sum(1 for q in N if base[q] == "ZERO"))

    t = planted("ignore_phi_limb", N)
    moved = sum(1 for q in N if t.read(q) != base[q])
    R.check("PLANT ignore_phi_limb    collapses the golden currencies",
            moved > 0, fault=moved == 0,
            detail="%d of 120 seats change sector once the b-limb is dropped" % moved)

    R.check("⛔⛔ PLANT index_addressable DIES under shuffle -- and it is the ONLY one that can",
            not shuffle_invariant(lambda ns=None: planted("index_addressable", ns)),
            fault=shuffle_invariant(lambda ns=None: planted("index_addressable", ns)),
            detail="⚠ AND ignore_phi_limb SURVIVES shuffle (%s) despite being WRONG -- a "
                   "content-derived wrong answer is still position-independent. That is why "
                   "the gate/plant pairing is itself a control."
                   % shuffle_invariant(lambda ns=None: planted("ignore_phi_limb", ns)))

    # the structural result must not depend on any plant
    R.check("⚑ [2I,2I] = 120 is PLANT-INDEPENDENT -- it is a fact about the group",
            len(commutator_subgroup(N)) == 120,
            fault=len(commutator_subgroup(N)) == 1,
            detail="no fault site can move it; the perfectness result is not an artefact of "
                   "how this top reads currency")
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
