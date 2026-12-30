<a href="https://www.aetherxglobal.com/">
  <picture>
    <source media="(max-width: 640px)" srcset="./assets/foundations-mobile.webp">
    <img src="./assets/foundations.webp" width="100%" alt="AETHER X GLOBAL — Foundations for future intelligence.">
  </picture>
</a>

<p align="center">
  <a href="https://www.aetherxglobal.com/company/"><strong>Company</strong></a> &nbsp; · &nbsp;
  <a href="https://www.aetherxglobal.com/infrastructure/"><strong>Infrastructure</strong></a> &nbsp; · &nbsp;
  <a href="https://www.aetherxglobal.com/projects/"><strong>Projects</strong></a> &nbsp; · &nbsp;
  <a href="https://www.aetherxglobal.com/collaborate/"><strong>Collaborate</strong></a>
</p>

**When an AI model changes, which skills survive the upgrade?**

At **AETHER X GLOBAL**, we build infrastructure that helps AI agents carry knowledge and tested skills across generations of models. Our open-source tools let engineers compare two software runs and share the evidence behind a result.

## Developer tools

<p align="center">
  <a href="https://github.com/AETHERXGLOBAL/execsurface"><img width="49%" src="./assets/execsurface.webp" alt="ExecSurface — Compare Linux runs"></a>
  <a href="https://github.com/AETHERXGLOBAL/reprocert"><img width="49%" src="./assets/reprocert.webp" alt="ReproCert — Verify run evidence"></a>
</p>

**ExecSurface** · Did the update start a new process? Compare observed process, file and network activity on Linux x86_64 with native `ptrace`. [Quickstart](https://github.com/AETHERXGLOBAL/execsurface/blob/main/docs/QUICKSTART_5_MIN.md) · [Try your own command](https://github.com/AETHERXGLOBAL/execsurface/issues/118)

**ReproCert** · Can a colleague verify a failed test? Package the command, checks, evidence and result in a machine-readable certificate. [Quickstart](https://github.com/AETHERXGLOBAL/reprocert/blob/main/docs/QUICKSTART_5_MIN.md) · [Try it with pytest](https://github.com/AETHERXGLOBAL/reprocert/issues/7) · [Share a result](https://github.com/AETHERXGLOBAL/reprocert/issues/17)

[Replay a release check](https://github.com/AETHERXGLOBAL/execsurface/tree/9cd07979c8558292abf533df711a6f3b9bf04dac/evidence/public-1.0.1-20261230/paired) · [Releases and limitations](../PUBLIC_PORTFOLIO_STATUS.md)

<sub>Keep the first result, even if setup fails. Remove private details before sharing.</sub>

## Engineering activity

<a href="./ACTIVITY.md">
  <picture>
    <source media="(max-width: 640px)" srcset="./assets/activity-mobile.svg">
    <img src="./assets/activity.svg" width="100%" alt="Monthly merges across AETHER X GLOBAL, repository totals and public contributions to external projects. Follow the chart for accessible data tables.">
  </picture>
</a>

<sub>Daily snapshot of AETHER X GLOBAL’s GitHub repositories. Private activity appears only in aggregate. External contributions follow <a href="https://github.com/aetherxeg-source">Ahmed Younis</a>’s public GitHub record. <a href="./ACTIVITY.md">Explore the data and methodology →</a></sub>

### Three changes worth examining

**Apache DataFusion Ballista · Merged code**  
The executor could discard its temporary directory during startup. Our [patch and regression test](https://github.com/apache/datafusion-ballista/pull/2775) keep the default directory private until shutdown and check that it is then removed.

**Cloudflare Workers SDK · Reproduction**  
An ordinary redirect could trigger an unnecessary sign-in. We [reproduced the error](https://github.com/cloudflare/workers-sdk/issues/16755). Cloudflare [changed the SDK](https://github.com/cloudflare/workers-sdk/pull/17527) to check the destination host.

**Redis · Independent testing**  
A stream consumer could disappear after replaying the append-only log. We [tested the case](https://github.com/redis/redis/pull/15930#issuecomment-6605978538) where the consumer claimed no entries. The [patch author credited two contributors](https://github.com/redis/redis/pull/15930#issuecomment-6663086469) for raising it.

[OpenAI Codex](https://github.com/openai/codex/issues/50299#issuecomment-5953229001) · [Microsoft TypeScript](https://github.com/microsoft/TypeScript/issues/65051#issuecomment-6518847399) · [OpenShell](https://github.com/ai-openshell/openshell/issues/4009#issuecomment-6015380839) · [in-toto](https://github.com/in-toto/attestation/issues/604#issuecomment-5949924701) · [More technical discussions](../EXTERNAL_TECHNICAL_ENGAGEMENT.md)

## Technology map

<a href="https://www.aetherxglobal.com/infrastructure/">
  <picture>
    <source media="(max-width: 640px)" srcset="./assets/map-mobile.webp">
    <img width="100%" src="./assets/map.webp" alt="Research in AX-ARC, AETHER Verify and Governed Intelligence. Proposed Agent Factory and AX-LIG. QUANTUM is in development.">
  </picture>
</a>

Our [research center](https://www.aetherxglobal.com/projects/arc/) investigates scientific questions. [AETHER Verify](https://www.aetherxglobal.com/projects/verify/) studies whether a change to an AI workflow preserves a requirement such as approval before release. [Agent Factory](https://www.aetherxglobal.com/projects/agent-factory/) is our proposal for qualifying specialist skills.

We are developing [QUANTUM](https://www.aetherxglobal.com/projects/quantum/) for financial analysis, market intelligence and strategy testing. [AX-LIG](https://www.aetherxglobal.com/projects/lig/) is a proposed global AI legal advisory center for individuals and institutions.

<p align="center">
  <a href="https://github.com/AETHERXGLOBAL/aether-x-governed-intelligence"><img width="49%" src="./assets/governed-intelligence.webp" alt="Research — Governed Intelligence"></a>
  <a href="https://github.com/AETHERXGLOBAL/aether-x-open-contributions"><img width="49%" src="./assets/open-contributions.webp" alt="Field notes — Open Contributions"></a>
</p>

## Scientific research

<a href="./RESEARCH_PUBLICATIONS.md"><img width="100%" src="./assets/quantum-physics.webp" alt="Quantum physics — Two preprints by Ahmed Younis"></a>

- [What can two laboratories measure without exchanging messages?](https://arxiv.org/abs/2609.22181) · arXiv
- [When do two qubits behave almost independently?](https://doi.org/10.5281/zenodo.22722830) · Zenodo

[Publication records and original affiliations](./RESEARCH_PUBLICATIONS.md) · [Research collaboration](https://www.aetherxglobal.com/collaborate/)

## How we work

<a href="https://www.aetherxglobal.com/model/"><img width="100%" src="./assets/operating-model.webp" alt="Our launch model — One founder. A company run by AI."></a>

In our [launch model](https://www.aetherxglobal.com/model/), **[Ahmed Younis](https://www.aetherxglobal.com/founder/), Founder and Chairman**, is the company’s only human. He sets strategy and has final authority. Specialist AI agents run daily operations within their mandates. A separate reviewer checks the evidence and brings unresolved questions back to the founder.

---

<p align="center">
  <a href="https://www.aetherxglobal.com/">Website</a> &nbsp; · &nbsp;
  <a href="https://www.aetherxglobal.com/ar/">Arabic edition</a> &nbsp; · &nbsp;
  <a href="https://www.aetherxglobal.com/fields/">Our fields</a> &nbsp; · &nbsp;
  <a href="https://www.aetherxglobal.com/contact/">Contact</a>
</p>
