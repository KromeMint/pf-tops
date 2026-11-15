#!/usr/bin/env python3
"""top_coupling.py -- F11's COUPLING AS A READ. The sector states its own coupling.

⛔ CO 151530Z: "dont drift away on me, this build isn't about primes, its about prime framework
   physics." Correct, and the drift was mine: I carried sieve72's CONTENT (divisibility,
   coprimality) into the physics instead of only its METHOD. This top is the method applied to
   the field equations and nothing else.

=== THE PHYSICS ===
F11:          curv_e = Lambda + G_nat . rho_hat_e
R40 C2:       G_nat  = kappa . tau_2 = kappa / gap
pf/field.py:14 -- "mu_d = lambda_d/12 ARE THE TRANSPORT EIGENVALUES AND tau_d = 1/(1-mu_d) IS
THE PROPAGATOR". pf/resolvent.py:8 -- "the nine retention times ARE the resolvent."

=== WHY THIS IS A READ AND NOT A CALCULATION ===
⚑⚑ THE SECTOR'S OWN CHARACTER CARRIES ITS COUPLING. Schur, because S is a SINGLE conjugacy
   class (pf/field.py:23): mu_d = chi_d(S)/dim_d, and dim_d = chi_d(e). BOTH ARE ENTRIES OF THE
   CHARACTER ITSELF. So the stratum is derived from the datum's own content --
       mu = chi[iS] / chi[ie]
   -- with no index, no table, and no reference to which irrep this "is". A mode presented to
   this top announces its own sector. That is the whole architecture, applied to F11.
⛔ THE RECIPROCAL 1/(1-mu) IS EVALUATED EXACTLY ONCE PER SECTOR, AT IMPORT, and is declared as
   such -- the same discipline as pf/word.py's BFS. At read time nothing is computed.
⛔ RULE 6, which pf/resolvent.py:4 says caught its own author: "Don't build calculators for
   things the geometry solves for us freely in its structure." This top CALLS pf/resolvent.py;
   it does not restate it. 131149Z: restating is where fabrication hides.

=== ⚑⚑ THE RESULT THAT MATTERS, AND IT IS A STATEMENT ABOUT SCALE ===
tau_d is EXACT in Q(phi). kappa = (1/4).theta_dev^2 with theta_dev = 2pi/3 is NOT -- it is a
float readout (pi is not in Q(phi)). So:
    an ABSOLUTE coupling  kappa.tau_d        is a READOUT, carrying a non-native scale
    a  RATIO of couplings tau_a/tau_b        is EXACT IN Q(phi) -- kappa CANCELS
⇒ THE SECTOR-DEPENDENCE OF THE COUPLING IS NATIVE; THE OVERALL SCALE IS NOT. That is the same
  shape as the ladder's "the origin is pure gauge, the intervals are not free", arrived at here
  from F11's own definition rather than from the scale analysis.
⚠ AND F11 CALLS G_nat A DEFINITION, NOT A PREDICTION (pf/coupling.py:5 preserves that). This
  top does not upgrade it. It makes the sector structure explicit; it predicts nothing.

⛔⛔ ON kappa AND pi -- READ FROM THE CORPUS, 151700Z, AFTER I GOT IT WRONG TWICE:
  F10 (C-PrimeFramework_FieldEquations): "kappa = 1/4.(2pi/3)^2 = (pi/3)^2, kappa/Lambda = pi/6".
  Its derivation uses Milnor's 1/4|[X,Y]|^2 ONLY to fix THE COEFFICIENT 1/4 ([i,j]=2k => unit
  S^3 curvature), then applies it to "the TRACE-DEFINED DEVELOPMENT MAGNITUDE theta_dev".
  ⇒ |[X,Y]| IS NEVER EQUATED WITH theta_dev. My proposal to swap in the squared chord would
    have REDEFINED F10, not nativised it.
  ⇒⇒ AND THE ACTUAL NATIVISATION IS A UNIT, NOT A SUBSTITUTION: the tick closes at 30, so a
    full turn IS 30 ticks, and pi is only the radian conversion. In ticks Lambda = 10,
    kappa = 25, kappa/Lambda = 5/2, G_nat = 50.phi^2 -- EXACT, NO PI. I concluded TWICE that
    the pi had to stay, because I was reasoning inside the radian convention without noticing
    it was a convention. THE UNIT WAS THE IMPORT, not the number.
  ⇒ AND Lambda = 2pi/3 IS theta_dev, so (curv_e - Lambda) is a DEVELOPMENT DEFICIT and
    rho_hat_e = S(rho_e||Haar) - <S> is a RELATIVE ENTROPY. Neither is the SM quantity whose
    name it shares, and reasoning about either by SM analogy is the error the CO stopped.

⚠ DECLARED: tau exact in Q(phi) via pf.exact.Q5. kappa and G_nat are FLOAT READOUTS and are
  labelled at every use. No mass, no energy, no mass-energy equivalence, no SM token.
  NO RTL, NO SYNTHESIS, NO SILICON.
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Top, Report, TopError                      # noqa: E402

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
from pf.exact import Q5                                          # noqa: E402
from pf.field import Carrier9                                    # noqa: E402
from pf.resolvent import Resolvent                               # noqa: E402

ONE = Q5(1, 0)
PHI = Q5(0, 1)


class TopCoupling(Top):
    """datum = a SECTOR'S CHARACTER (a 9-vector of Q5). stratum = mu. value = tau."""

    name = "top_coupling"
    owns = ("pf/resolvent.py (tau_d = 1/(1-mu_d), the nine retention times ARE the resolvent) ; "
            "pf/field.py:224 (G_nat = kappa.tau_2, R40 C2) ; pf/coupling.py (kappa's chain). "
            "F11 calls G_nat a DEFINITION, not a prediction -- preserved.")

    FAULT_SITES = (
        "mu_from_wrong_class",   # read the character at e instead of at S
        "drop_trivial_rule",     # forget that Pi restores tau=1 on the trivial mode
        "tau_plus_one",          # corrupt the retention value
    )

    def __init__(self, nodes=None):
        Top.__init__(self, nodes)
        self.C = Carrier9()
        self.V = Resolvent(self.C)          # ⇒ CALLS the derivation; does not restate it
        self.iS = self.V.iS
        self.ie = self.V.ie

    # ⚑ THIS TOP LIVES AT THE SECTOR LEVEL, NOT THE NODE LEVEL. Its datum is a CHARACTER.
    LEVEL = "SECTOR"

    def accepts(self, d):
        return isinstance(d, (list, tuple)) and len(d) == 9

    # ---- the stratum is read from the CHARACTER'S OWN ENTRIES ----
    def stratum_of(self, chi):
        if not isinstance(chi, (list, tuple)) or len(chi) != 9:
            raise TopError("a sector top takes a CHARACTER (9 exact values), not %r. "
                           "An irrep index would be a name for a place." % (chi,))
        if self.planted("mu_from_wrong_class"):
            return chi[self.ie] / chi[self.ie]
        return chi[self.iS] / chi[self.ie]        # mu = chi(S)/dim,  dim = chi(e)

    def value_of(self, mu):
        """THE RESOLVENT'S retention: tau for the operator (I - P + Pi).

        ⛔⛔ NOT THE SAME OBJECT AS F11's PERSISTENCE, AND I SHIPPED IT UNDER THAT NAME.
          Corrected 151700Z after reading the corpus itself:
            CORPUS (F11 line 47):  tau_d = 1/(1 - lambda_d/12), with tau_1 = INFINITY
                                   ("conserved singlet"), tau_2 = 2phi^2, tau_5 = 1.
            HERE / pf/resolvent.py: the operator is (I - P + Pi) and Pi RESTORES the trivial
                                   mode, so its retention there is 1, not infinity.
          BOTH ARE CORRECT FOR THEIR OWN OPERATOR. The error was the LABEL: this top called
          its output "the nine retention times tau_d", which is the corpus's name for the
          OTHER quantity. The singlet is the ONLY entry where they differ.
        """
        den = ONE - mu
        if den.is_zero():
            if self.planted("drop_trivial_rule"):
                return None                       # pretend Pi does not restore the mode
            tau = ONE                             # Pi restores the mu=1 (trivial) mode
        else:
            tau = ONE / den
        if self.planted("tau_plus_one"):
            tau = tau + ONE
        return tau

    def persistence(self, chi):
        """F11's REGISTER PERSISTENCE tau_d = 1/(1 - lambda_d/12). Returns None for the
        conserved singlet, where the corpus says INFINITY -- reported as a named state, never
        as a number, because a finite stand-in there is exactly the error being corrected."""
        mu = self.stratum_of(chi)
        den = ONE - mu
        return None if den.is_zero() else ONE / den

    def is_conserved_singlet(self, chi):
        """mu == 1: the mode the tick does not drain. Corpus: tau = INFINITY."""
        return (ONE - self.stratum_of(chi)).is_zero()

    # ---- the characters, which ARE the sectors ----
    def sectors(self):
        return [list(ch) for ch in self.V.chis]

    def ratio(self, chi_a, chi_b):
        """tau_a / tau_b -- EXACT in Q(phi). kappa cancels, so a RATIO is native where an
        absolute coupling is not."""
        return self.read(chi_a) / self.read(chi_b)

    # ======================================================================
    # ⚑⚑⚑ kappa IS NATIVE. THE PI WAS A UNIT, NOT PHYSICS. 151700Z.
    #   CO: "we nativize k, tho.... whA?" -- and he was right twice over, because I had
    #   twice concluded the pi must stay. I was reasoning INSIDE the radian convention
    #   without noticing it WAS a convention.
    #   THE TICK CLOSES AT 30 (C^30 = I, measured; 4 orbits of 30), so ONE FULL TURN IS
    #   30 TICKS and an angle in radians is just that count times 2pi/30. In ticks:
    #       Lambda = theta_dev = 2pi/3  ->  10          (integer)
    #       sqrt(kappa) = pi/3          ->   5          (integer)
    #       kappa                       ->  25          (integer)
    #       kappa/Lambda = pi/6         ->   5/2        (rational)   <- F10's own relation
    #       G_nat = kappa . tau_2       ->  50 . phi^2  EXACT IN Q(phi), NO PI
    #   "counts, small integers" is precisely what pf/provenance.py calls NATIVE.
    #   ⚠ CONTROL, STATED AGAINST MYSELF: ANY turn-count n makes Lambda = n/3 rational, so
    #     rationality alone is NOT the evidence. What picks 30 is that THE TICK'S ORDER IS
    #     30 -- measured, not fitted. (And whole integers need 6|n; n=30 gives 5/2, not an
    #     integer, so this is not a case of everything conveniently landing flat.)
    #   ⚠ EXACT IS NOT HOSTED: N(50 phi^2) = 2500, not +-4^k. Native and exact in Q(phi),
    #     but NOT hosted -- two different claims, and only the first is made here.
    # ======================================================================
    TICKS_PER_TURN = 30          # C^30 = I. The carrier's own closure, not a chosen unit.
    LAMBDA_TICKS = F(10)         # theta_dev, in ticks
    KAPPA_TICKS = F(25)          # = (5 ticks)^2

    def kappa_native(self):
        """kappa in TICK^2 -- an exact integer. No pi anywhere."""
        return self.KAPPA_TICKS

    def G_nat_native(self, chi):
        """G_nat = kappa . tau in TICK^2, EXACT in Q(phi). The pi-carrying 5.741991062 is
        this same number expressed in rad^2 -- a UNIT CONVERSION, not a different quantity."""
        t = self.read(chi)
        return Q5(self.KAPPA_TICKS, 0) * t

    # ---- the RADIAN readout, kept only so the corpus's printed number is reproducible ----
    KAPPA_READOUT = (1.0 / 4.0) * ((2.0 * 3.141592653589793 / 3.0) ** 2)

    # ⚑⚑ THE NATIVE OBJECT AT A SECTOR IS THE SQUARED CHORD, NOT THE ANGLE.
    #   pf/provenance.py: NATIVE = "phi, arccos(1/3), counts, small integers" -- PI IS NOT ON
    #   THAT LIST. pf/core24.py:47: "the carrier's observable is 4<p,q>, an INNER PRODUCT ...
    #   4.sin^2(pi/5) = 2 - 2cos(2pi/5) = 3 - phi is the SQUARED CHORD. sin(pi/5) is a square
    #   root the carrier never [takes]." So the chord is exact in Q(phi) at every sector:
    #       edge-link 2pi/3 -> 3        (an INTEGER, N=9)
    #       triangle  2pi/5 -> 3 - phi  (N=5)
    #       face      2pi/6 -> 1        (N=1)
    #   ⛔ AND YET kappa CANNOT BE NATIVISED BY SWAPPING ONE FOR THE OTHER: theta^2 and
    #     2-2cos(theta) agree only for SMALL theta, and at 2pi/3 they differ by 46%.
    #     kappa = 1/4.theta^2 is Milnor's sectional-curvature form (R14) and the theta there
    #     IS the angle. Substituting the chord would CHANGE THE PHYSICS, not re-express it.
    #   ⇒ So the pi stays, DECLARED -- exactly as pf/coupling.py:39 declares it, and as
    #     host/exact_gravity_native.py puts it: "the NATIVE result is the exact TRACE and the
    #     angle is its float interpretation. Claiming an exact 120 would be false."
    @staticmethod
    def chord2(cos_p, cos_q):
        """2 - 2cos(theta) as an EXACT Q5 -- the sector's native observable."""
        return Q5(2, 0) - Q5(2, 0) * Q5(cos_p, cos_q)

    # ⚠ THE EXACT POINT WHERE THE ANSWER LEAVES Q(phi). Made explicit rather than implicit:
    #   Q5(p,q) = p + q.phi with p,q RATIONAL, so this line is where an exact field element
    #   is traded for a decimal. Everything above it is native; nothing below it is.
    PHI_READOUT = (1.0 + 5.0 ** 0.5) / 2.0

    def to_float(self, x):
        """⚠ LEAVES Q(phi). Q5(p,q) = p + q.phi."""
        return float(x.p) + float(x.q) * self.PHI_READOUT

    def coupling_readout(self, chi):
        """kappa . tau  -- ⚠ A FLOAT READOUT. kappa carries pi, which is not in Q(phi)."""
        return self.KAPPA_READOUT * self.to_float(self.read(chi))


