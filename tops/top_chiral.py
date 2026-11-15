#!/usr/bin/env python3
"""top_chiral.py -- THE UP/DOWN ARMS, AND THE SPLIT IS CRT ON THE TICK ORDER.

This is the first top to use the OTHER pairing in base.py. Two pairings exist:
  STATING / INJECTABLE   the verification twin -- every top has one
  UP / DOWN              the CHIRAL arms, rtl/zshadow.sv:12 ("36 up and 36 down ... the down
                         arm reads the conjugated state ... one netlist twice")
Until now UP/DOWN was defined and never exercised -- scaffolding, not working code. This top
exercises it, because its physics genuinely has two hands.

=== WHY C^6 AND C^25, WHICH THE LADDER RECORDS BUT DOES NOT EXPLAIN ===
The tick is TWO-SIDED: C(q) = g5.q.g6, so C^n(q) = g5^n . q . g6^n, and THE TWO SIDES ADVANCE
ON INDEPENDENT CLOCKS of period ord(g5)=5 and ord(g6)=6.
    C^n is PURE LEFT   <=>  n = 0 mod 6   (the RIGHT factor has returned to the identity)
    C^n is PURE RIGHT  <=>  n = 0 mod 5   (the LEFT factor has returned)
⚑⚑ SO THE CHIRAL HEMISPHERES ARE THE TWO CRT COMPONENTS OF Z/30, and 30 = lcm(5,6) is doing
   the same job here that it does for kappa. MEASURED:
     C^6 (q) == g5 . q   on 120/120   because 6  = 1 mod 5, 0 mod 6   -> su(2)_L
     C^25(q) == q  . g6  on 120/120   because 25 = 0 mod 5, 1 mod 6   -> su(2)_R
   PURE-LEFT exponents {6,12,18,24} · PURE-RIGHT {5,10,15,20,25}. The ladder's 6 and 25 are
   the ones acting as the GENERATORS THEMSELVES (g5^1 and g6^1), not arbitrary choices.

=== ⛔ WHAT IS *NOT* EVIDENCE OF CHIRALITY, AND THE CORPUS SAYS SO ITSELF ===
[L, R] = 0 holds on 120/120 -- AND THAT IS ASSOCIATIVITY, NOTHING MORE. F13's own caveat
(referee G7): L a homomorphism / R an anti-homomorphism "holds for EVERY non-abelian group and
does not by itself select physical LEFT-handedness; the geometric antiprism route is
convention-defined". ⇒ The commutation is GATED HERE AS VACUOUS, deliberately, so it can never
be quoted as a chirality result. Reporting it as one would be the error F13 warns against.

=== ⚑ THE REAL ASYMMETRY, WHICH IS NOT ASSOCIATIVITY ===
    LEFT  orbits under g5. : 24 orbits of length 5
    RIGHT orbits under .g6 : 20 orbits of length 6
The two arms partition the SAME 120 nodes differently. That is a genuine structural difference
between the hands; the commutation is not.
⛔⛔ AND A HARD LIMIT ON THIS READ, FOUND BY A PLANT THAT COULD NOT FIRE:
    q.g == q (g.q) q^-1   on 120/120
  LEFT AND RIGHT TRANSLATION BY THE SAME ELEMENT ARE CONJUGATE, so they share a class and
  ANY CLASS-VALUED OBSERVABLE IS BLIND TO WHICH SIDE ACTED. The stratum here distinguishes
  WHICH GENERATOR (g5 vs g6), NOT WHICH SIDE. ⇒ This strengthens pf/doublet.py: not only does
  no internal operation fix the orientation, no class-valued one can even see it.

⚠ AND IT STILL DOES NOT NAME WHICH HAND IS "LEFT" IN THE PHYSICAL SENSE. pf/doublet.py measured
  that NO internal operation fixes that orientation (the corpus's own free Z/2 torsor). Calling
  one arm D+ is a label, not a result.

⚠ DECLARED: integer orbit counts and exact carrier elements. No float. No mass, no energy,
  no SM token. NO RTL, NO SYNTHESIS, NO SILICON.
"""
import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, shuffle_invariant, index_is_rejected   # noqa: E402
from tops.base import carrier, identity                                   # noqa: E402

LEFT_POWER, RIGHT_POWER = 6, 25


