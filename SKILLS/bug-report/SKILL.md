---
name: bug-report
description: Turn a vague symptom into a reproducible bug report with environment, minimal steps, expected vs. actual, and a log section. Use when filing an issue, or when a report says "it crashes sometimes" and nobody can act on it.
---

# bug-report

## When to use

- Filing a bug in your own project or an upstream one.
- Rewriting a vague report ("login is broken") into something a maintainer can reproduce.
- Not for feature requests or questions — say so and suggest the right template instead.

## Procedure

1. Start from the symptom as given. Separate what was **observed** from what was **guessed** about the cause; keep guesses in a clearly labeled section at the end, or drop them.
2. Collect the environment: OS, app/runtime version, relevant config, account state (e.g. "just closed and reopened"). Mark anything unknown as `unknown` — never fill in plausible values.
3. Reduce the steps: the shortest numbered sequence from a known starting state to the failure. Remove steps that don't change the outcome. If you cannot reproduce it, say "not reproduced yet" and list what was tried.
4. State expected vs. actual in one line each. "It should work" is not an expected behavior; name the specific outcome.
5. Note frequency and scope: always / sometimes (how often, if known), who is affected, since when (version or date, if known).
6. Logs: include the smallest relevant excerpt, with secrets, tokens, emails, and personal data removed. If no log exists, leave the section with a placeholder saying what to capture next time.
7. Title: `[area] symptom in one line` — searchable words first, no "bug:" prefix, no ALL CAPS.

## Output format

```
Title: [area] symptom in one line

## Environment
- OS: <value or unknown>
- App / runtime version: <value or unknown>
- Account / data state: <relevant state, or n/a>

## Steps to reproduce
1. <from a known starting state>
2. <...>
3. <observe failure>

## Expected
<one specific outcome>

## Actual
<one specific outcome, including any error text verbatim>

## Frequency / scope
<always | sometimes (n/m if known)> · <who is affected> · <since when, if known>

## Logs
<paste minimal excerpt, secrets removed — or what to capture next time>

## Notes / guesses (unverified)
<only if there is a hypothesis, labeled as unverified>
```

## Rules

- Unknown stays `unknown`. A report with honest gaps gets fixed; a report with invented details wastes a maintainer's day.
- Remove secrets and personal data from logs and screenshots before posting.
- One bug per report. If the symptom list contains two failures, split it and say so.
