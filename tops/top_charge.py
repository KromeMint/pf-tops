#!/usr/bin/env python3
"""top_charge.py -- THE CARRIER FORBIDS AN ADDITIVE CHARGE, AND THAT DERIVES THE CORPUS'S NOUN.

CO `160600Z`: *"look for ... information that may challenge the corpus from within the geometry.
The math is always the final say."* So this top asks the question that decides whether the
corpus's charge-like quantity can mean "charge" at all, and the index said nobody had:
    claims-index: `additive` 0 hits · `conservation` 0 · `charge additivity` 0.

=== THE QUESTION ===
CHARGE ADDS. That is the one thing charge does. Currency is `4<p,q> = 4<e, pbar.q>`, a class
function of the RELATIVE element, so additivity along `p -> q -> r` asks whether the currency
function is a HOMOMORPHISM TO AN ABELIAN GROUP.

=== ⚑⚑⚑ MEASURED: IT IS NOT, AND NOTHING ELSE CAN BE EITHER ===
    currency additivity   f(x.y) != f(x) + f(y) on 13,140 of 14,400 pairs (91.2%)
    [2I, 2I]              ALL 120 ELEMENTS  =>  2I IS PERFECT
    abelianisation        ORDER 1
Every homomorphism `G -> A` with `A` abelian factors through `G/[G,G]`. That quotient is
TRIVIAL, so **THE ONLY ADDITIVE MAP ON THIS CARRIER IS THE ZERO MAP.** Brute-forced as an
independent witness: every candidate `Z/n`, n = 2..7, CONSTRUCTED by word-labelling and VERIFIED
on all 14,400 pairs -- NONTRIVIAL: NONE, across the board.
⇒⇒ **THERE IS NO NONTRIVIAL ADDITIVE CHARGE ON THE CARRIER. A THEOREM ABOUT THE GROUP, NOT A
   MODELLING CHOICE.**

=== ⇒ AND THAT DERIVES THE CORPUS'S NOUN RATHER THAN AGREEING WITH IT ===
The corpus never says "charge". It says **CURRENCY**, and defines it as **CIRCLE-DISTANCE
BETWEEN SEATS** -- relative, metric, never an absolute from the identity. **A perfect group
admits NO additive absolute, so a metric between seats is the ONLY charge-like structure the
geometry can carry.**
⚑ `pf/currency.py` reached the same place from a different direction -- *"quark charge is
  structurally RELATIVE, not by convention ... forced by 4 does-not-divide 30"* -- but THAT
  argument is about the ORDER-4 BELT specifically. **THIS one is about THE WHOLE GROUP**, and it
  is strictly stronger: it would hold even if every element had order dividing 30.
⚑ It also closes a loop on `pf/holotop.py`: that top measured the commutator taking **120
  distinct values**. Those 120 ARE the proof of perfection -- I had the number and did not read it.

=== ⛔ THE CONSEQUENCE, WHICH IS A CONSTRAINT ON WHERE F14 MAY LIVE ===
Anything in the corpus that behaves ADDITIVELY -- hypercharge `Y_6 = -(2t + 3w) mod 6`, the
anomaly sums `sum Y_6 = sum Y_6^3 = 0` -- **CANNOT BE A FUNCTION ON CARRIER ELEMENTS.** It must
live on the REPRESENTATION side (Schur, central characters, the reducible multiplet space),
where additivity is legal because that space is NOT the group.
⚠ **THAT IS A CONSTRAINT, NOT A REFUTATION.** F14 derives `Y` as block-scalar BY SCHUR, i.e.
  already on the representation side. This top says the group side was never available -- it
  does not say F14 did anything wrong.

⛔ NO ELECTRIC CHARGE IS COMPUTED. F14: *"Q = T3 + Y is MASS-FOUNDED and NOT used"*, so that
  route is closed BY THE AXIOM. F9's Q is the Koide quadrature ratio -- same letter, different
  object.
⚠ DECLARED: exact Z[phi] limbs and integer counts. No float, no mass, no SM token.
  NO RTL, NO SYNTHESIS, NO SILICON.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, shuffle_invariant, index_is_rejected   # noqa: E402
from tops.base import carrier, identity                                   # noqa: E402

PF = os.environ.get("ICOSIAN_PF2") or os.path.abspath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "icosian-pf2"))
if PF not in sys.path:
    sys.path.insert(0, PF)
from pf.colour import character_table                                     # noqa: E402
from pf.exact import Q5                                                   # noqa: E402
from pf.field import Carrier9                                             # noqa: E402

THIRD = ((2, 0), (-2, 0))        # the phi-free third currency, +-1/2
DUALITY = ((4, 0), (-4, 0))      # +-1


class TopCharge(Top):
    """datum = a NODE. stratum = its currency against the origin, 4<e,n>. value = the sector."""

    name = "top_charge"
    owns = ("pf/currency.py (three currencies = the three prime factors of the tick order ; "
            "`order | 30` the predicate ; currency = circle-distance) ; F14's fence")

    FAULT_SITES = ("currency_additive",   # pretend f(xy) = f(x)+f(y)
                   "ignore_phi_limb",     # read only the a-limb, losing the golden currencies
                   "belt_carries",        # pretend the order-4 belt carries currency
                   "index_addressable")   # ⛔ key the stratum on ENUMERATION POSITION

    def __init__(self, nodes=None):
        Top.__init__(self, nodes)
        self.e = identity(self.nodes)

    def stratum_of(self, q):
        if self.planted("index_addressable"):
            # ⛔ THE ONLY PLANT SHUFFLE CAN SEE. 160630Z: I first aimed the shuffle gate at
            #   'ignore_phi_limb', and it DID NOT FIRE -- because that plant corrupts the
            #   VALUE while staying CONTENT-DERIVED, and shuffle tests POSITION-independence,
            #   not correctness. ⇒ SHUFFLE IS BLIND TO VALUE CORRUPTION BY CONSTRUCTION.
            #   Matching a gate to a plant that cannot trip it is a control that cannot fire.
            ks = sorted({self.e.dot4(n) for n in self.nodes})
            return ks[self.nodes.index(q) % len(ks)]
        c = self.e.dot4(q)
        if self.planted("ignore_phi_limb"):
            return (c[0], 0)
        if self.planted("belt_carries") and c == (0, 0):
            return (2, 0)
        return c

    def value_of(self, c):
        """which currency the seat carries, named by the corpus's own three."""
        if c in DUALITY:
            return "duality"
        if c in THIRD:
            return "third/phi-free"
        if c == (0, 0):
            return "ZERO"
        return "golden"

    # ---- the additivity question, exposed ----
    def currency(self, q):
        return self.e.dot4(q)

    def adds(self, x, y):
        a, b, c = self.currency(x), self.currency(y), self.currency(x * y)
        if self.planted("currency_additive"):
            return True
        return c == (a[0] + b[0], a[1] + b[1])


