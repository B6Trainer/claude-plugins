# Report template

```markdown
# Security review: <project>

**Path:** <path> | **Date:** <date> | **Stack:** <stack>
**Checks run:** <titles> | **Not completed:** <titles, only if any>

## Summary

| Critical | High | Medium | Low |
|---|---|---|---|
| n | n | n | n |

<2-3 sentences: overall state and the most urgent problem.>

## Critical

### <ID>: <title>
**Where:** `path:line` | **Confidence:** Confirmed/Likely | **CWE:** <id>
**Problem:** ...
**How it could be abused:** ...
**Suggested fix:** ... (short code or config example)
**Test after fixing:** ...

## High
## Medium
## Low

## Fix first
<Numbered order of at most 5 fixes, by risk reduced for effort.>

## Passed
<One line per control, with location.>

## Couldn't verify from code
<One line per item: what to check and where.>
```

- Keep all four severity headings. Write "None found" under an empty one.
- Keep the IDs from the reviewers (`AUTH-1`, `IMG-2`).
- If a check was not applicable, say so in the summary with the reason.
- Close with one line: this is a source code review, so it doesn't replace testing the running application.
