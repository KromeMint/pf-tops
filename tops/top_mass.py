#!/usr/bin/env python3
"""top_mass.py -- F15's NATIVE MASS LAW, COMPUTED EXACTLY. The mass IS a norm.

F15 (C-PrimeFramework_FieldEquations, the CO's copy):
    over matter lattice {1,3,3',5}:  mass = {12, 4, 4, 0}
    "Neighbour class C: 12 elements, theta = pi/5, chi_d = sin(d.theta)/sin(theta),
     lambda_d = 12.chi_d/d. Over the matter lattice lambda_d splits into TWO CHANNELS:
     MASS m_d = sqrt|lambda_d . lambda_d^gal| (Galois-INVARIANT) and
     AMPLIFICATION r_d = lambda_d/lambda_d^gal (Galois-COVARIANT)."
Contamination audit, the corpus's own row: F15 is "clean (no mass input)".

=== ⚑ NO SINE IS EVER TAKEN. THE BUDGET COLUMN IS EXACT IN Q(phi) ===
chi_d = sin(d.theta)/sin(theta) at theta = pi/5 is the Chebyshev U_{d-1}(cos pi/5), and
cos(pi/5) = phi/2 EXACTLY, so with phi^2 = phi+1:
    chi_1 = 1                              = 1
    chi_2 = 2x                             = phi
    chi_3 = 4x^2 - 1   = phi^2 - 1         = phi
    chi_4 = 8x^3 - 4x  = phi^3 - 2phi      = 1
    chi_5 = 16x^4-12x^2+1 = phi^4-3phi^2+1 = 0      <- the 5-plet is massless, DERIVED
⇒ chi_d(C) = {1, phi, phi, 1, 0}, which is the corpus's own budget column. "sin(pi/5) is a
  square root the carrier never takes" (pf/core24.py:48) -- and it never does here either.

=== ⚑⚑ WHY THE SPECTRUM IS phi-FREE INTEGERS, WHICH F15 STATES BUT DOES NOT EXPLAIN ===
    m_d = sqrt| lambda_d . lambda_d^gal |   and   x . x^gal IS THE FIELD NORM N(x)
⇒⇒ THE MASS IS THE SQUARE ROOT OF THE NORM:  m_d = sqrt|N(lambda_d)|.
   That is why it is Galois-invariant (a norm is), and why {12,4,4,0} is integral even though
   lambda_3 = 4phi is not: N(4phi) = -16, and sqrt|-16| = 4.
⚑ AND IT IS THE SAME NORM THE HOSTING PREDICATE USES (N(m) = +-4^k, pf/scale.py). One
  instrument, two jobs: it decides what the carrier can HOST and it sets the mass channel.

=== ⛔ THE CORPUS SUPPLIES ITS OWN NEGATIVE CONTROL, AND IT IS GATED HERE ===
"The Sym tower {12,6,4,3,.,2} is NOT the matter lattice (R26)." The Sym tower is what you get
from lambda_d = 12.chi_d/d WITHOUT restricting to {1,3,3',5}. Gated below so the matter lattice
is shown to be a RESTRICTION that matters, not a relabelling of the whole spectrum.

⛔ MAPPING TO SPECIFIC SM MASSES IS **COMPARISON**, and the corpus says so: "(12-state vector
  lattice vs 15-state chiral generation)". NO SM NUMBER ENTERS THIS FILE. The word "mass" here
  is F15's channel name, not a kilogram.
=== ⚑ THREE-WAY AGREEMENT, AND ONE OF THE THREE IS SEVEN WEEKS OLD ===
                      this top (EXACT)   R32_massbridge_verify (FLOAT)   R32 cold audit
  chi_d(C) d=1..6     1,phi,phi,1,0,-1   1.0,1.618,1.618,1.0,0.0,-1.0   {1,phi,phi,1,0,-1}
  masses {1,3,3',5}   12, 4, 4, 0        12.0000 4.0000 4.0000 0.0000   {12,4,4,0}
  amplification r_3   -phi^2             -2.6180                        -phi^2
⇒ The exact Q(phi) route and the September float route agree, and both match the ledger.

⛔ AND THE TRAP THE COLD AUDIT CAUGHT ME IN, RE-MEASURED HERE: sigma does NOT permute 2I.
  It FIXES the 24 Hurwitz units (2T) and EJECTS the other 96. ⇒ sigma is legitimate on Q(phi)
  VALUES -- which is all this top uses it for -- and ILLEGITIMATE on carrier ELEMENTS. The
  mass bridge is a coincidence INTERNAL to 2I, which the audit notes is STRONGER than the
  sigma-permutation reading I had assumed.

⚠ DECLARED: exact Q(phi) throughout; no float, no sine, no mass input. NO RTL, NO SILICON.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, TopError                          # noqa: E402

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

ONE, PHI, Z = Q5(1, 0), Q5(0, 1), Q5(0, 0)
MATTER = ("1", "3", "3'", "5")          # F15's matter lattice, referee Item 4


def gal(x):
    """sigma: phi -> 1-phi = psi. (p + q.phi) -> (p+q) - q.phi."""
    return Q5(x.p + x.q, -x.q)


def norm(x):
    """N(x) = x . x^gal = p^2 + pq - q^2. THE SAME instrument the hosting predicate uses."""
    return x.p * x.p + x.p * x.q - x.q * x.q


def chi(d):
    """chi_d = U_{d-1}(cos pi/5) with cos pi/5 = phi/2 EXACTLY. No sine is taken."""
    x = PHI / Q5(2, 0)
    u0, u1 = ONE, Q5(2, 0) * x
    if d == 1:
        return u0
    for _ in range(d - 2):
        u0, u1 = u1, Q5(2, 0) * x * u1 - u0
    return u1


def lam(d):
    """lambda_d = 12 . chi_d / d"""
    return Q5(12, 0) * chi(d) / Q5(d, 0)


class TopMass(Top):
    """datum = a matter-lattice LABEL's lambda (an exact Q5). stratum = N(lambda). value = mass."""

    name = "top_mass"
    LEVEL = "SECTOR"
    owns = ("F15 (matter lattice {1,3,3',5}, mass = {12,4,4,0}, 'clean (no mass input)') ; "
            "R25-R26 ; the norm instrument from pf/scale.py")

    FAULT_SITES = ("drop_galois",      # m = |lambda| instead of sqrt|lambda . lambda^gal|
                   "norm_no_cross",    # N = p^2 - q^2, dropping the pq term
                   "sym_tower")        # do not restrict to the matter lattice

    def accepts(self, d):
        return isinstance(d, Q5)

    def stratum_of(self, L):
        n = norm(L)
        if self.planted("norm_no_cross"):
            n = L.p * L.p - L.q * L.q
        if self.planted("drop_galois"):
            n = L.p * L.p            # pretend lambda is rational and square it
        return n

    def value_of(self, n):
        """m = sqrt|N|. Integral exactly when |N| is a perfect square -- and over the matter
        lattice it always is, which is the content."""
        a = abs(n)
        r = int(a ** 0.5 + 0.5) if a == int(a) else None
        if r is not None and r * r == a:
            return r
        return None                  # NOT an integer: reported as such, never rounded

    def lattice(self):
        """the four matter-lattice lambdas, 3' being the Galois conjugate of 3"""
        if self.planted("sym_tower"):
            return [lam(d) for d in (1, 2, 3, 4, 5)]
        return [lam(1), lam(3), gal(lam(3)), lam(5)]

    def amplification(self, L):
        """r_d = lambda / lambda^gal -- the Galois-COVARIANT partner channel"""
        g = gal(L)
        return None if g.is_zero() else L / g