def commutator_subgroup(N):
    """[G,G] -- generated by every [x,y], then closed under the product."""
    e = identity(N)
    byq = {n.q: n for n in N}
    sub = {e.q}
    for x in N:
        xc = x.conj()
        for y in N:
            sub.add((x * y * xc * y.conj()).q)
    changed = True
    while changed:
        changed = False
        for a in list(sub):
            for b in list(sub):
                p = (byq[a] * byq[b]).q
                if p not in sub:
                    sub.add(p)
                    changed = True
    return sub


def homomorphisms_to_cyclic(N, n):
    """EVERY additive map 2I -> Z/n, CONSTRUCTED by word-labelling and VERIFIED on all pairs.

    ⛔ MY FIRST VERSION ONLY CHECKED THAT GENERATOR IMAGES RESPECTED THE GENERATORS' ORDERS,
      which is NECESSARY BUT NOT SUFFICIENT -- it never tested the RELATIONS, and so reported
      nontrivial maps to Z/3 and Z/5 that CANNOT EXIST, contradicting the perfect-group result
      in the same output. Caught only because the two sections disagreed. The map is now BUILT
      and then CHECKED.
    """
    e = identity(N)
    g5 = next(q for q in N if q.order() == 5)
    g3 = next(q for q in N if q.order() == 3)
    out = []
    for a in range(n):
        for b in range(n):
            if (a * 5) % n or (b * 3) % n:
                continue
            lab, frontier, ok = {e: 0}, [e], True
            while frontier and ok:
                nxt = []
                for q in frontier:
                    for g, v in ((g5, a), (g3, b)):
                        r, w = q * g, (lab[q] + v) % n
                        if r not in lab:
                            lab[r] = w
                            nxt.append(r)
                        elif lab[r] != w:
                            ok = False
                            break
                    if not ok:
                        break
                frontier = nxt
            if not ok or len(lab) != len(N):
                continue
            if all(lab[x * y] == (lab[x] + lab[y]) % n for x in N for y in N):
                out.append((a, b))
    return out


