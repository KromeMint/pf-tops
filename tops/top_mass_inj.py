#!/usr/bin/env python3
"""top_mass_inj.py -- THE INJECTABLE HALF OF top_mass.

  drop_galois     m = |lambda| instead of sqrt|lambda.lambda^gal|  -> the spectrum stops
                  being integral, which is the WHOLE content of F15
  norm_no_cross   N = p^2 - q^2, dropping the pq term              -> wrong norms, wrong masses
  sym_tower       do not restrict to the matter lattice            -> {12,6,4,3,0}, R26's
                  own negative

⛔ drop_galois is the one to watch. Without the Galois partner the "mass" of the 3-plet is
  |4phi| = 6.47..., NOT 4 -- irrational. F15's spectrum is phi-free integers ONLY because the
  mass channel is a NORM, and this plant is what proves that is load-bearing rather than
  decorative.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report                                        # noqa: E402
from tops.top_mass import TopMass, MATTER, lam, gal, norm, chi      # noqa: E402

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
from pf.exact import Q5                                             # noqa: E402


def planted(site):
    t = TopMass()
    t.plant(site)
    return t


def main():
    R = Report("top_mass_inj -- EVERY PLANT MUST BREAK THE TOP")
    clean = TopMass()
    lat = clean.lattice()
    base = [clean.read(L) for L in lat]

    R.check("the CLEAN top gives {12, 4, 4, 0}",
            base == [12, 4, 4, 0],
            fault=base != [12, 4, 4, 0],
            detail="baseline, so 'a plant broke it' means something")

    # drop_galois -> the spectrum stops being integral
    t = planted("drop_galois")
    got = [t.read(L) for L in lat]
    R.check("⛔ PLANT drop_galois DESTROYS THE INTEGER SPECTRUM",
            got != base,
            fault=got == base,
            detail="without the Galois partner the mass channel is not a NORM, and "
                   "|lambda_3| = |4phi| is irrational. got %s vs %s. THIS IS WHY F15's "
                   "spectrum is phi-free: the norm, not luck." % (got, base))

    # norm_no_cross -> wrong norms
    t = planted("norm_no_cross")
    got = [t.read(L) for L in lat]
    R.check("PLANT norm_no_cross       gives different masses",
            got != base, fault=got == base,
            detail="N(p+q.phi) = p^2 + pq - q^2; dropping the cross term still returns "
                   "integers and is silently wrong. got %s" % got)

    # sym_tower -> R26's own negative
    t = planted("sym_tower")
    got = [t.read(L) for L in t.lattice()]
    R.check("PLANT sym_tower           gives {12,6,4,3,0}, R26's own NEGATIVE",
            got == [12, 6, 4, 3, 0],
            fault=got == base,
            detail="'The Sym tower is NOT the matter lattice (R26)' -- so the restriction to "
                   "{1,3,3',5} is doing real work")

    # the value_of contract: a non-square norm must return None, never a rounded integer
    R.check("⛔ a NON-SQUARE norm returns None, never a rounded integer",
            clean.value_of(5) is None and clean.value_of(16) == 4,
            fault=clean.value_of(5) is not None,
            detail="sqrt|N| is reported only when it IS an integer. Rounding here would "
                   "manufacture a mass that the algebra does not give.")

    R.say()
    R.say("  ⛔ AND THE TRAP FROM MY OWN R32 COLD AUDIT, which this top gates: sigma does")
    R.say("    NOT permute 2I. It fixes the 24 Hurwitz units and EJECTS the other 96.")
    R.say("    sigma on Q(phi) VALUES is legitimate and is all this top uses; sigma on")
    R.say("    carrier ELEMENTS is the false assumption the audit caught me making.")
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
