# Know Your Rights (UAE)

**Plain-language legal literacy for UAE residents: contracts, Dubai and Abu Dhabi tenancy, employment, consumer rights, privacy and complaint letters.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Legal literacy). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

General information, not legal advice. Rules are dated inside the files (checked December 2026).

## What's inside

```
know-your-rights-uae/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/consumer.md` | Consumer rights (UAE) |
| `references/dubai-tenancy-volatile.md` | Tenancy — VOLATILE (checked December 2026; verify with DLD/RERA, RDC or ADREC) |
| `references/employment-volatile.md` | Employment rights — VOLATILE (checked December 2026; verify on mohre.gov.ae) |
| `references/letters.md` | Letters and escalation |
| `references/privacy-pdpl-volatile.md` | Data privacy — VOLATILE (checked December 2026) |
| `references/reading-a-contract.md` | Reading a contract before signing |
| `references/sources.md` | Sources |
| `references/where-to-go.md` | Where to go (check current channels) |

| Script | What it does |
|---|---|
| `scripts/rent_cap.py` | Dubai rent-increase cap under Decree 43/2013: maximum increase from current rent vs the index average. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/know-your-rights-uae ~/.claude/skills/know-your-rights-uae
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/know-your-rights-uae .claude/skills/know-your-rights-uae
```

**Claude.ai / Claude desktop app**: download [`dist/know-your-rights-uae.skill`](dist/know-your-rights-uae.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> My landlord wants a 15% increase — is that allowed?

> Explain this termination clause before I sign.

> My employer hasn't paid me for two months. What can I do?

> The shop refuses to refund a faulty phone.

> Write a polite letter asking for my deposit back.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
