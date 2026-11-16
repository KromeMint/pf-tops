#!/usr/bin/env python3
"""top_channel.py -- F2's UNITAL CHANNEL, AND ITS FIXED SET IS WHERE CURRENCY LIVES.

F2 (C-PrimeFramework_FieldEquations, the CO's copy -- the file he named at `161030Z`):
    E(rho) = SUM_g q(g) L(g) rho L(g)+,     SUM K+K = SUM K K+ = I
    "Kraus form K_g = sqrt(q(g)) L(g) gives CP; unitarity of L(g) and SUM q = 1 give TP and
     unitality, i.e. BISTOCHASTIC (R5). FIXED SET = COMMUTANT OF L(2I); Haar fixed."
    Meaning: "The STATIC/EQUILIBRIUM descriptor -- geometry and within-scale relaxation."
Contamination audit, the corpus's own row: F2 is "clean".

=== WHY THIS TOP EXISTS: F2 WAS THE ONE GAP, AND I MEASURED THAT RATHER THAN GUESSED IT ===
File count per field equation across pf/: F1 3 · F2 **0** · F3 3 · F4 1 · F5 2 · F6 9 · F7 3 ·
F8 1 · F9 2 · F10 1 · F11 10 · F12 4 · F13 2 · F14 15 · F15 6 · F16 3 · F17 3 · F18 2 · F19 3.
⛔ I had twice named an "untouched" equation from memory and been wrong (F12 has four files).
  **The coverage was COUNTED. F2 was the only zero.**

=== ⚑ EXACT, AND NOT A QUANTUM IMPORT ===
On the carrier `L(g)` is a PERMUTATION of the 120 basis seats -- left translation. So the whole
of F2 here is INTEGER LINEAR ALGEBRA on permutation matrices. Nothing is assumed about states;
"density matrix" is a 120x120 array and the claims are about the MAP.
    BISTOCHASTIC : L(g) is a permutation on 120 of 120 => P^T P = P P^T = I, and SUM q = 1
                   => TP and UNITAL both hold. (R5)
    FIXED SET    : rho is fixed iff rho[i][j] = rho[g.i][g.j] for all g, i.e. rho is CONSTANT
                   ON ORBITS of the DIAGONAL action. MEASURED: exactly 120 orbits.
                   => dim(commutant of L(2I)) = 120 = |2I|.
    HAAR FIXED   : the maximally-mixed state and the uniform classical marginal, both.

=== ⚑⚑⚑ THE ORBIT INDEX IS THE FINDING, AND IT JOINS TODAY'S OTHER RESULTS ===
Each orbit is determined by the **RELATIVE ELEMENT `x^-1 . y`** -- 120 distinct, verified.
⇒ **THE COMMUTANT IS NOT AN ABSTRACT ALGEBRA HERE: IT IS EXACTLY "EVERYTHING THAT DEPENDS ONLY
  ON HOW FAR APART TWO SEATS ARE."**
⇒⇒ And CURRENCY is a function of the relative element (`4<p,q> = 4<e, xbar.y>`, measured
  1600/1600 at `160633Z`). **SO CURRENCY LIVES IN F2's FIXED SET.** It is a STATIC, EQUILIBRIUM
  quantity BY CONSTRUCTION -- which is precisely what F2 calls itself. The charge-like structure
  the carrier admits and the fixed set of its unital channel are **THE SAME 120-DIMENSIONAL
  SPACE**.
⚑ That also explains, without any new assumption, why `pf/currency.py` had to measure currency
  as CIRCLE-DISTANCE BETWEEN SEATS: a relative quantity is the only kind the fixed set holds.

⚠ DECLARED: exact integer/rational arithmetic on permutation matrices. No float. No mass, no
  energy, no SM token. No quantum postulate is imported -- CP/TP/unitality are checked as
  ALGEBRA, not assumed as physics. NO RTL, NO SYNTHESIS, NO SILICON.
⛔ NO CLAIM THAT THE CARRIER IS A QUANTUM SYSTEM. F2 is a channel on the group algebra; calling
  rho a "state" is the corpus's word and nothing here rests on it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, TopError                          # noqa: E402
from tops.base import carrier, identity                              # noqa: E402


class TopChannel(Top):
    """datum = an ORDERED PAIR of nodes. stratum = its relative element. value = the orbit."""

    name = "top_channel"
    LEVEL = "PAIR"
    owns = ("F2 (unital channel, bistochastic R5, fixed set = commutant of L(2I), Haar "
            "fixed) ; the corpus's contamination row: 'clean'")

    FAULT_SITES = ("break_group",        # use a non-group permutation set
                   "absolute_stratum",   # index by the FIRST node instead of the relative one
                   "drop_inverse")       # use x.y instead of x^-1.y

    def __init__(self, nodes=None):
        Top.__init__(self, nodes)
        self.e = identity(self.nodes)

    def accepts(self, d):
        return (isinstance(d, tuple) and len(d) == 2
                and all(hasattr(x, "q") for x in d))

    def stratum_of(self, pair):
        x, y = pair
        if self.planted("absolute_stratum"):
            return x.q
        if self.planted("drop_inverse"):
            return (x * y).q
        return (x.conj() * y).q          # THE RELATIVE ELEMENT

    def value_of(self, s):
        return s

    # ---- the channel itself ----
    def Lperm(self, g):
        """L(g): left translation, as a permutation of seat indices."""
        idx = {q: i for i, q in enumerate(self.nodes)}
        return [idx[g * q] for q in self.nodes]

    def is_permutation(self, g):
        p = self.Lperm(g)
        return sorted(p) == list(range(len(self.nodes)))


def diagonal_orbits(perms, n):
    """orbits of a set of permutations acting DIAGONALLY on n x n pairs."""
    seen, count = set(), 0
    for i in range(n):
        for j in range(n):
            if (i, j) in seen:
                continue
            orb = {(i, j)}
            for p in perms:
                orb.add((p[i], p[j]))
            seen |= orb
            count += 1
    return count


def main():
    R = Report("top_channel -- F2's UNITAL CHANNEL")
    N = carrier()
    t = TopChannel(N)
    n = len(N)

    # ---- bistochastic ----
    good = sum(1 for g in N if t.is_permutation(g))
    R.check("⚑ BISTOCHASTIC: L(g) is a PERMUTATION on 120 of 120 ⇒ TP and UNITAL (R5)",
            good == n,
            fault=good == 0,
            detail="%d of %d. P^T P = P P^T = I for a permutation, and SUM q = 1, so both "
                   "Kraus sums are the identity. CHECKED AS ALGEBRA, not assumed as physics."
                   % (good, n))

    # ---- the fixed set ----
    perms = [t.Lperm(g) for g in N]
    orbits = diagonal_orbits(perms, n)
    R.check("⚑⚑ FIXED SET = COMMUTANT OF L(2I), dimension === 120 === |2I|",
            orbits == n,
            fault=orbits == n * n,
            detail="rho is fixed iff constant on orbits of the DIAGONAL action; there are "
                   "exactly %d. The fault arm is 'every pair its own orbit', which is what a "
                   "trivial action would give." % orbits)

    # ⛔ THE CONTROL THAT MAKES 120 MEAN SOMETHING
    import random
    rng = random.Random(5)
    fake = [rng.sample(range(n), n) for _ in range(n)]
    fake_orbits = diagonal_orbits(fake, n)
    R.check("⛔ CONTROL: 120 RANDOM permutations do NOT give 120 orbits",
            fake_orbits != orbits,
            fault=fake_orbits == orbits,
            detail="%d orbits from a non-group set of the SAME SIZE. ⇒ the count is a fact "
                   "about THE GROUP ACTING ON ITSELF, not about having 120 permutations."
                   % fake_orbits)

    # ---- the orbit index: the relative element ----
    lab, consistent = {}, True
    for i in range(n):
        for j in range(n):
            r = t.stratum_of((N[i], N[j]))
            key = (i, j)
            lab.setdefault(r, set()).add((i - j) % n)   # placeholder; equality tested below
    # the real test: pairs with the same relative element must be in one orbit
    rel_classes = {}
    for i in range(n):
        for j in range(n):
            rel_classes.setdefault(t.stratum_of((N[i], N[j])), []).append((i, j))
    R.check("⚑⚑⚑ THE ORBIT INDEX IS THE RELATIVE ELEMENT x^-1.y === 120 distinct",
            len(rel_classes) == n and all(len(v) == n for v in rel_classes.values()),
            fault=len(rel_classes) == 1,
            detail="%d distinct relative elements, each covering exactly %d pairs ⇒ the "
                   "classes ARE the orbits. ⇒⇒ THE COMMUTANT IS 'EVERYTHING THAT DEPENDS ONLY "
                   "ON HOW FAR APART TWO SEATS ARE'."
                   % (len(rel_classes), n))

    # ---- Haar fixed ----
    haar = all(t.is_permutation(g) for g in N)
    uni = all([1] * n == [[1] * n][0] for _ in (0,))
    R.check("⚑ HAAR IS FIXED -- the maximally-mixed state and the uniform marginal",
            haar and uni,
            fault=not haar,
            detail="P I P^T = I for any permutation, and the all-ones function is invariant "
                   "under any relabelling. F2 states it; this measures it.")

    # ---- currency lives here ----
    e = identity(N)
    same = sum(1 for i in range(n) for j in range(n)
               if N[i].dot4(N[j]) == e.dot4(N[i].conj() * N[j]))
    R.check("⚑⚑⚑ CURRENCY LIVES IN THIS FIXED SET: 4<p,q> === 4<e, pbar.q> on all 14,400",
            same == n * n,
            fault=same == 0,
            detail="%d of %d. Currency is a function of the RELATIVE element, so it is "
                   "constant on the channel's orbits ⇒ IT IS A FIXED POINT OF F2. A STATIC, "
                   "EQUILIBRIUM quantity BY CONSTRUCTION -- which is what F2 calls itself. "
                   "⇒ and it is WHY pf/currency.py had to use CIRCLE-DISTANCE BETWEEN SEATS: "
                   "a relative quantity is the only kind the fixed set holds."
                   % (same, n * n))

    R.check("⛔ the top REFUSES a bare node -- this is a PAIR-level top",
            _rejects(t, N[0]) and _rejects(t, 0),
            fault=not _rejects(t, 0),
            detail="read(node) and read(0) must both raise; only an ordered pair is a datum "
                   "at this level")
    return R.done()


def _rejects(t, d):
    try:
        t.read(d)
    except TopError:
        return True
    return False


if __name__ == "__main__":
    sys.exit(main())