def main():
    R = Report("top_mass -- F15's NATIVE MASS LAW")
    t = TopMass()

    # ---------- THE CALCULATION, SHOWN ----------
    R.say("--- THE BUDGET COLUMN, exact in Q(phi). cos(pi/5) = phi/2, NO SINE TAKEN ---")
    R.say("    %-4s %-14s %-16s %s" % ("d", "chi_d", "lambda_d = 12chi/d", "N(lambda_d)"))
    for d in (1, 2, 3, 4, 5):
        L = lam(d)
        R.say("    %-4d %-14s %-16s %s" % (d, chi(d), L, norm(L)))
    chis = [chi(d) for d in (1, 2, 3, 4, 5)]
    R.check("⚑ chi_d(C) === {1, phi, phi, 1, 0} -- the corpus's own budget column",
            [str(c) for c in chis] == ["Q5(1,0)", "Q5(0,1)", "Q5(0,1)", "Q5(1,0)", "Q5(0,0)"],
            fault=all((c - ONE).is_zero() for c in chis),
            detail="chi_5 = phi^4 - 3phi^2 + 1 = 0 EXACTLY, so the 5-plet is massless "
                   "DERIVED, not imposed -- F15's 'forced, not imposed'")

    R.say()
    R.say("--- ⚑⚑ THE MASS CHANNEL: m_d = sqrt|lambda . lambda^gal| = sqrt|N(lambda)| ---")
    R.say("    %-5s %-14s %-14s %-12s %-8s %s"
          % ("plet", "lambda", "lambda^gal", "N", "mass", "amplification r_d"))
    lat = t.lattice()
    masses = []
    for lbl, L in zip(MATTER, lat):
        m = t.read(L)
        masses.append(m)
        r = t.amplification(L)
        R.say("    %-5s %-14s %-14s %-12s %-8s %s"
              % (lbl, L, gal(L), norm(L), m, r if r is not None else "-- (lambda = 0)"))

    R.check("⚑⚑ THE SPECTRUM IS {12, 4, 4, 0} -- phi-FREE INTEGERS",
            masses == [12, 4, 4, 0],
            fault=masses == [12, 6, 4, 3],
            detail="computed, not quoted. INTEGRAL BECAUSE THE MASS IS A NORM'S SQUARE ROOT: "
                   "N(4phi) = -16 and sqrt|-16| = 4, even though 4phi is not rational. "
                   "That is WHY F15's spectrum is phi-free, which F15 states but does not say.")

    R.check("⚑ the 3/3' DEGENERACY IS A CONSEQUENCE, not an input",
            masses[1] == masses[2] and not (lat[1] - lat[2]).is_zero(),
            fault=(lat[1] - lat[2]).is_zero(),
            detail="lambda_3 = %s and lambda_3' = %s are DIFFERENT, yet N is the same -- a "
                   "norm is Galois-invariant. The fault arm is 'they were the same lambda all "
                   "along', which would make the degeneracy trivial." % (lat[1], lat[2]))

    R.check("⚑ the 5-plet is UNIQUELY massless",
            masses.count(0) == 1 and masses[3] == 0,
            fault=masses.count(0) == 0,
            detail="chi_5 = 0 exactly ⇒ lambda_5 = 0 ⇒ m_5 = 0. 'Forced, not imposed.'")

    R.check("⚑ AMPLIFICATION is the Galois-COVARIANT partner: r_3 = -phi^2, r_3' = -psi^2",
            (t.amplification(lat[1]) - (Q5(0, 0) - PHI * PHI)).is_zero()
            and (t.amplification(lat[2]) - (Q5(0, 0) - gal(PHI) * gal(PHI))).is_zero(),
            fault=(t.amplification(lat[1]) - ONE).is_zero(),
            detail="the mass channel is Galois-INVARIANT and this one is Galois-COVARIANT; "
                   "F15 keeps them apart and so does this top")

    # ---------- THE COMPARISONS ----------
    R.say()
    R.say("--- ⛔ COMPARISON 1: THE CORPUS'S OWN NEGATIVE -- the Sym tower is NOT this ---")
    st = TopMass()
    st.plant("sym_tower")
    sym = [st.read(L) for L in st.lattice()]
    R.say("    Sym tower (d = 1..5, UNRESTRICTED) : %s" % sym)
    R.say("    matter lattice {1,3,3',5}          : %s" % masses)
    R.check("⛔ the Sym tower {12,6,4,3,0} DIFFERS from the matter lattice {12,4,4,0}",
            sym != masses,
            fault=sym == masses,
            detail="R26: 'The Sym tower is NOT the matter lattice.' So restricting to "
                   "{1,3,3',5} is a REAL restriction, not a relabelling. Without this the "
                   "spectrum claim would be about the whole character table.")

    R.say()
    R.say("--- ⚑ COMPARISON 2: the mass norm IS the hosting norm ---")
    hostable = [(lbl, norm(L), _p4(abs(norm(L)))) for lbl, L in zip(MATTER, lat)]
    for lbl, n, h in hostable:
        R.say("    %-5s N = %-6s  |N| a power of 4? %s" % (lbl, n, h))
    R.check("⚑ ONE INSTRUMENT, TWO JOBS: the same N decides HOSTING and sets the MASS",
            all(norm(L) == (L * gal(L)).p for L in lat if not L.is_zero()),
            fault=not all(norm(L) == (L * gal(L)).p for L in lat if not L.is_zero()),
            detail="N(x) = x . x^gal identically, so F15's mass channel and pf/scale.py's "
                   "hosting predicate are the SAME function used for different purposes")

    R.say()
    R.say("--- ⛔ COMPARISON 3: THE sigma TRAP FROM MY OWN R32 COLD AUDIT ---")
    R.say("    R32_MASS-BRIDGE_COLD-AUDIT (031603Z SEP, mine): 'Corrected my own scaffolding:")
    R.say("    I assumed sigma: sqrt5 -> -sqrt5 PERMUTES 2I -- FALSE. sigma fixes all 24")
    R.say("    Hurwitz units (2T) and EJECTS all 96 icosians.'")
    from tops.base import carrier as _carrier
    N = _carrier()
    S = {n.q for n in N}

    def sig_el(q):
        return tuple((a + b, -b) for (a, b) in q.q)

    fixed = sum(1 for n in N if sig_el(n) == n.q)
    inside = sum(1 for n in N if sig_el(n) in S)
    R.say("    MEASURED NOW: sigma fixes %d, lands inside 2I on %d, EJECTS %d"
          % (fixed, inside, 120 - inside))
    R.check("⛔ sigma does NOT permute the carrier -- 24 fixed (2T), 96 EJECTED",
            fixed == 24 and inside == 24,
            fault=inside == 120,
            detail="the fault arm is 'sigma permutes all 120', which is the FALSE assumption "
                   "the cold audit caught me making. ⇒ sigma is legitimate on Q(phi) VALUES "
                   "(which is all this top uses it for) and ILLEGITIMATE on carrier ELEMENTS. "
                   "The mass bridge is a coincidence INTERNAL to 2I, not a sigma-permutation.")

    R.check("⚑ chi_6 === -1, completing the audit's column {1,phi,phi,1,0,-1}",
            (chi(6) - Q5(-1, 0)).is_zero(),
            fault=(chi(6) - ONE).is_zero(),
            detail="matches R32_massbridge_verify's float column [1, 1.618, 1.618, 1, 0, -1] "
                   "-- an EXACT top agreeing with a FLOAT script written seven weeks earlier")

    R.say()
    R.say("  ⛔ MAPPING TO SM MASSES IS **COMPARISON**, and the corpus says so: '12-state")
    R.say("    vector lattice vs 15-state chiral generation'. NO SM NUMBER ENTERS THIS FILE.")
    R.say("    'Mass' here is F15's channel name. The contamination row reads 'clean (no")
    R.say("    mass input)' and this top keeps it that way.")
    return R.done()


def _p4(a):
    if a == 0:
        return "n/a (zero)"
    while a > 1 and a % 4 == 0:
        a //= 4
    return "yes" if a == 1 else "no"


if __name__ == "__main__":
    sys.exit(main())