def tensor_table(dims, chis, sizes):
    """chi_A.chi_B = sum m_d chi_d, decomposed by the character inner product. EXACT."""
    n = len(dims)
    T = {}
    for a in range(n):
        for b in range(n):
            prod = [chis[a][c] * chis[b][c] for c in range(n)]
            mult = []
            for d in range(n):
                tot = Q5(0, 0)
                for c, sz in enumerate(sizes):
                    tot = tot + Q5(sz, 0) * prod[c] * chis[d][c]
                m = tot / Q5(120, 0)
                assert m.q == 0 and m.p.denominator == 1, "non-integer multiplicity"
                mult.append(int(m.p))
            assert sum(mult[d] * dims[d] for d in range(n)) == dims[a] * dims[b]
            T[(a, b)] = mult
    return T


def additive_gradings(dims, chis, T, m, triv):
    """EVERY g: irreps -> Z/m with g(d) = g(A)+g(B) whenever d occurs in A (x) B."""
    import itertools
    n = len(dims)
    out = []
    for g in itertools.product(range(m), repeat=n):
        if g[triv] != 0:
            continue
        ok = True
        for (a, b), mult in T.items():
            sg = (g[a] + g[b]) % m
            for d in range(n):
                if mult[d] and g[d] != sg:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(g)
    return out


