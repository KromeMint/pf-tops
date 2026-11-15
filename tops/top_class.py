#!/usr/bin/env python3
"""top_class.py -- THE STRATUM READ. Everything else keys off this one.

THE WHOLE TOP, IN ONE LINE: a node's conjugacy class IS its w-limb pair. Two integers that are
already riding with the node. Nothing is computed; the datum states its own class.

=== WHY THE W-LIMB AND NOT SOMETHING ELSE ===
Measured 151041Z (pf/holotop.py): 2I has EXACTLY NINE conjugacy classes, sizes
[1,1,12,12,12,12,20,20,30], and THE W-LIMB IS A COMPLETE CLASS INVARIANT -- nine limbs for nine
classes, and it SEPARATES them (both halves needed; nine-for-nine is only an invariant if it
separates). pf/selftest.py:142 independently gates the nine classes "by the group op".
⚠ pf/carrier.py's `cls` property is a COARSER 4-valued node class (`3 if w_b else 2-|w_a|`,
  M132). This top is the FINER 9-valued one. They are different stratifications of the same
  limb and must not be confused; both are exposed below.

=== WHAT THE STRATUM CARRIES ===
ELEMENT ORDER. pf/selftest.py gates "class read FROM OWN LIMBS determines element order,
120/120, NO TABLE". Here the stratum->order map is DERIVED AT IMPORT by measuring one
representative per class with the group op -- declared as a search, exactly as pf/word.py
declares its BFS. It is never typed in.
⇒ And the order is what the physics wants: `order | 30` is the CHARGE PREDICATE (the three
  currencies are the three prime factors of the tick order, pf/currency.py:129), and 4 does NOT
  divide 30, which is why the order-4 Clifford class sits outside the currency structure.

=== IS A 9-ENTRY SELECT A NAME->PLACE TABLE? ===
⛔ IT IS, UNLESS THE DATUM CHOOSES ITS OWN CLASS. rtl/zshadow.sv:21 states the test: "the shell
  is COMPUTED FROM THE PAIR, not looked up from a name." Here `stratum_of` reads the datum's own
  limbs and `read()` REFUSES an integer. The mechanical check is shuffle invariance, and the
  injectable twin plants the von Neumann defect deliberately so the check is shown to kill it.

⚠ DECLARED: exact Z[phi] integer limbs. No float. No mass, no energy, no mass-energy
  equivalence, no SM token. NO RTL, NO SYNTHESIS, NO SILICON.
⛔ NO NEW PHYSICS. This makes a gated result STRUCTURAL; it does not restate a derivation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, shuffle_invariant, index_is_rejected   # noqa: E402
from tops.base import carrier, identity                                   # noqa: E402


class TopClass(Top):
    name = "top_class"
    owns = ("pf/holotop.py 151041Z (w-limb is a COMPLETE class invariant, 9<->9) ; "
            "pf/selftest.py:142 (exactly 9 conjugacy classes by the group op)")

    FAULT_SITES = (
        "stratum_from_vector",   # read a VECTOR limb instead of the w-limb
        "stratum_drop_phi",      # keep only w_a, discard the phi part of the limb
        "value_shift",           # return a neighbouring stratum's value
        "index_addressable",     # ⛔ THE VON NEUMANN PLANT: key on enumeration position
    )

    def __init__(self, nodes=None):
        Top.__init__(self, nodes)
        # DERIVED AT IMPORT, never typed: one representative per stratum, order by the group op.
        self._order = {}
        for q in self.nodes:
            s = self._clean_stratum(q)
            if s not in self._order:
                self._order[s] = q.order()

    # ---- the stratum IS the w-limb: two integers already riding with the node ----
    def _clean_stratum(self, q):
        return q.q[0]

    def stratum_of(self, q):
        if self.planted("index_addressable"):
            # ⛔ THE VON NEUMANN PLANT: a name for a place. It returns a REAL stratum key,
            #   chosen by ENUMERATION POSITION. 151519Z my first version returned a junk key
            #   so every value came back None -- and `None == None` on all 120 PASSED the
            #   invariance test. A top that had stopped answering scored full marks.
            #   The plant must stay inside the legal value set to actually test the detector.
            ks = sorted(self._order)
            return ks[self.nodes.index(q) % len(ks)]
        if self.planted("stratum_from_vector"):
            return q.q[1]
        if self.planted("stratum_drop_phi"):
            return (q.q[0][0], 0)
        return self._clean_stratum(q)

    def value_of(self, s):
        if self.planted("value_shift"):
            ks = sorted(self._order)
            if s in self._order:
                return self._order[ks[(ks.index(s) + 1) % len(ks)]]
        return self._order.get(s)

    # ---- what the stratum additionally carries, exposed for composition ----
    def node_class(self, q):
        """pf/carrier.py's COARSE 4-valued class. Different stratification, same limb."""
        return q.cls

    def charge_predicate(self, q):
        """`order | 30` -- the currency condition. pf/currency.py:129 owns this."""
        o = self.read(q)
        return o is not None and 30 % o == 0