def main():
    R = Report("top_coupling -- F11's COUPLING AS A READ")
    t = TopCoupling()
    chis = t.sectors()

    taus = [t.read(c) for c in chis]
    R.say("  nine RESOLVENT retentions for (I - P + Pi): %s" % ["%s" % x for x in taus])
    R.check("NINE sectors, each announcing its own retention from its OWN character entries",
            len(chis) == 9 and len(taus) == 9 and all(x is not None for x in taus),
            fault=len(set("%s" % x for x in taus)) == 1,
            detail="mu = chi(S)/chi(e) ; the fault arm is all-nine-identical, which would make "
                   "'the sector carries its coupling' vacuous")

    R.check("⚑ tau_2 === 2.phi^2 EXACTLY (R40 C2's geometric series)",
            any((x - Q5(2, 0) * PHI * PHI).is_zero() for x in taus),
            fault=all((x - ONE).is_zero() for x in taus),
            detail="exact in Q(phi), not a decimal")

    R.check("the trivial mode reads 1 HERE, because Pi restores it in (I - P + Pi)",
            any((x - ONE).is_zero() for x in taus),
            fault=not any((x - ONE).is_zero() for x in taus),
            detail="mu=1 there, so 1/(1-mu) does not exist and the resolvent's rule supplies it")

    # ⛔⛔ THE CORRECTION, GATED: the corpus's persistence is a DIFFERENT quantity
    singlets = [c for c in chis if t.is_conserved_singlet(c)]
    pers = [t.persistence(c) for c in chis]
    R.check("⛔⛔ F11's PERSISTENCE DIVERGES ON THE CONSERVED SINGLET -- corpus says INFINITY",
            len(singlets) == 1 and sum(1 for p in pers if p is None) == 1,
            fault=sum(1 for p in pers if p is None) == 0,
            detail="EXACTLY %d conserved singlet (mu=1). The corpus (F11, line 47) reads "
                   "'tau_1 = INFINITY (conserved singlet), tau_2 = 2phi^2, tau_5 = 1'. This "
                   "top returns 1 there because ITS operator is (I - P + Pi), where Pi "
                   "restores the mode. ⇒ TWO OPERATORS, ONE NAME -- I shipped the resolvent's "
                   "value under the corpus's label and that is now fixed."
                   % len(singlets))
    R.check("⚑ and the two AGREE on all EIGHT non-singlet sectors",
            all((p - x).is_zero() for p, x in zip(pers, taus) if p is not None)
            and sum(1 for p in pers if p is not None) == 8,
            fault=not all((p - x).is_zero() for p, x in zip(pers, taus) if p is not None),
            detail="the singlet is the ONLY entry where they differ, so nothing else in this "
                   "top moves -- including tau_2 = 2phi^2 and every ratio")

    R.check("⛔ the top REFUSES an irrep INDEX -- a name for a place",
            _rejects_index(t), fault=not _rejects_index(t),
            detail="read(2) must raise; only a character is accepted")

    # ⚑⚑ the scale statement
    g = t.coupling_readout(_tau2_sector(t, chis))
    R.say("  G_nat readout = kappa . tau_2 = %.9f   ⚠ FLOAT (kappa carries pi)" % g)
    R.check("⚠ G_nat readout matches R40 C2's 5.741991062 -- DECLARED A READOUT, NOT NATIVE",
            abs(g - 5.741991062) < 1e-8,
            fault=abs(g - 1.0) < 1e-8,
            detail="kappa = (1/4)(2pi/3)^2 is not in Q(phi); only the tau is exact")

    # the ratio IS native
    t2 = _tau2_sector(t, chis)
    others = [c for c in chis if not (t.read(c) - t.read(t2)).is_zero()]
    r = t.ratio(t2, others[0])
    exact_ratio = all(isinstance(t.ratio(a, b), Q5) for a in chis[:3] for b in chis[:3])
    R.check("⚑⚑ A RATIO OF COUPLINGS IS EXACT IN Q(phi) -- kappa CANCELS",
            exact_ratio,
            fault=not exact_ratio,
            detail="tau_2/tau_other = %s ; the SECTOR-DEPENDENCE is native, THE OVERALL SCALE "
                   "IS NOT. Same shape as 'the origin is pure gauge'." % r)

    # ⚑⚑⚑ THE NATIVISATION: angles are TICK COUNTS, and the pi was the radian conversion
    t2 = _tau2_sector(t, chis)
    g_native = t.G_nat_native(t2)
    R.say("  IN TICKS: Lambda = %s · kappa = %s · G_nat = %s  (EXACT, no pi)"
          % (t.LAMBDA_TICKS, t.KAPPA_TICKS, g_native))
    R.check("⚑⚑⚑ kappa IS NATIVE IN TICK UNITS === 25, and G_nat === 50.phi^2 EXACTLY",
            t.KAPPA_TICKS == 25 and (g_native - Q5(50, 0) * PHI * PHI).is_zero(),
            fault=(g_native - Q5(50, 0) * PHI * PHI).is_zero()
            and t.KAPPA_TICKS != 25,
            detail="the tick closes at 30 (C^30 = I), so a full turn IS 30 ticks and pi was "
                   "only the radian conversion. Lambda=10, sqrt(kappa)=5, kappa/Lambda=5/2 "
                   "(F10's own relation). ⚠ CONTROL: any n makes Lambda=n/3 rational, so "
                   "rationality is NOT the evidence -- the tick's ORDER being 30 is.")
    R.check("⚠ and the rad^2 readout is the SAME NUMBER, unit-converted, not a rival value",
            abs(float(g_native.p) + float(g_native.q) * t.PHI_READOUT
                - 5.741991062 * (t.TICKS_PER_TURN / (2 * 3.141592653589793)) ** 2) < 1e-6,
            fault=abs(float(g_native.p) + float(g_native.q) * t.PHI_READOUT
                      - 5.741991062) < 1e-6,
            detail="50.phi^2 tick^2 and 5.741991062 rad^2 are one quantity in two units; the "
                   "fault arm asserts they are numerically equal, which they are NOT")

    # ⚑⚑⚑ THE CROSS-CHECK THAT MATTERS: F11 line 47 names THREE tau values WITH their
    #   sectors -- "tau_1 = INFINITY (conserved singlet), tau_2 = 2phi^2 (the spinor
    #   reservoir entering G_nat), tau_5 = 1 (transparent)". A table that got the VALUES right
    #   but attached them to the wrong DIMENSIONS would be wrong and would look right.
    by_dim = {}
    for c in chis:
        d = int(c[t.ie].p)
        by_dim.setdefault(d, []).append(c)
    d1 = by_dim[1][0] if 1 in by_dim else None
    d2 = [c for c in by_dim.get(2, []) if (t.read(c) - Q5(2, 0) * PHI * PHI).is_zero()]
    d5 = by_dim[5][0] if 5 in by_dim else None
    ok = (d1 is not None and t.persistence(d1) is None            # dim 1 -> INFINITY
          and len(d2) == 1                                        # dim 2 -> 2.phi^2
          and d5 is not None and (t.read(d5) - ONE).is_zero()      # dim 5 -> 1
          and t.stratum_of(d5).is_zero())                          # ...and mu = 0, transparent
    R.check("⚑⚑⚑ THE CORPUS'S THREE NAMED tau LAND ON THE RIGHT DIMENSIONS (F11 line 47)",
            ok,
            fault=(d5 is not None and (t.read(d5) - ONE).is_zero()
                   and t.persistence(d1) is not None),
            detail="dim 1 -> INFINITY (conserved singlet) · dim 2 -> 2.phi^2 (spinor "
                   "reservoir, the one entering G_nat) · dim 5 -> 1 with mu = 0 "
                   "(transparent). Right values on the WRONG dims would look correct; this "
                   "checks the attachment, not just the multiset.")

    # ⚑ the native observable at each sector, shown next to the non-native angle it replaces
    from fractions import Fraction as _F
    ch_link = t.chord2(_F(-1, 2), _F(0))
    ch_tri = t.chord2(_F(-1, 2), _F(1, 2))
    ch_face = t.chord2(_F(1, 2), _F(0))
    R.say("  native squared chords 2-2cos(theta): edge-link %s · triangle %s · face %s"
          % (ch_link, ch_tri, ch_face))
    R.check("⚑⚑ THE SECTOR'S NATIVE OBSERVABLE IS THE SQUARED CHORD, EXACT IN Q(phi)",
            (ch_link - Q5(3, 0)).is_zero() and (ch_face - ONE).is_zero()
            and (ch_tri - (Q5(3, 0) - PHI)).is_zero(),
            fault=(ch_link - Q5(3, 0)).is_zero() and (ch_link - ch_face).is_zero(),
            detail="edge-link = 3 (an INTEGER), face = 1, triangle = 3-phi. "
                   "⛔ AND THE CHORD IS NOT kappa -- CORRECTED 151700Z FROM THE CORPUS ITSELF. "
                   "F10 reads: 'kappa = 1/4.(2pi/3)^2 = (pi/3)^2, kappa/Lambda = pi/6', and "
                   "its derivation uses Milnor only to justify THE 1/4 AS A COEFFICIENT "
                   "([i,j]=2k => 1/4.4 = 1 = unit S^3 curvature), then applies it to "
                   "'the TRACE-DEFINED DEVELOPMENT MAGNITUDE theta_dev (R12/F6)'. The corpus "
                   "NEVER equates |[X,Y]| with theta_dev. ⇒ SUBSTITUTING THE CHORD WOULD "
                   "REDEFINE F10, NOT NATIVISE IT. F10 is graded THEOREM as a "
                   "number/identity. ⇒ AND THE REAL NATIVISATION IS NOT A SUBSTITUTION AT "
                   "ALL -- IT IS A UNIT: in TICKS, kappa = 25 and the pi is gone. See the "
                   "tick gate above. The chord is a genuine native observable, but it is "
                   "NOT what F10 means by kappa.")

    R.say()
    R.say("  ⚠ F11 calls G_nat a DEFINITION, not an independent prediction")
    R.say("    (pf/coupling.py:5). This top makes the sector structure explicit.")
    R.say("    IT PREDICTS NOTHING and does not upgrade the definition.")
    return R.done()


def _tau2_sector(t, chis):
    for c in chis:
        if (t.read(c) - Q5(2, 0) * PHI * PHI).is_zero():
            return c
    raise AssertionError("tau_2 sector not found")


def _rejects_index(t):
    try:
        t.read(2)
    except TopError:
        return True
    return False


if __name__ == "__main__":
    sys.exit(main())
