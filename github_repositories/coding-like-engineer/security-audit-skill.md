# cloudflare/security-audit-skill

[https://github.com/cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) · list: [Coding like an engineer](README.md) · captured 2026-12-03

## What it is for

Cloudflare's security-audit skill, the seed of its vulnerability-discovery harness. It runs a six-phase audit in which isolated agents do recon, coverage-led hunting, disprove-first validation, structured output, independent verification and a final report.

**Use it when:** You need a real security review of a repo, API or service, not just a quick scan.

## How it works

```mermaid
flowchart LR
  R["1 Recon<br/>architecture.md, coverage ledger"] --> H["2 Hunters<br/>isolated agents per unit"]
  H --> V["3 Verifier tries to disprove"]
  V --> O["4 Structured findings"]
  O --> I["5 Independent record check"]
  I --> REP["6 Report"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`security-audit`](https://github.com/cloudflare/security-audit-skill/blob/HEAD/skills/security-audit/SKILL.md) | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, focused reviews, vulnerability research, security audits, or pen tests. Run the com… |

## Agents (0)

_No agents found._