def main():
    R = Report("top_class -- THE STRATUM READ")
    nodes = carrier()
    t = TopClass(nodes)

    cen = t.census()
    R.say("  strata (w-limb -> node count): %s" % cen)
    R.check("EXACTLY NINE strata, sizes [1,1,12,12,12,12,20,20,30]",
            len(cen) == 9 and sorted(cen.values()) == [1, 1, 12, 12, 12, 12, 20, 20, 30],
            fault=_is_class_function(nodes, lambda q: q.q[1]),
            detail="%d strata. ⛔ THE FAULT ARM IS NOT A COUNT -- the vector limb ALSO takes "
                   "%d values, so counting cannot tell them apart. It asks whether the limb "
                   "is CONSTANT ON CONJUGACY CLASSES, which the w-limb is and the vector "
                   "limb is not." % (len(cen), len({q.q[1] for q in nodes})))

    orders = {}
    for q in nodes:
        orders.setdefault(t.read(q), 0)
        orders[t.read(q)] += 1
    R.say("  element order census: %s" % dict(sorted(orders.items())))
    R.check("the stratum determines ELEMENT ORDER on 120/120, orders {1,2,3,4,5,6,10}",
            all(t.read(q) == q.order() for q in nodes)
            and sorted(orders) == [1, 2, 3, 4, 5, 6, 10],
            fault=all(t.read(q) == q.order() + 1 for q in nodes),
            detail="order read from the stratum == order by the group op, every node")

    R.check("⛔ the top REFUSES an integer -- an index is a name for a place",
            index_is_rejected(t),
            fault=not index_is_rejected(t),
            detail="read(0) must raise TopError")

    R.check("⛔⛔ SHUFFLE INVARIANT -- the von Neumann detector",
            shuffle_invariant(lambda ns=None: TopClass(ns)),
            fault=shuffle_invariant(lambda ns=None: _planted(ns)),
            detail="permute the carrier, every read unchanged ; the fault arm is the SAME top "
                   "with 'index_addressable' planted, which MUST die under shuffle")

    # the charge predicate, which is what the physics actually wants from this stratum
    q4 = [q for q in nodes if q.order() == 4]
    ok = [q for q in nodes if t.charge_predicate(q)]
    R.check("⚑ `order | 30` selects every node EXCEPT the order-4 class (4 does not divide 30)",
            len(ok) == 120 - len(q4) and all(not t.charge_predicate(q) for q in q4),
            fault=all(t.charge_predicate(q) for q in nodes),
            detail="%d of 120 satisfy order|30 ; the %d order-4 nodes do not -- the same 4 that "
                   "makes quark charge RELATIVE" % (len(ok), len(q4)))
    return R.done()


def _is_class_function(nodes, f):
    """Is f constant on conjugacy classes? The real test of a class invariant -- a value
    count is not one, which 151519Z proved when the vector limb matched the w-limb's 9."""
    for q in nodes:
        v = f(q)
        for g in nodes:
            if f(g * q * g.conj()) != v:
                return False
    return True


def _planted(ns=None):
    p = TopClass(ns)
    p.plant("index_addressable")
    return p


if __name__ == "__main__":
    sys.exit(main())
