#!/usr/bin/env python3
"""top_class_inj.py -- THE INJECTABLE HALF OF THE PAIR.

CO: "are you still building stating and injectible top versions as pairs for your things?"
This is the injectible half, and its only job is to make the stating half's gates EARN their
PASS by showing each one KILLS a deliberately broken top.

⛔⛔ WHY THIS FILE EXISTS AT ALL. rtl/tb_sieve72_core.sv compares the DUT against an inline
  reference and would print MISMATCH if the DUT were wrong -- but NOBODY HAS EVER SHOWN IT FIRE.
  That is a ritual, not a test, and it shipped to silicon that way. Every top here carries named
  fault sites and this bench trips each one.

⇒ A TOP IS NOT ACCEPTED UNTIL ITS TWIN HAS BEEN SHOWN TO FAIL.

=== WHAT EACH PLANT CORRUPTS, AND WHICH GATE MUST CATCH IT ===
  stratum_from_vector  read a VECTOR limb instead of the w-limb      -> order read breaks
  stratum_drop_phi     keep w_a, discard the phi part of the limb    -> strata collapse
  value_shift          return a neighbouring stratum's value         -> order read breaks
  index_addressable    ⛔ key the stratum on ENUMERATION POSITION    -> SHUFFLE must kill it

⛔ EVERY PLANT CORRUPTS A VALUE OR A SOURCE, NEVER A POSITION IN AN ARGUMENT LIST -- 151035Z,
  where a rotated-triple fault arm could not fire because J is symmetric in A,B,C.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report, shuffle_invariant, carrier          # noqa: E402
from tops.top_class import TopClass                               # noqa: E402


def planted(site, nodes=None):
    t = TopClass(nodes)
    t.plant(site)
    return t


def main():
    R = Report("top_class_inj -- EVERY PLANT MUST BREAK THE TOP")
    nodes = carrier()
    clean = TopClass(nodes)

    # ---- the clean top is right, so "broken" means something ----
    R.check("the CLEAN top reads element order correctly on 120/120",
            all(clean.read(q) == q.order() for q in nodes),
            fault=all(clean.read(q) != q.order() for q in nodes),
            detail="the baseline. Without this, a plant 'breaking' the top proves nothing")

    # ---- each plant must break the ORDER read ----
    for site in ("stratum_from_vector", "stratum_drop_phi", "value_shift"):
        t = planted(site, nodes)
        wrong = sum(1 for q in nodes if t.read(q) != q.order())
        R.check("PLANT %-20s breaks the order read" % site,
                wrong > 0,
                fault=wrong == 0,
                detail="%d of 120 nodes now read the wrong order" % wrong)

    # ---- the strata count: which plants disturb the stratification itself ----
    for site, expect_change in (("stratum_from_vector", None),
                                ("stratum_drop_phi", None)):
        t = planted(site, nodes)
        n = len(t.census())
        R.say("    %-20s -> %d strata (clean = 9)" % (site, n))

    # ---- ⛔ THE ONE THAT MATTERS: the von Neumann plant must die under shuffle ----
    R.check("⛔⛔ PLANT index_addressable DIES under shuffle invariance",
            not shuffle_invariant(lambda ns=None: planted("index_addressable", ns)),
            fault=shuffle_invariant(lambda ns=None: planted("index_addressable", ns)),
            detail="a top keyed on enumeration POSITION cannot survive a permuted carrier. "
                   "This is the whole architecture's load-bearing check.")

    # ---- and the clean top must SURVIVE the same test ----
    R.check("the CLEAN top SURVIVES shuffle invariance",
            shuffle_invariant(lambda ns=None: TopClass(ns)),
            fault=not shuffle_invariant(lambda ns=None: TopClass(ns)),
            detail="content-addressed, so it cannot notice the shuffle happened")

    R.say()
    R.say("  ⛔ NOTE ON THE DETECTOR ITSELF, 151519Z: the first version of the")
    R.say("     index_addressable plant returned a stratum key that did not exist, so every")
    R.say("     read came back None -- and `None == None` on all 120 PASSED the invariance")
    R.say("     test. A top that had stopped answering scored full marks. shuffle_invariant")
    R.say("     now REJECTS a degenerate output, and the plant returns real values chosen by")
    R.say("     position. ⇒ A CONSTANT IS TRIVIALLY INVARIANT; INVARIANCE ALONE IS NOT A TEST.")
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