def main():
    R = Report("top_charge -- THE CARRIER FORBIDS AN ADDITIVE CHARGE")
    N = carrier()
    t = TopCharge(N)

    R.say("--- ⚑ THE SEAT CENSUS: what currency a node carries against the origin ---")
    cen = t.census()
    for k in sorted(cen):
        R.say("    4<e,n> = %-9s %4d seats   -> %s" % (str(k), cen[k], t.value_of(k)))
    R.check("the three currencies land on orders {1,2} / {3,6} / {5,10}, and the ORDER-4 "
            "BELT reads ZERO",
            all(t.read(q) == "ZERO" for q in N if q.order() == 4)
            and not any(t.read(q) == "ZERO" for q in N if q.order() != 4),
            fault=all(t.read(q) == "ZERO" for q in N),
            detail="30 order-4 nodes carry nothing (4 does not divide 30); the other 90 all "
                   "carry something. `order | 30` IS the predicate.")

    # ---- ⚑⚑⚑ the finding ----
    R.say()
    R.say("--- ⚑⚑⚑ IS CURRENCY ADDITIVE? CHARGE IS. ---")
    bad = sum(1 for x in N for y in N if not t.adds(x, y))
    R.check("⚑⚑ CURRENCY IS NOT ADDITIVE",
            bad > 0,
            fault=bad == 0,
            detail="f(x.y) != f(x)+f(y) on %d of %d ordered pairs (%.1f%%). The fault arm is "
                   "the 'currency_additive' plant, which forces additivity and must break this."
                   % (bad, len(N) ** 2, 100.0 * bad / len(N) ** 2))

    sub = commutator_subgroup(N)
    R.check("⚑⚑⚑ [2I,2I] IS ALL 120 === THE CARRIER IS PERFECT, abelianisation ORDER 1",
            len(sub) == len(N),
            fault=len(sub) == 1,
            detail="%d of %d elements. Every hom G -> A (A abelian) factors through G/[G,G]; "
                   "that quotient is TRIVIAL, so THE ONLY ADDITIVE MAP IS THE ZERO MAP."
                   % (len(sub), len(N)))

    found = {n: homomorphisms_to_cyclic(N, n) for n in range(2, 8)}
    nontrivial = {n: [p for p in v if p != (0, 0)] for n, v in found.items()}
    R.say("    verified homomorphisms 2I -> Z/n : %s"
          % {n: v for n, v in found.items()})
    R.check("⚑⚑ INDEPENDENT WITNESS: every Z/n (n=2..7) admits ONLY the zero map",
            all(v == [(0, 0)] for v in found.values()),
            fault=any(nontrivial.values()),
            detail="each candidate is CONSTRUCTED by word-labelling then VERIFIED on all "
                   "14,400 pairs. ⛔ MY FIRST VERSION CHECKED ONLY GENERATOR ORDERS -- "
                   "necessary, NOT sufficient -- and reported maps to Z/3 and Z/5 that cannot "
                   "exist, contradicting the perfect-group gate in the same output.")

    R.check("⛔ the top REFUSES an integer", index_is_rejected(t),
            fault=not index_is_rejected(t), detail="read(0) must raise")
    R.check("⛔⛔ SHUFFLE INVARIANT", shuffle_invariant(lambda ns=None: TopCharge(ns)),
            fault=shuffle_invariant(lambda ns=None: _planted(ns)),
            detail="fault arm = 'index_addressable', keyed on ENUMERATION POSITION. ⛔ I FIRST "
                   "AIMED THIS AT 'ignore_phi_limb' AND IT DID NOT FIRE: that plant corrupts "
                   "the VALUE but stays CONTENT-DERIVED, and SHUFFLE TESTS POSITION-"
                   "INDEPENDENCE, NOT CORRECTNESS. Shuffle is blind to value corruption by "
                   "construction -- only position-keying can trip it.")

    # ---- ⚑⚑ AND THE OTHER HALF: WHERE ADDITIVITY *IS* LEGAL ----
    R.say()
    R.say("--- ⚑⚑ THE GROUP FORBIDS IT. DOES THE REPRESENTATION RING ALLOW IT? ---")
    C = Carrier9()
    dims, chis = character_table(C)
    sizes = [len(o) for o in C.classes]
    nn = len(dims)
    # ⛔ THE TRIVIAL IRREP IS FOUND BY CONTENT. My first version used `C.rep[C.e]`, which is a
    #   CLASS index, to index IRREPS -- pinning the wrong element to zero and reporting ZERO
    #   nontrivial gradings EVERYWHERE, including the Z/2 where the vector/spinor split
    #   provably lives. Same category error as datum-vs-node.
    TRIV = next(d for d in range(nn)
                if dims[d] == 1 and all((chis[d][c] - Q5(1, 0)).is_zero() for c in range(nn)))
    T = tensor_table(dims, chis, sizes)

    found = {m: additive_gradings(dims, chis, T, m, TRIV) for m in (2, 3, 4, 5, 6)}
    nt = {m: [g for g in v if any(g)] for m, v in found.items()}
    for m in sorted(nt):
        R.say("    Z/%d : %d nontrivial additive grading(s)" % (m, len(nt[m])))

    # the MANDATORY positive control: the central character MUST be found
    minus = [c for c in range(nn) if sizes[c] == 1 and c != C.rep[C.e]][0]
    central = tuple(0 if (chis[d][minus] - Q5(dims[d], 0)).is_zero() else 1 for d in range(nn))
    R.check("⛔⛔ POSITIVE CONTROL: the sweep FINDS the vector/spinor central-character grading",
            central in found[2] and any(central),
            fault=central not in found[2],
            detail="vector dims %s | spinor dims %s -- R25's split, each sum dim^2 = 60. "
                   "A sweep that reports zero is worthless until it is shown to FIND something "
                   "that provably exists, and my first version FAILED THIS."
                   % ([dims[d] for d in range(nn) if central[d] == 0],
                      [dims[d] for d in range(nn) if central[d] == 1]))

    R.check("⚑⚑⚑ THE REP RING CARRIES EXACTLY ONE ADDITIVE CHARGE, AND IT IS Z/2",
            len(nt[2]) == 1 and len(nt[3]) == 0 and len(nt[5]) == 0,
            fault=len(nt[3]) > 0,
            detail="Z/2 one · Z/3 NONE · Z/5 NONE. The Z/4 and Z/6 hits are THE SAME "
                   "PARTITION embedded in their order-2 subgroup (grades 0/2 and 0/3), not "
                   "new charges. ⇒ THE CARRIER'S ENTIRE ADDITIVE CAPACITY IS ONE BIT.")

    R.check("⛔ and the Z/4 and Z/6 hits ARE the same split, not independent charges",
            all(tuple(1 if v else 0 for v in g) == central
                for m in (4, 6) for g in nt[m]),
            fault=not all(tuple(1 if v else 0 for v in g) == central
                          for m in (4, 6) for g in nt[m]),
            detail="each reduces to the identical vector/spinor partition; counting them as "
                   "separate charges would be the same object counted three times")

    # ---- ⚑⚑ AND THE t TERM: IF Z/3 IS NOT A GRADING, WHAT IS IT? ----
    R.say()
    R.say("--- ⚑⚑ Z/3 RETURNED NONE. SO WHERE DOES TRIALITY LIVE? ---")
    cls_of = {}
    for i, orb in enumerate(C.classes):
        for mm in orb:
            cls_of[mm] = i
    g3 = next(q for q in N if q.order() == 3)
    moved = sum(1 for q in N if cls_of[g3 * q * g3.conj()] != cls_of[q])
    R.check("(b) INNER conjugation cannot permute irreps -- it moves NO element off its class",
            moved == 0,
            fault=moved > 0,
            detail="%d of 120 moved. Characters are CLASS functions, so an inner automorphism "
                   "fixes every irrep. The fault arm is 'conjugation changes classes', which "
                   "would make this check vacuous." % moved)

    import collections as _c
    dimcount = _c.Counter(dims)
    R.check("(b) NO automorphism can 3-CYCLE the irreps -- no dimension repeats three times",
            not [d for d, k in dimcount.items() if k >= 3],
            fault=bool([d for d, k in dimcount.items() if k >= 3]),
            detail="dimension multiset %s. An automorphism permutes irreps PRESERVING "
                   "DIMENSION, so a 3-cycle needs some dimension three times. None does."
                   % dict(sorted(dimcount.items())))

    seen, cyc = set(), _c.Counter()
    for q in N:
        if q in seen:
            continue
        orb, cur = [q], g3 * q
        while cur != q:
            orb.append(cur)
            cur = g3 * cur
        seen.update(orb)
        cyc[len(orb)] += 1
    R.check("⚑⚑ (c) THE Z/3 IS AN ACTION: 40 DISJOINT 3-CYCLES on the 120",
            dict(cyc) == {3: 40},
            fault=dict(cyc) == {1: 120},
            detail="orbit census %s under left-translation by an order-3 element. "
                   "⇒⇒ TRIALITY IS AN ACTION, NOT A CHARGE: a grading LABELS objects "
                   "additively, an action PERMUTES them, and only the first can appear as an "
                   "additive term in Y_6 = -(2t + 3w). ⚑ pf/colour.py:228 reached the same 40 "
                   "from the cycle side -- 'the 40 disjoint 3-cycles are FLAVOUR (the OUTER "
                   "Z/3, R10)'. Two routes, one object." % dict(sorted(cyc.items())))

    R.say()
    R.say("  ⛔ WHAT THIS CONSTRAINS IN F14: `Y_6 = -(2t + 3w) mod 6` has TWO inputs. The `w`")
    R.say("    term IS this Z/2 and is tensor-additive -- LEGAL. The `t` term is NOT available:")
    R.say("    Z/3 returned NONE, and the three gates above say WHY: triality is an ACTION")
    R.say("    (40 disjoint 3-cycles), not a grading. ⇒ F14's Z/6 CANNOT be a tensor-additive")
    R.say("    charge on THIS rep ring; at most its `3w` half is, and `Y_6 = -(2t + 3w)` MIXES")
    R.say("    TWO STRUCTURALLY DIFFERENT OBJECTS IN ONE SUM -- which is exactly why F14 lives")
    R.say("    on a REDUCIBLE MULTIPLET SPACE by Schur and not on the ring: the ring cannot")
    R.say("    hold it.")
    R.say("  ⚠ NOT A REFUTATION. F14 derives Y as BLOCK-SCALAR BY SCHUR on a REDUCIBLE")
    R.say("    MULTIPLET SPACE -- a different object from the irrep tensor ring -- and R27")
    R.say("    self-grades the absolute levels CONDITIONAL (K2).")

    R.say()
    R.say("  ⇒ SO THE CORPUS'S NOUN IS DERIVED, NOT PREFERRED: it says CURRENCY and defines it")
    R.say("    as CIRCLE-DISTANCE BETWEEN SEATS. A perfect group admits NO additive absolute,")
    R.say("    so a metric between seats is the ONLY charge-like structure available.")
    R.say("  ⛔ CONSTRAINT THIS PLACES ON F14: anything ADDITIVE -- Y_6 = -(2t+3w) mod 6, the")
    R.say("    anomaly sums -- CANNOT be a function on carrier ELEMENTS. It must live on the")
    R.say("    REPRESENTATION side, which is where F14 already puts it, BY SCHUR. A constraint")
    R.say("    on where the quantity may live, NOT a refutation of F14.")
    return R.done()


def _planted(ns=None):
    t = TopCharge(ns)
    t.plant("index_addressable")
    return t


if __name__ == "__main__":
    sys.exit(main())
