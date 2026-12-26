# Spec format

Write everything between the lines, starting with the heading.

---

# UI animation spec: <project name>

Status: approved
Approved on: <YYYY-MM-DD>
Styles: <approved styles>
Places: <n>
Files to edit: <n>
Sample: sample.html

## Project

- Stack: <framework, styling method, component library>
- Styling convention: <how classes or styled components are named, with an example>
- Animation library: <name, or none; do not add one>
- Checks to run: <type check, lint, test and build commands found in the project, or none>

## Tokens

| Token in the animation file | Use in this project | Defined at |
|---|---|---|
| `--ctl` | <project token or value> | <path:line> |

New shared tokens: <name, value and file, or none>

## Shared changes

- <file and change, or none>

## Places

### [ ] <place id>: <control name>

- Style: <title> (`<animation file name>`)
- Location: <path:line> <component or selector>
- Anchor: `<exact line of code>`
- Now: <current behaviour>
- Change: <exact behaviour after the change, with timings>
- Keep: <props, events, labels and behaviour that must not change>
- Real event: <what drives it: the click handler, fetch or progress source; or "none yet, leave a TODO">
- Files to edit: <paths>
- Also affected: <paths, or none>
- Done when: <what to see with pointer, with keyboard and with reduced motion>

## Files to edit

- <path> - <place ids>

## Out of scope

- <places the user left out, and anything else that must not be touched>

---

- `Status:` must be exactly `approved`, on its own line. The implementation agent looks for it.
- Keep `[ ]` on each place. It is ticked when that place is done.
- `Files to edit` must be complete, because the implementation agent may not edit any other file.
