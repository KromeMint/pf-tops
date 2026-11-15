#!/usr/bin/env python3
"""top_retention.py -- WHICH RETENTIONS THE CARRIER CAN HOST, AND WHY.

⛔⛔ THIS TOP OPENS WITH A REFUTED HYPOTHESIS OF MY OWN, RECORDED SO IT STAYS REFUTED.
  I predicted (151600Z): "do the nine tau_d stratify by the tick's subgroup lattice the way the
  eight cos(2pi/k) did? If they do, zresolv9's 2,523 CARRY8 stops being an optimisation problem
  and becomes a structural read."
  MEASURED: THEY DO NOT. The cosine rule was "hosted <=> 15 does not divide k". Here:
      dims 3 and 6 DIVIDE 30 and are UNHOSTED
      dim  4 does NOT divide 30 and is ALSO unhosted
  ⇒ "divides 30" does not separate hosted from unhosted. THE HYPOTHESIS IS FALSE and the
    gate below keeps it falsified rather than quietly dropping it.

=== WHAT IS ACTUALLY TRUE, AND IT IS READ OFF THE CHARACTER ITSELF ===
    mu   = chi(S)/dim          (Schur; S is a single conjugacy class)
    1-mu = (dim - chi(S))/dim
    N(1-mu) = N(dim - chi(S)) / dim^2
⚑⚑ tau_d IS HOSTED  <=>  N(dim - chi(S)) / dim^2 IS A POWER OF FOUR.
   The hosting predicate is `m = +-phi^n . 2^k <=> N(m) = +-4^k` -- THE NORM PINS k BEFORE ANY
   EXPONENT IS TRIED, so this is an identity, not a fit.

    dim 1 : the conserved singlet (Pi restores it)                           HOSTED
    dim 2 : N(2 - phi) = 1, dim^2 = 4   -> 1/4 = 4^-1    (2 - phi IS phi^-2) HOSTED
    dim 2 : N(1 + phi) = 1, dim^2 = 4   -> 1/4 = 4^-1                        HOSTED
    dim 5 : N(5 - 0)   = 25, dim^2 = 25 -> 1   = 4^0     (chi(S) = 0 EXACTLY) HOSTED
    dim 3 : 5/9      dim 4 : 9/16, 25/16      dim 6 : 49/36                  NOT
⇒ FOUR OF NINE HOSTED, dims [1,2,2,5] -- matching the ladder's own count.
⚑⚑⚑ AND THE ODD PRIMES THAT APPEAR IN THE FIVE FAILURES ARE EXACTLY {3, 5, 7}, which is
   odd(12600) = 3.5.7 -- the census the ladder already records for the five unhosted modes,
   arrived at here from the CHARACTER TABLE with no reference to 12600.

⚠ WHAT THIS DOES NOT DO: it does not make zresolv9 cheaper. The five unhosted retentions are
  REAL EIGENVALUES; only their SCALE is unhostable. "The hosted four are a read" is the claim.
  "The resolvent is now free" is NOT, and 120635Z retracted exactly that overreach once.
⚠ DECLARED: exact Q(phi) throughout. No float. No mass, no energy, no SM token.
  NO RTL, NO SYNTHESIS, NO SILICON.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, TopError                          # noqa: E402
from tops.top_coupling import TopCoupling, PHI, ONE                  # noqa: E402

import os as _os
PF = _os.environ.get("ICOSIAN_PF2") or _os.path.abspath(
    _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "icosian-pf2"))
if not _os.path.isdir(PF):
    raise SystemExit(
        "icosian-pf2 not found at %r.\n"
        "  pf-tops imports it as a SIBLING checkout. Clone it next to this repo, or set\n"
        "  ICOSIAN_PF2=/path/to/icosian-pf2 in the environment." % PF)
if PF not in sys.path:
    sys.path.insert(0, PF)
from pf.exact import Q5                                              # noqa: E402


def norm(x):
    """N(p + q.phi) = p^2 + pq - q^2. The hosting predicate's instrument."""
    return x.p * x.p + x.p * x.q - x.q * x.q


def pow4(a):
    """Is the rational a a power of four? None if it is ZERO.

    ⛔ THE ZERO GUARD IS LOAD-BEARING, NOT DEFENSIVE. The dim-1 sector has
      dim - chi(S) = 0, so its ratio is 0, and `while a < 1: a *= 4` NEVER ESCAPES ZERO --
      a 10-minute hang on the conserved singlet. I had this guard inside is_hosted() and
      then DUPLICATED THE LOOP IN A GATE WITHOUT IT. Factored here so there is one copy.
    """
    if a == 0:
        return None
    a = abs(a)
    while a > 1 and a.denominator == 1 and a % 4 == 0:
        a //= 4
    while a < 1:
        a *= 4
    return a == 1


def is_hosted(x):
    """x = +-phi^n . 2^k  <=>  N(x) = +-4^k, and the norm PINS k first."""
    if x is None:
        return False
    n = norm(x)
    if n == 0:
        return False
    a, k = abs(n), 0
    while a > 1 and a.denominator == 1 and a % 4 == 0:
        a //= 4
        k += 1
    while a < 1:
        a *= 4
        k -= 1
    if a != 1:
        return False
    cand = ONE
    for _ in range(abs(k)):
        cand = cand * Q5(2, 0) if k > 0 else cand / Q5(2, 0)
    for e in range(-10, 11):
        p = ONE
        for _ in range(abs(e)):
            p = p * PHI if e > 0 else p / PHI
        for s in (1, -1):
            if ((p * cand * Q5(s, 0)) - x).is_zero():
                return True
    return False