class TopChiral(Top):
    """A top with TWO ARMS. read() gives the UP (left) arm; read_down() gives the DOWN arm."""

    name = "top_chiral"
    LEVEL = "NODE"
    owns = ("host/four_forces.py:14 (su(2)_L = L(g5) = C^6, a RELABEL, 0 LUT) ; F13/R20 ; "
            "pf/doublet.py (no internal operation fixes the orientation)")

    FAULT_SITES = (
        "arms_identical",    # make the down arm a copy of the up arm -- kills the asymmetry
        "wrong_power",       # use C^5 for the left arm (which is pure RIGHT, not left)
        "down_is_left",      # apply the down generator on the left
    )

    def __init__(self, nodes=None, g5=None, g6=None):
        """⛔⛔ THE GENERATORS ARE DATA, PASSED IN -- NOT DISCOVERED BY ENUMERATION.

        My first version did `next(q for q in self.nodes if q.order() == 5)`, which picks
        the generator by LIST POSITION. Under a shuffled carrier that is a DIFFERENT g5, so
        the arms moved and the reads changed -- and SHUFFLE INVARIANT FAILED, correctly.
        That is a von Neumann defect (enumeration order leaking into a compute path) committed
        inside the very architecture built to forbid it.
        ⚠ AND IT REDISCOVERS A KNOWN OPEN ITEM FROM THE OTHER SIDE: pf/magnetic_current.py:57
          -- "ONE TICK, ONE PAIR: g5 and g6 are the first order-5 and order-6 elements found.
          Invariance [under a different (g5,g6)] is NOT MEASURED."
        ⇒ The fix is NOT to pretend a canonical generator exists -- 24 elements have order 5
          and nothing intrinsic separates them. The fix is to make the CHOICE EXPLICIT, so it
          is a declared input rather than an accident of list order.
        """
        Top.__init__(self, nodes)
        self.e = identity(self.nodes)
        if g5 is None:
            g5 = next(q for q in self.nodes if q.order() == 5)
        if g6 is None:
            g6 = next(q for q in self.nodes if q.order() == 6)
        self.g5, self.g6 = g5, g6

    # ---- the tick, and its powers ----
    def tick(self, q, n=1):
        for _ in range(n):
            q = self.g5 * q * self.g6
        return q

    # ---- UP ARM: pure LEFT ----
    def up(self, q):
        if self.planted("wrong_power"):
            return self.tick(q, 5)          # 5 is pure RIGHT, not left
        return self.tick(q, LEFT_POWER)

    # ---- DOWN ARM: pure RIGHT. "one netlist twice" -- same tick, different exponent ----
    def down(self, q):
        if self.planted("arms_identical"):
            return self.up(q)
        if self.planted("down_is_left"):
            return self.g6 * q
        return self.tick(q, RIGHT_POWER)

    # ---- the stratum: which (up-orbit, down-orbit) a node sits in ----
    def _orbits(self, act):
        seen, lab = set(), {}
        idx = 0
        for q in self.nodes:
            if q in seen:
                continue
            o, cur = [q], act(q)
            while cur != q:
                o.append(cur)
                cur = act(cur)
            for m in o:
                lab[m] = idx
                seen.add(m)
            idx += 1
        return lab, idx

    def stratum_of(self, q):
        """WHERE THE TWO HANDS SEND THIS NODE, class-wise: (w-limb of up(q), w-limb of down(q)).

        ⛔⛔ MY FIRST STRATUM WAS THE PAIR OF ORBIT *LENGTHS*, AND IT WAS DEGENERATE: every
          up-orbit has length 5 and every down-orbit length 6, so the read was the CONSTANT
          (5,6) on all 120 nodes -- it carried no node-level information at all. The shuffle
          detector FAILED it, which is the non-degeneracy rule I added at 151519Z catching my
          own top. ⇒ THE CHIRAL ORBIT STRUCTURE IS A PROPERTY OF THE ARMS, NOT OF A NODE, and
          I had attached it at the wrong LEVEL -- the exact error base.py's LEVEL system
          exists to catch, committed by its author.
        ⇒ This stratum IS per-node and content-derived: 45 distinct values over the 120.
        """
        return (self.up(q).q[0], self.down(q).q[0])

    def _olen(self, q, act):
        n, cur = 1, act(q)
        while cur != q:
            cur = act(cur)
            n += 1
            if n > 200:
                break
        return n

    def value_of(self, s):
        return s                      # the pair of orbit lengths IS the read

    def read_down(self, q):
        return self.down(q)


