# AETHER X GLOBAL · Public engineering portfolio

**30 December 2026** · [ExecSurface](#execsurface) · [ReproCert](#reprocert) · [Governed Intelligence](#enterprise-rd) · [Research](#research) · [Engineering activity](profile/ACTIVITY.md)

ExecSurface and ReproCert are available for engineers to run today. Governed Intelligence is a research and development effort. The links below identify what each project supports, how we tested it and where its evidence stops.

The repository list and release entries reflect 30 December 2026. The governance audit below records the controls observed on 9 October 2026.

## Verified public repository set

Five original public repositories cover two developer tools, a research reference, a record of external contributions and the organization profile. The [daily dashboard](profile/ACTIVITY.md) also counts public forks, including [DataFusion Ballista](https://github.com/AETHERXGLOBAL/datafusion-ballista). The [upstream project](https://github.com/apache/datafusion-ballista) maintains the original software.

| Repository | Classification | Current public state | Canonical boundary |
|---|---|---|---|
| [`execsurface`](https://github.com/AETHERXGLOBAL/execsurface) | **SUPPORTED PRODUCT** | **Stable v1.0.1 — internally qualified, bounded support** | Linux x86_64; native ptrace reference observer; bounded execution-surface drift semantics |
| [`reprocert`](https://github.com/AETHERXGLOBAL/reprocert) | **SUPPORTED PRODUCT** | **Stable v1.1.0 — published and public-consumer qualified** | Exact PyPI 1.1.0, protected `@v1` Action, tested Python 3.11–3.14 on GitHub-hosted Ubuntu, Windows and macOS; bounded integrity semantics |
| [`aether-x-governed-intelligence`](https://github.com/AETHERXGLOBAL/aether-x-governed-intelligence) | **ENTERPRISE R&D / CONTROLLED TECHNOLOGY SHOWCASE** | **R&D · pre-production evaluation** | Non-confidential public technology surface; not a public production runtime or supported SDK |
| [`aether-x-open-contributions`](https://github.com/AETHERXGLOBAL/aether-x-open-contributions) | **ENGINEERING RECORDS** | Public contributions, reproductions and upstream outcomes | Credit follows the linked project records. Participation alone does not establish endorsement or product adoption. |
| [`.github`](https://github.com/AETHERXGLOBAL/.github) | **ORGANIZATION SURFACE** | Company profile and [engineering activity](profile/ACTIVITY.md) | The dashboard reports organization totals and external participation separately. Private activity appears only in aggregate. |

Private repositories, unpublished research, internal product architecture and controlled engineering evidence are intentionally outside this public-repository table.

## Supported products

### ExecSurface

ExecSurface is a runtime behavioral-integrity and verification layer for execution-surface drift.

[Stable release 1.0.1](https://github.com/AETHERXGLOBAL/execsurface/releases/tag/v1.0.1) · [crates.io](https://crates.io/crates/execsurface/1.0.1) · [Release evidence](https://github.com/AETHERXGLOBAL/execsurface/tree/9cd07979c8558292abf533df711a6f3b9bf04dac/evidence/public-1.0.1-20261230) · [Independent evaluation](https://github.com/AETHERXGLOBAL/execsurface/issues/118)

Support covers Linux x86_64 with native `ptrace`. The exact Action pin is `AETHERXGLOBAL/execsurface@v1.0.1`. The moving `@v1` tag pointed to the same source at closeout. An anonymous temporary file can still leave the observer unable to establish a usable baseline. The CLI now explains that error.

Important boundary: `ExecSurface: PASS` means no policy-relevant observed execution-surface drift under the selected baseline/policy. It does not prove that the wrapped target command succeeded or that software is safe.

Current authority: [`execsurface/docs/STATUS.md`](https://github.com/AETHERXGLOBAL/execsurface/blob/main/docs/STATUS.md)

### ReproCert

ReproCert turns an explicit technical claim, exact command, evidence and checks into a machine-readable certificate with an explicit verdict.

[Stable release 1.1.0](https://github.com/AETHERXGLOBAL/reprocert/releases/tag/v1.1.0) · [PyPI package](https://pypi.org/project/aetherx-reprocert/1.1.0/) · [Release evidence](https://github.com/AETHERXGLOBAL/reprocert/tree/3a7fb40c63546dfe55c4ec0a5f98f4e7671c7331/evidence/public-1.1.0-20261230) · [Independent evaluation](https://github.com/AETHERXGLOBAL/reprocert/issues/7)

Declared run outputs use a fresh directory. Existing static inputs retain their previous meaning. The [consumer checks](https://github.com/AETHERXGLOBAL/reprocert/actions/runs/52706775038) covered the public wheel on Ubuntu, Windows and macOS with Python 3.11 through 3.14. The stable Action branch `AETHERXGLOBAL/reprocert@v1` pointed to the 1.1.0 release at closeout.

Important boundary: certificate integrity does not by itself authenticate the producer, prove evidence-source truth, establish scientific validity or constitute security certification.

Current authority: [`reprocert/docs/STATUS.md`](https://github.com/AETHERXGLOBAL/reprocert/blob/main/docs/STATUS.md)

## Enterprise R&D

### AETHER X Governed Intelligence

Governed Intelligence is the current public enterprise-technology direction for governed AI execution where evidence, authority, controlled action, state and verification must remain explicit.

Its public repository is intentionally a controlled, non-confidential technology surface.

Current state:

`R&D · PRE-PRODUCTION EVALUATION`

It must not be represented as a publicly supported production runtime, open-source SDK, deployed customer system or independently validated commercial platform without separate evidence.

## Research

The [research index](./profile/RESEARCH_PUBLICATIONS.md) lists two quantum physics preprints by Ahmed Younis with their original affiliations. Unpublished work remains private.

A public preprint or DOI is a public research artifact; it is not equivalent to peer review, independent verification, product readiness or customer adoption.

## Repository-governance audit · 9 October 2026 snapshot

Repository-level change control is active on both supported public products, including immutable releases and ReproCert's protected movable stable channel. Public portfolio metadata is separately maintained through protected change review.

Verified at this audit point:

| Repository / ref | Protection state | Tracking |
|---|---|---|
| `execsurface/main` | **PROTECTED** | Active ruleset `Protect main`; `execsurface#133` closed completed |
| `execsurface/v1.*` exact release tags | **PROTECTED IMMUTABLE RELEASE TAGS** | Active no-bypass tag ruleset blocks update and deletion; `v1.0.0` was the stable immutable release at that audit |
| `reprocert/main` | **PROTECTED** | Active ruleset `Protect main` |
| `reprocert/v0.2.2a1` | **PROTECTED RELEASE TAG** | Update and deletion blocked |
| `reprocert/v1.0.0` exact stable tag | **PROTECTED IMMUTABLE RELEASE TAG** | Active no-bypass ruleset #24747076 covering `refs/tags/v1.*` |
| `reprocert/v1` stable Action branch | **PROTECTED MOVABLE MAJOR CHANNEL** | Active no-bypass ruleset #24751782 blocking deletion/force pushes while allowing normal forward movement |
| `reprocert/v0.2` | **PROTECTED MOVABLE ALPHA ROLLBACK CHANNEL** | [`reprocert#25`](https://github.com/AETHERXGLOBAL/reprocert/issues/25) closed, governance PASS |
| `aether-x-governed-intelligence/main` | **PROTECTED** | Public controlled-disclosure/showcase surface; [`aether-x-governed-intelligence#13`](https://github.com/AETHERXGLOBAL/aether-x-governed-intelligence/issues/13) closed |
| `.github/main` | **PROTECTED** | Organization presentation/governance surface; Classic Branch Protection |

For supported product `main` branches, the active controls include pull-request gating, selected required status checks, branch-current enforcement, deletion protection, non-fast-forward/force-push protection, and no configured bypass actors.

Immutable release identities are separately protected by tag rulesets that block update and deletion. Movable major-channel refs such as ExecSurface `v1` and ReproCert `v1` / `v0.2` are separate from immutable exact release identities; movement must remain deliberate, reviewable and auditable.

The public Governed Intelligence repository is not the proprietary core implementation repository. Its role is controlled public technology disclosure and evaluation positioning; protection of that presentation surface is separate from governance of the private core.

Repository protection is a governance control. It does not retroactively change the technical qualification evidence for already-published release artifacts.

## External-adoption boundary

In an [internal replay](https://github.com/AETHERXGLOBAL/execsurface/tree/9cd07979c8558292abf533df711a6f3b9bf04dac/evidence/public-1.0.1-20261230/paired), ReproCert checked an extract of the ExecSurface registry job. The complete eight-package record passed. Removing one row produced FAIL. Keeping only a prior positive report without a fresh output produced INCONCLUSIVE. All three certificates verified against their own evidence. The hosted registry job downloaded the archives. The replay used its recorded results.

AETHER X does not count its own tests, synthetic fixtures, package publication, downloads, stars, outreach or internally controlled integrations as independent adoption.

Independent adoption requires attributable third-party use or integration evidence that satisfies the relevant product's evidence rules.

External criticism, failed reproductions, portability defects and negative integration results remain valid evidence and must not be filtered out merely because they are unfavorable.

## Portfolio operating rule

Public repositories should use one of these maturity labels unless a more specific product-defined status is required:

- **SUPPORTED PRODUCT** — a bounded product state with an explicit support/qualification contract;
- **R&D / PRE-PRODUCTION** — implemented or evaluated technology not yet represented as a supported production product;
- **RESEARCH** — scientific or technical investigation with explicit evidence and publication boundaries;
- **ARCHIVE / HISTORICAL** — retained provenance or superseded material not presented as current operating state;
- **ENGINEERING RECORDS** — public contributions and their documented outcomes.
- **ORGANIZATION SURFACE** — company/profile/navigation material, not a product.

When two documents disagree, the current repository-specific status authority and immutable release evidence take precedence over older milestone, roadmap or marketing text.