class TopRetention(Top):
    """datum = a SECTOR'S CHARACTER. stratum = mu (SHARED with top_coupling). value = hosted?"""

    name = "top_retention"
    LEVEL = "SECTOR"
    owns = ("pf/scale.py (the hosting predicate N(m) = +-4^k) ; pf/resolvent.py (tau_d) ; "
            "the ladder's 'EXACTLY 4 OF 9 RETENTIONS HOSTED' and odd(12600) = 3.5.7 census")

    FAULT_SITES = ("norm_drops_cross",   # N = p^2 - q^2, dropping the pq cross term
                   "accept_any_norm",    # call everything hosted
                   "host_from_mu")       # test mu for hosting instead of tau

    def __init__(self, nodes=None):
        Top.__init__(self, nodes)
        self.c = TopCoupling(self.nodes)     # COMPOSE: reuse the stratum, add none
        self.ie, self.iS = self.c.ie, self.c.iS

    def accepts(self, d):
        return isinstance(d, (list, tuple)) and len(d) == 9

    def stratum_of(self, chi):
        return self.c.stratum_of(chi)        # ⚑ THE SAME stratum as top_coupling

    def value_of(self, mu):
        if self.planted("accept_any_norm"):
            return True
        if self.planted("host_from_mu"):
            return is_hosted(mu)
        den = ONE - mu
        tau = ONE if den.is_zero() else ONE / den
        return is_hosted(tau)

    # ---- the reason, exposed so the next question can reach it ----
    def ratio(self, chi):
        """N(dim - chi(S)) / dim^2 -- the quantity whose power-of-four-ness decides."""
        dim = Q5(int(chi[self.ie].p), 0)
        d = dim - chi[self.iS]
        n = norm(d)
        if self.planted("norm_drops_cross"):
            n = d.p * d.p - d.q * d.q
        return n / (int(chi[self.ie].p) ** 2)

    def odd_primes(self, chi):
        """the odd primes in the numerator/denominator of the ratio -- the failure's signature"""
        r = self.ratio(chi)
        out = set()
        if r == 0:
            return out
        for v in (r.numerator, r.denominator):
            v = abs(int(v))
            for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
                while v % p == 0:
                    out.add(p)
                    v //= p
        return out


def main():
    R = Report("top_retention -- WHICH RETENTIONS THE CARRIER CAN HOST")
    t = TopRetention()
    chis = t.c.sectors()

    hosted = [c for c in chis if t.read(c)]
    hd = sorted(int(c[t.ie].p) for c in hosted)
    nd = sorted(int(c[t.ie].p) for c in chis if not t.read(c))
    R.say("  HOSTED dims %s  ·  UNHOSTED dims %s" % (hd, nd))
    R.check("⚑ EXACTLY FOUR OF NINE retentions are HOSTED, dims [1,2,2,5]",
            len(hosted) == 4 and hd == [1, 2, 2, 5],
            fault=len(hosted) == 9,
            detail="matching the ladder's own count; the fault arm is 'everything hosted', "
                   "which a broken norm would produce")

    # ⛔ THE REFUTED HYPOTHESIS, KEPT FALSIFIED
    div30_h = all(30 % d == 0 for d in hd)
    div30_n = all(30 % d == 0 for d in nd)
    R.check("⛔ MY HYPOTHESIS IS FALSE: 'divides 30' does NOT separate hosted from unhosted",
            div30_h and not div30_n,
            fault=div30_h and div30_n,
            detail="dims 3 and 6 DIVIDE 30 and are UNHOSTED; dim 4 does NOT divide 30 and is "
                   "also unhosted. The cosine rule (hosted <=> 15 does not divide k) DOES NOT "
                   "TRANSFER to the retentions. Recorded so it is not re-proposed.")

    # ⚑ the criterion that IS true
    ok = True
    for c in chis:
        p4 = pow4(t.ratio(c))
        if p4 is None:
            # the conserved singlet: dim - chi(S) = 0, so there is no ratio to test.
            # Pi supplies tau = 1 there, and 1 IS hosted. Handled, not swept.
            if not t.read(c):
                ok = False
            continue
        if p4 != bool(t.read(c)):
            ok = False
    R.check("⚑⚑ HOSTED <=> N(dim - chi(S)) / dim^2 IS A POWER OF FOUR, all 9 sectors",
            ok,
            fault=not ok,
            detail="read off the character's OWN entries: dim = chi(e), chi(S). dim 2 gives "
                   "1/4 = 4^-1 (2 - phi IS phi^-2); dim 5 gives 25/25 = 1 = 4^0 because "
                   "chi(S) = 0 EXACTLY.")

    # ⚑⚑⚑ the independent arrival at odd(12600)
    primes = set()
    for c in chis:
        if not t.read(c):
            primes |= t.odd_primes(c)
    R.check("⚑⚑⚑ THE FIVE FAILURES CARRY EXACTLY THE ODD PRIMES {3,5,7} === odd(12600)",
            primes == {3, 5, 7},
            fault=primes == set(),
            detail="%s -- derived from the CHARACTER TABLE with NO reference to 12600, and "
                   "it reproduces the ladder's census of the five unhosted modes, "
                   "multiplicity aside. An independent arrival." % sorted(primes))

    R.check("⛔ the top REFUSES an index", _rej(t), fault=not _rej(t),
            detail="read(2) must raise; only a character is accepted")

    R.say()
    R.say("  ⚠ THIS DOES NOT MAKE zresolv9 CHEAPER. The five unhosted retentions are REAL")
    R.say("    EIGENVALUES; only their SCALE is unhostable. 'The hosted four are a read' is")
    R.say("    the claim. 'The resolvent is now free' is NOT -- 120635Z retracted exactly")
    R.say("    that overreach once already.")
    return R.done()


def _rej(t):
    try:
        t.read(2)
    except TopError:
        return True
    return False


if __name__ == "__main__":
    sys.exit(main())
