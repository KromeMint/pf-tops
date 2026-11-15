#!/usr/bin/env python3
"""top_coupling_inj.py -- THE INJECTABLE HALF OF top_coupling.

  mu_from_wrong_class   read the character at e instead of at S   -> every tau collapses
  drop_trivial_rule     forget Pi restores tau=1 on the trivial    -> a sector answers None
  tau_plus_one          corrupt the retention value                -> tau_2 != 2.phi^2, G_nat moves

⛔ Each plant must break a DIFFERENT gate. A plant that only trips the gate it was designed for
  says nothing about the others.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tops.base import Report                                     # noqa: E402
from tops.top_coupling import TopCoupling, ONE, PHI              # noqa: E402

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

TAU2 = Q5(2, 0) * PHI * PHI


def planted(site):
    t = TopCoupling()
    t.plant(site)
    return t


def main():
    R = Report("top_coupling_inj -- EVERY PLANT MUST BREAK THE TOP")
    clean = TopCoupling()
    chis = clean.sectors()
    taus = [clean.read(c) for c in chis]

    R.check("the CLEAN top gives NINE distinct-valued retentions including tau_2 = 2.phi^2",
            any((x - TAU2).is_zero() for x in taus) and len(set("%s" % x for x in taus)) > 1,
            fault=len(set("%s" % x for x in taus)) == 1,
            detail="baseline, so 'a plant broke it' means something")

    # mu_from_wrong_class -> every mu becomes 1, so every tau collapses to the trivial rule
    t = planted("mu_from_wrong_class")
    vals = [t.read(c) for c in chis]
    R.check("PLANT mu_from_wrong_class  COLLAPSES every sector to one value",
            len(set("%s" % v for v in vals)) == 1,
            fault=len(set("%s" % v for v in vals)) > 1,
            detail="chi(e)/chi(e) = 1 for every sector, so the sector stops carrying anything: "
                   "%s" % sorted({"%s" % v for v in vals}))

    # drop_trivial_rule -> the trivial sector answers None
    t = planted("drop_trivial_rule")
    vals = [t.read(c) for c in chis]
    R.check("PLANT drop_trivial_rule    makes a sector answer NOTHING",
            any(v is None for v in vals),
            fault=not any(v is None for v in vals),
            detail="%d of 9 sectors return None once Pi no longer restores mu=1"
                   % sum(1 for v in vals if v is None))

    # tau_plus_one -> tau_2 is no longer 2phi^2 AND G_nat moves off R40 C2
    t = planted("tau_plus_one")
    vals = [t.read(c) for c in chis]
    moved = [t.coupling_readout(c) for c in chis]
    R.check("PLANT tau_plus_one         breaks tau_2 === 2.phi^2",
            not any((v - TAU2).is_zero() for v in vals),
            fault=any((v - TAU2).is_zero() for v in vals),
            detail="no sector carries 2.phi^2 any more")
    R.check("PLANT tau_plus_one         ALSO moves the G_nat readout off R40 C2",
            not any(abs(g - 5.741991062) < 1e-8 for g in moved),
            fault=any(abs(g - 5.741991062) < 1e-8 for g in moved),
            detail="a second, independent gate catches the same plant")

    R.say()
    R.say("  ⚠ NOTE ON LEVELS, 151530Z: base.read() originally hardcoded isinstance(q, Icosian),")
    R.say("    which conflated 'is a datum' with 'is a NODE' -- so this SECTOR-level top was")
    R.say("    refused by its own framework. pf/levels.py already owned NODE/EDGE/CLASS; the")
    R.say("    base class did not carry it. The REFUSAL RULE did not change: an index is still")
    R.say("    rejected at every level. Only the admissible TYPE moved.")
    return R.done()


if __name__ == "__main__":
    sys.exit(main())
