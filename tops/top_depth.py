#!/usr/bin/env python3
"""top_depth.py -- CAUSAL DEPTH, READ OFF THE SAME STRATUM. This top exists to prove COMPOSITION.

top_class established that a node's conjugacy class IS its w-limb. This top adds NO new
stratification: it consumes top_class's stratum and returns a different physical quantity from
it. That is the composition law of the architecture --

    TOPS COMPOSE BY STRATUM, NOT BY VALUE.

If tops composed by value, each would have to re-derive where it is. By composing on the stratum,
the second read costs nothing the first did not already pay.

=== WHAT THE QUANTITY IS, AND WHOSE IT IS ===
The Cayley distance from the identity on S = the 12 neighbours of e. Measured 151041Z
(pf/holotop.py): DIAMETER 5, census {0:1, 1:12, 2:32, 3:42, 4:32, 5:1}, and the unique element
at distance 5 is -e, the antipode.
⚠ ⛔ THE DIAMETER AND THE ANTIPODE ARE PRIOR WORK, NOT THIS TOP'S FINDING --
  pf/scale_bridge.py:104 gates the exact census with its own firing fault arm, and
  pf/shadow.py:149 states the antipode claim STRONGER (eccentricity exactly 5 for all 30 belt
  seats). Re-read here because this top rests on it; not discovered here.
⚑ AND THE CORPUS NAMES WHAT IT IS: "diameter 5 = CAUSAL DEPTH OF THE TEMPORAL FIELD"
  (host/tg_relaxation_twobody.py:14) and R7, quoted at rtl/gen_zprop9.py:13 -- "GRAPH DIAMETER 5
  (THE CAUSAL DEPTH, R7)". ⇒ THE DEPTH IS HIS THEOREM. What this top does is make it a READ.
⛔ NO DYNAMICAL CLAIM. Nothing here says a system EVOLVES along that depth.

=== WHY THE STRATUM DETERMINES IT -- THE LOAD-BEARING PREMISE ===
S is CONJUGATION-CLOSED (pf/selftest.py and pf/field.py:23 state it STRONGER: S is a SINGLE
conjugacy class), so the Cayley metric is conjugation-invariant and the distance from e is a
CLASS FUNCTION. That is WHY a class label suffices and no per-node search is needed at read time.
⛔⛔ DO NOT READ THAT AGAINST pf/evolve.py:118, which gates "THE TICK DOES **NOT** PRESERVE CLASS
  FUNCTIONS". Different statements about different objects: here, ONE FUNCTION is constant on
  classes; there, an OPERATOR fails to map class functions to class functions. This top leans on
  S and the Cayley graph, NEVER on C.

⚠ DECLARED: integer distances and exact Z[phi] limbs. No float. No mass, no energy, no
  mass-energy equivalence, no SM token. NO RTL, NO SYNTHESIS, NO SILICON.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, shuffle_invariant, index_is_rejected  # noqa: E402
from tops.base import carrier, identity, generators                      # noqa: E402
from tops.top_class import TopClass                                      # noqa: E402


class TopDepth(Top):
    name = "top_depth"
    owns = ("pf/scale_bridge.py:104 (diameter 5 + census, PRIOR) ; pf/shadow.py:149 (antipode, "
            "PRIOR, stronger) ; R7 via host/tg_relaxation_twobody.py:14 (causal depth, CORPUS)")

    FAULT_SITES = (
        "break_class_function",   # return a per-NODE value that is not constant on the class
        "off_by_one",             # every depth +1
        "collapse",               # one constant depth for everything
    )

    def __init__(self, nodes=None):
        Top.__init__(self, nodes)
        self._cls = TopClass(self.nodes)           # COMPOSE: reuse the stratum, do not re-derive
        e = identity(self.nodes)
        S = generators(self.nodes)
        # the one search, at import, declared: BFS on the Cayley graph. pf/word.py does the same.
        dist, frontier = {e: 0}, [e]
        while frontier:
            nxt = []
            for q in frontier:
                for s in S:
                    r = q * s
                    if r not in dist:
                        dist[r] = dist[q] + 1
                        nxt.append(r)
            frontier = nxt
        self._node_dist = dist
        # collapse to the STRATUM -- legitimate only because distance is a class function,
        # which top_depth gates below rather than assuming.
        self._depth = {}
        for q in self.nodes:
            self._depth.setdefault(self._cls.stratum_of(q), dist[q])

    def stratum_of(self, q):
        return self._cls.stratum_of(q)             # ⚑ THE SAME STRATUM. No new stratification.

    def value_of(self, s):
        if self.planted("collapse"):
            return 0
        d = self._depth.get(s)
        if d is None:
            return None
        if self.planted("off_by_one"):
            return d + 1
        return d

    def read(self, q):
        if self.planted("break_class_function"):
            from tops.base import Icosian, TopError
            if not isinstance(q, Icosian):
                raise TopError("a top takes a DATUM")
            return self._node_dist[q] if q.q[1][0] >= 0 else self._node_dist[q] + 1
        return Top.read(self, q)


def main():
    R = Report("top_depth -- CAUSAL DEPTH BY COMPOSITION")
    nodes = carrier()
    t = TopDepth(nodes)
    cls = TopClass(nodes)

    cen = {}
    for q in nodes:
        d = t.read(q)
        cen[d] = cen.get(d, 0) + 1
    R.say("  depth census: %s" % dict(sorted(cen.items())))
    R.check("depth census === {0:1,1:12,2:32,3:42,4:32,5:1}, DIAMETER 5 (⚠ PRIOR: "
            "pf/scale_bridge.py:104)",
            dict(sorted(cen.items())) == {0: 1, 1: 12, 2: 32, 3: 42, 4: 32, 5: 1},
            fault=max(cen) == 1,
            detail="re-measured here because this top rests on it; NOT discovered here")

    # ⛔ THE LOAD-BEARING PREMISE, GATED NOT ASSUMED
    bad = 0
    for q in nodes:
        v = t.read(q)
        for g in nodes[:30]:
            if t.read(g * q * g.conj()) != v:
                bad += 1
    R.check("⛔ DEPTH IS A CLASS FUNCTION -- this is WHY the stratum suffices",
            bad == 0,
            fault=_break_is_class_function(nodes),
            detail="%d violations over 120 nodes x 30 conjugators ; the fault arm is the SAME "
                   "check on a top with 'break_class_function' planted" % bad)

    R.check("⚑⚑ COMPOSITION: top_depth adds NO stratification -- same strata as top_class",
            t.strata() == cls.strata() and len(t.strata()) == 9,
            fault=t.strata() != cls.strata(),
            detail="9 strata, identical. The second physics read costs no new structure.")

    far = [q for q in nodes if t.read(q) == 5]
    R.check("the UNIQUE deepest node is -e, the ANTIPODE (⚠ PRIOR: pf/shadow.py:149, stronger)",
            len(far) == 1 and far[0] == identity(nodes).neg(),
            fault=len(far) == 1 and far[0] == identity(nodes),
            detail="%d node(s) at depth 5, order %d" % (len(far), far[0].order()))

    R.check("⛔ the top REFUSES an integer", index_is_rejected(t),
            fault=not index_is_rejected(t), detail="read(0) must raise")

    R.check("⛔⛔ SHUFFLE INVARIANT", shuffle_invariant(lambda ns=None: TopDepth(ns)),
            fault=shuffle_invariant(lambda ns=None: _planted(ns)),
            detail="fault arm = the same top with 'collapse' planted, which is CONSTANT and "
                   "must be rejected as degenerate rather than passing as 'invariant'")
    return R.done()


def _break_is_class_function(nodes):
    t = TopDepth(nodes)
    t.plant("break_class_function")
    for q in nodes:
        v = t.read(q)
        for g in nodes[:30]:
            if t.read(g * q * g.conj()) != v:
                return False
    return True


def _planted(ns=None):
    t = TopDepth(ns)
    t.plant("collapse")
    return t


if __name__ == "__main__":
    sys.exit(main())
