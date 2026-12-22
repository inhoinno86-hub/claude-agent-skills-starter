# claude-agent-skills-starter — 2 free Claude Code skills

Two small, everyday skills for Claude Code (and other agents that read `SKILL.md` files): **`commit-message`** turns a diff into a conventional-commit message with the reasoning in the body, and **`bug-report`** turns a vague symptom ("it crashes sometimes") into a reproducible report with environment, steps, expected vs. actual, and a place for logs. They solve the two pieces of writing developers most often rush — and most often regret rushing.

<details>
<summary>한국어 설명</summary>

Claude Code(그리고 `SKILL.md`를 읽는 다른 에이전트)용 무료 스킬 2종입니다. **`commit-message`**는 diff를 컨벤셔널 커밋 메시지 + 본문 근거로 바꾸고, **`bug-report`**는 막연한 증상("가끔 죽어요")을 환경·재현 단계·기대/실제·로그 자리를 갖춘 재현 가능한 리포트로 바꿉니다. 개발자가 가장 자주 서두르고, 가장 자주 후회하는 두 가지 글쓰기를 해결합니다.

설치는 아래 `## Install` 3단계 그대로입니다. 무료 스킬 2종은 MIT 라이선스이고, 유료 6종 팩은 별도 상품 라이선스입니다.

</details>

## Install

With Node.js 22.20 or later:

```
npx skills add inhoinno86-hub/claude-agent-skills-starter
```

Or install manually:

1. Download and unzip this repository (or clone it).
2. Preview what will be copied: `./install.sh --dry-run`
3. Install: `./install.sh` — copies `SKILLS/*` into `~/.claude/skills`. Existing differing files are backed up as `<file>.bak`; re-running is safe (identical files are skipped).

Custom location: `./install.sh --target /path/to/skills`

## What it produces

`commit-message` output:

```
<type>(<scope>): <imperative summary, ≤72 chars>

- why this change, not just what
- behavior change / migration note if any
- test evidence (command + result), or "not run" stated plainly
```

`bug-report` output:

```
Title: [area] symptom in one line
Environment: OS / runtime / version (unknowns marked "unknown")
Steps to reproduce: numbered, minimal
Expected / Actual
Logs: (paste here — secrets removed)
```

See `examples/` for a real input and output for each skill.

## Try it

- `Use the commit-message skill on my staged diff.`
- `Use the bug-report skill: the app crashes when I reopen it right after closing my account.`

## The rest of the kit

These two skills are free. The full **AI Agent Ops Kit** adds the six skills for the work after the code exists — review, triage, release notes, test gaps, repo audit, and agent handoff:

| Skill | What it does |
|---|---|
| `pr-review` | PR diff summary, risk callouts, review checklist |
| `issue-triage` | Classify, prioritize, and suggest labels for issues |
| `release-notes` | Commits → user-facing release notes |
| `test-gap` | Find tests missing for changed code |
| `repo-audit` | Dependencies, secret patterns, dead code check |
| `handoff` | Brief for handing a task to another agent |

[![AI Agent Ops Kit](https://img.shields.io/badge/Gumroad-AI%20Agent%20Ops%20Kit%20%2419-ff90e8)](https://inhovation.gumroad.com/l/ai-agent-ops-kit?utm_source=github&utm_medium=readme&utm_campaign=starter-to-ops-kit)

- AI Agent Ops Kit (6 skills) — **$19**: https://inhovation.gumroad.com/l/ai-agent-ops-kit?utm_source=github&utm_medium=readme&utm_campaign=starter-to-ops-kit
- Free sample — the full `handoff` skill, no feature limits: https://inhovation.gumroad.com/l/handoff-skill-free

By Inho Kim.

## License

The two free skills in this repository (`commit-message`, `bug-report`) are MIT — see `LICENSE`. The paid 6-skill AI Agent Ops Kit is under its own product license (no resale); it is not covered by this repository's MIT license.

## Contributing

Skill requests are welcome as issues — describe the recurring writing task and an example input/output. Pull requests should change one skill at a time. Never include secrets, tokens, or personal data in issues, examples, or PRs.
