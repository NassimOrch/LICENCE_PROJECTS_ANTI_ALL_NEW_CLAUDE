# Verified research notes (cut-off: 2026-12-24)

## Core findings
1. The Open Source Definition (OSD) requires that a license not discriminate against persons/groups and not restrict fields of endeavor (including commercial use). A revenue- or scale-triggered permission requirement is therefore not OSI-compliant for the affected work. Sources: OSI OSD annotated and FAQ.
2. AGPLv3 is OSI-approved and expressly addresses modified software accessed remotely over a network: users of the modified version must be offered corresponding source. It does not compel publication of an unmodified program's deployment stack, unrelated service code, hardware, customer data, or independent programs.
3. SSPL adds a much broader service-stack source requirement but is not OSI approved. MongoDB acknowledges this and describes its effect on software used to provide MongoDB as a service.
4. BUSL and FSL are source-available / delayed-open strategies. BUSL expressly says it is not an Open Source license and converts a version to a specified OSI license after its change date (default maximum commonly four years per MariaDB terms). FSL is described by Fair.io as a non-compete model with conversion after two years. Neither provides immediate OSI freedom during the restricted period.
5. Redis says its move to SSPL in March 2024 achieved the goal of inducing AWS and Google to maintain forks, but harmed community relations; Redis announced AGPLv3 as an option for Redis 8 on 1 May 2025. This is a first-party account, not an independent causal evaluation.
6. The Linux Foundation announced Valkey on 28 March 2024 as a BSD-3-clause continuation/fork after Redis' license change. It reports support from AWS, Google Cloud, Oracle, Ericsson and Snap. The Terraform-to-OpenTofu response similarly shows community forks can be mobilized, but requires maintainers, funding, governance and compatibility work.
7. A revenue threshold is not an objective proxy for ability to pay, value extracted, market power, project benefit, or anticompetitive conduct. Revenue definitions create boundary and audit problems; it may exempt powerful but low-revenue entities or catch a small project owned by a conglomerate.
8. AI market power sits across multiple layers. OECD's 2026 AI Markets report identifies concentrated cloud and GPU markets, high fixed costs, economies of scale/scope, data/network effects, vertical integration and access to power/data-centre capacity. Synergy reported Q3 2026 worldwide cloud infrastructure shares: Amazon 26%, Microsoft 19%, Google 16% (61% combined); cloud spend $168bn and AI-specific services about one-third of total.
9. OpenAI's own 2015 launch announcement described it as a non-profit research company, not an open-source software company. Meta's Llama 2 and Llama 4 Community Licenses require firms whose products/services exceed 700m monthly active users to request a separate license at Meta's discretion. These are distinct facts; no blanket statement that all major AI firms began as open source is supportable.
10. OSI's Open Source AI Definition 1.0 expects the preferred form for modifying ML systems to include data information, full relevant training/running code and model parameters. The EU Commission's AI Act FAQ says certain GPAI obligations can be exempted for genuinely open-source GPAI models under stated conditions, but systemic-risk models are not exempt and copyright policy/training-data summary duties remain.
11. The EU Data Act requires measures to enable switching between data-processing services. It says switching charges are prohibited from 12 January 2027; until then reduced charges may apply within limits. The DMA includes gatekeeper interoperability and data portability/access duties. These rules address some lock-in external to copyright licensing.
12. Project resilience also depends on ownership and governance. LF materials explain the value of foundations and neutral trademark stewardship; LF DCO guidance describes an inbound-equals-outbound attestation and notes it can limit future relicensing ability. Apache's CLA policy is an example of a different rights-management model; it allows the Foundation to distribute and build on contributions while contributors retain rights.

## Evidence caveats
- Market share values depend on the definition of the market, geography and quarter. The Q3 2026 Synergy measure is enterprise spending on cloud infrastructure services, not the entire AI market.
- OECD concentration estimates for GPUs/cloud summarize industry data and are not a legal finding of monopoly or abuse. Concentration alone is not proof of anticompetitive conduct.
- Redis and Meta statements are first-party licence/product descriptions. Their assertions are attributed, not treated as independent findings.
- OSI approval is a standard for the use of the Open Source label, not a guarantee that a market is competitive, workers are compensated, or maintainers are safe from capture.
- No identified licensing design has been proven to prevent monopoly formation in AI markets. The recommended framework is a layered risk-reduction architecture, not a single causal cure.

## Primary and institutional sources
- OSI Open Source Definition (annotated): https://opensource.org/definition-annotated
- OSI Open Source Definition: https://opensource.org/osd
- OSI FAQ: https://opensource.org/faq
- OSI AGPL-3.0 license: https://opensource.org/license/AGPL-3.0
- GNU GPLv3: https://www.gnu.org/licenses/gpl-3.0.html
- Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0.html
- OSI license review: https://opensource.org/licenses/review-process
- OSI common reasons for rejection: https://opensource.org/licenses/common-reasons-for-rejection-of-licenses
- MongoDB SSPL FAQ: https://www.mongodb.com/legal/licensing/server-side-public-license/faq
- MariaDB BUSL-1.1: https://mariadb.com/bsl11
- Fair Source definition: https://fair.io/about/
- Fair Source licenses: https://fair.io/licenses/
- Mistral licensing FAQ (12 Aug 2026): https://help.mistral.ai/en/articles/347393-under-which-license-are-mistral-s-open-models-available
- Meta Llama 4 Community License: https://dev.meta.ai/llama/llama4/license
- OpenAI introducing OpenAI (11 Dec 2015): https://openai.com/index/introducing-openai/
- Open Source AI Definition 1.0: https://opensource.org/ai/open-source-ai-definition
- European Commission AI Act FAQ: https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/how-does-ai-act-apply-general-purpose-ai-models-released-open-source
- OECD, Artificial Intelligence Markets (2026): https://www.oecd.org/en/publications/artificial-intelligence-markets_d531d73f-en/full-report.html
- OECD, Competition in AI infrastructure: https://www.oecd.org/en/publications/competition-in-artificial-intelligence-infrastructure_623d1874-en/full-report/component-5.html
- Synergy Research Group cloud market Q3 2026 (29 Oct 2026): https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion
- EU Data Act, Regulation (EU) 2023/2854: https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng
- European Commission DMA interoperability: https://digital-markets-act.ec.europa.eu/businesses-portal/interoperability_en
- European Commission DMA data portability: https://digital-markets-act.ec.europa.eu/businesses-portal/end-user-data-portability_en
- Redis AGPLv3 announcement (1 May 2025): https://redis.io/blog/agplv3/
- Linux Foundation Valkey launch (28 Mar 2024): https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community
- Linux Foundation OpenTofu launch (20 Sep 2023): https://www.linuxfoundation.org/press/announcing-opentofu
- Linux Foundation foundations & licence integrity: https://www.linuxfoundation.org/blog/how-open-source-foundations-protect-the-licensing-integrity-of-open-source-projects
- Linux Foundation DCO guidance: https://bestpractices.linuxfoundation.org/ip/contribution-mechanisms-dco.html
- Apache contributor agreements: https://www.apache.org/licenses/contributor-agreements.html
- Sovereign Tech Fund: https://www.sovereign.tech/programs/fund
- Open Source Collective: https://oscollective.org/projects/
- GitHub Sponsors: https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors
- OpenSSF Best Practices Badge: https://openssf.org/projects/best-practices-badge/
- Software Freedom Conservancy copyleft compliance: https://sfconservancy.org/copyleft-compliance/