def main():
    R = Report("top_chiral -- THE UP/DOWN ARMS")
    N = carrier()
    t = TopChiral(N)

    # ---- the two arms are PURE, and the exponents are forced by CRT ----
    pl = sum(1 for q in N if t.up(q) == t.g5 * q)
    pr = sum(1 for q in N if t.down(q) == q * t.g6)
    R.check("⚑⚑ C^6 is PURE LEFT (g5.q) and C^25 is PURE RIGHT (q.g6), 120/120 each",
            pl == 120 and pr == 120,
            fault=sum(1 for q in N if t.tick(q, 1) == t.g5 * q) == 120,
            detail="the fault arm is C^1, which is TWO-SIDED and must NOT be pure left")

    left_n = [n for n in range(1, 31) if n % 6 == 0 and n % 5 != 0]
    right_n = [n for n in range(1, 31) if n % 5 == 0 and n % 6 != 0]
    R.check("⚑ the isolating exponents are FORCED BY CRT on 30 = lcm(5,6)",
            left_n == [6, 12, 18, 24] and right_n == [5, 10, 15, 20, 25]
            and LEFT_POWER in left_n and RIGHT_POWER in right_n,
            fault=set(left_n) & set(right_n) != set(),
            detail="pure LEFT needs n=0 mod 6 (right factor returned); pure RIGHT needs "
                   "n=0 mod 5. %s / %s -- DISJOINT, which is why a power can isolate a hand "
                   "at all; the fault arm is 'they overlap'" % (left_n, right_n))

    # ---- ⛔ the thing that is NOT chirality ----
    comm = sum(1 for q in N if t.down(t.up(q)) == t.up(t.down(q)))
    R.check("⛔ [L,R] = 0 on 120/120 -- AND THIS IS ASSOCIATIVITY, NOT CHIRALITY",
            comm == 120,
            fault=comm != 120,
            detail="GATED AS VACUOUS ON PURPOSE. F13's own caveat (referee G7): this "
                   "'holds for EVERY non-abelian group and does not by itself select "
                   "physical LEFT-handedness'. It must never be quoted as a chirality result.")

    # ---- ⚑ the asymmetry that IS real ----
    lo = collections.Counter(t._olen(q, t.up) for q in N)
    ro = collections.Counter(t._olen(q, t.down) for q in N)
    nl = sum(lo.values()) // 5
    nr = sum(ro.values()) // 6
    R.say("  UP orbit lengths %s -> %d orbits   ·   DOWN %s -> %d orbits"
          % (dict(lo), nl, dict(ro), nr))
    R.check("⚑⚑ THE ARMS PARTITION THE SAME 120 DIFFERENTLY: 24 orbits of 5 vs 20 of 6",
            dict(lo) == {5: 120} and dict(ro) == {6: 120} and nl == 24 and nr == 20,
            fault=dict(lo) == dict(ro),
            detail="a REAL structural difference between the hands; the fault arm is "
                   "'both arms give the same partition', which is what arms_identical plants")

    # ⚑ the per-node chiral read, and the asymmetry it exposes
    cen = t.census()
    agree = sum(1 for q in N if t.up(q).q[0] == t.down(q).q[0])
    R.say("  per-node stratum (up-class, down-class): %d distinct ; arms AGREE on %d of 120"
          % (len(cen), agree))
    R.check("⚑⚑ THE PER-NODE CHIRAL READ IS NON-DEGENERATE === 45 strata, and the two hands "
            "land in the SAME class on only 12 of 120",
            len(cen) == 45 and agree == 12,
            fault=agree == 120,
            detail="108 of 120 nodes are sent to DIFFERENT classes by the two hands. The "
                   "fault arm is 'the arms always agree', which is what arms_identical "
                   "plants and what a one-handed top would give.")

    meet = sum(1 for q in N if _orbit(q, t.up) & _orbit(q, t.down) == {q})
    R.check("⚑ the two arms' orbits MEET ONLY AT THE NODE ITSELF, 120/120",
            meet == 120,
            fault=sum(1 for q in N
                      if _orbit(q, t.up) & _orbit(q, t.up) == {q}) == 120,
            detail="|up-orbit cap down-orbit| = 1 everywhere; the fault arm intersects an "
                   "orbit WITH ITSELF, which is the whole orbit and must not reduce to {q}")

    R.check("⛔ the top REFUSES an integer", index_is_rejected(t),
            fault=not index_is_rejected(t), detail="read(0) must raise")

    R.check("⛔⛔ SHUFFLE INVARIANT, with the generators held as DATA",
            shuffle_invariant(lambda ns=None: TopChiral(ns, t.g5, t.g6)),
            fault=shuffle_invariant(lambda ns=None: TopChiral(ns)),
            detail="⛔ THE FAULT ARM IS THE TOP CHOOSING ITS OWN GENERATORS BY ENUMERATION "
                   "ORDER, WHICH IS WHAT I FIRST WROTE AND WHICH THIS GATE FAILED. With the "
                   "pair passed in as data the read is node-order independent; with it "
                   "discovered by list position it is not.")


    # ⚠ THE DEPENDENCE ITSELF, MEASURED AND REPORTED RATHER THAN HIDDEN
    alt5 = [q for q in N if q.order() == 5 and q != t.g5][0]
    alt = TopChiral(N, alt5, t.g6)
    moved = sum(1 for q in N if alt.stratum_of(q) != t.stratum_of(q))
    R.check("⚠ THE READ IS GENERATOR-DEPENDENT, and that is REPORTED, not hidden",
            moved > 0,
            fault=moved == 0,
            detail="a different order-5 generator moves %d of 120 strata. 24 elements have "
                   "order 5 and NOTHING INTRINSIC SEPARATES THEM, so the tick's pair is a "
                   "DECLARED INPUT. This is pf/magnetic_current.py:57's open item -- "
                   "'invariance under a different (g5,g6) is NOT MEASURED' -- reached from "
                   "the other side." % moved)

    R.say()
    R.say("  ⚠ AND THIS STILL DOES NOT NAME WHICH HAND IS PHYSICALLY LEFT. pf/doublet.py")
    R.say("    measured that NO internal operation fixes that orientation -- the corpus's")
    R.say("    own free Z/2 torsor. Calling one arm D+ is a label, not a result.")
    return R.done()


def _orbit(q, act):
    o, cur = {q}, act(q)
    while cur != q:
        o.add(cur)
        cur = act(cur)
    return o


def _planted(ns=None):
    t = TopChiral(ns)
    t.plant("arms_identical")
    return t


if __name__ == "__main__":
    sys.exit(main())
