# Stage 01 — Research and evidence map

## Confirmed constraints
1. OSD 1, 5 and 6 make royalty-bearing redistribution and discrimination by person/field incompatible with the OSI definition. This is a definitional choice, not proof that the definition is complete for economic justice.
2. GPLv3 section 8 already contains a dynamic recipient-specific mechanism: rights can automatically terminate after unauthorized propagation/modification, then be reinstated on cure under stated conditions. It explicitly does not terminate licenses of parties who already received copies or rights from the violator.
3. AGPLv3 section 13 addresses modified versions used for remote network interaction; it does not compel publication of all unrelated server infrastructure.
4. BSL and Fair Source delayed-release models can protect a commercial window but are not OSI Open Source while material use restrictions apply.
5. An algorithm cannot robustly determine monopoly or abusive conduct merely from revenue, size, commits, or market share. External facts require evidence, context, and often legal judgment.
6. Project resilience requires governance, neutral control of community assets/trademarks, forkability, portability, security and sustainable maintainer funding in addition to license text.
7. AI openness requires separate analysis of code, model parameters, training-data information, labour and compute; open weights alone do not neutralize concentration.

## Design hypothesis to test
Create the Open Commons Resilience Function (OCRF): three separate engines (license compliance, commons resilience, market-conduct referral). It is deterministic and public, but its risk triggers do not revoke copyright permissions. Only confirmed license non-compliance can affect that recipient's license rights through the governing license and applicable law. A commercial exception may be offered through dual licensing; no revenue threshold is assumed.

## Open uncertainties
- How to quantify ecosystem benefit without rewarding superficial contributions or penalizing small maintainers.
- Whether a given project's architecture is sufficiently covered by AGPL copyleft.
- Which governance and asset-control safeguards are legally effective in the chosen jurisdiction.
- How to calibrate pilot risk triggers with real historical project data.
