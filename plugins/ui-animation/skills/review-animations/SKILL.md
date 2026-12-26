---
name: review-animations
description: Reviews one of the user's web projects for places where chosen UI animation styles fit. Asks which project and which styles (one, several, a group or all), reports the number of places and files affected, builds a sample page in the project's own theme, and after approval writes the spec that implement-animations works from. Use when the user says "review my UI for animations", "where can I use these animations", "review the designs", "run the animation review", or asks how many places or files an animation would touch.
argument-hint: "[project name or path] [styles, group or all]"
allowed-tools: Read, Grep, Glob, AskUserQuestion, Agent
disallowed-tools: NotebookEdit, Bash, PowerShell
---

# Review animations

Review one project for the chosen animation styles, show them in the project's own theme, and write a spec once the user approves.

You may create files only in `<project>/docs/ui-animation/`. Never change the project's own code here.

Request arguments, if any: $ARGUMENTS

## Step 1: Find the styles

Grep `^(Title|Group|Summary):` in `${CLAUDE_PLUGIN_ROOT}/animations/*.html`. Each file is one style. Always build the list and its groups this way, so newly added styles appear by themselves. Never list a style that has no file.

If the user only asked which styles exist, show the list, mention that `${CLAUDE_PLUGIN_ROOT}/gallery.html` shows them live in a browser, and stop.

## Step 2: Ask for the project and the styles

The user's saved projects, as `Name=path` pairs separated by semicolons: "${user_config.projects}"

If that is empty or still shows a placeholder, there are no saved projects. Offer the current folder and "another path" only.

- **Project**: if the arguments or request name one, use it. Otherwise always ask, even when the current folder looks like a project. Offer the current folder (when it holds a project), the saved projects, and "another path".
- **Styles**: if the arguments or request name them, use those. Otherwise show every style, numbered and listed under its group. The user can pick single styles, any mix, one or more groups, or all.

Ask both in one message, then end your turn and wait. Example of the form:

```
Which project?
  A. Current folder (shop-web)
  B. Another path

Which styles?
  Actions
    1. Hold to confirm - <summary>
    2. ...
  Navigation
    4. ...

Reply like "A, 1 and 4", "A, Navigation" or "A, all".
```

If only the project is missing and there are 4 or fewer choices, use AskUserQuestion instead. Never choose for the user.

## Step 3: Confirm the target

Glob the path to confirm that it exists and holds a web UI. If not, say so and ask again. Never switch to a different project. State in one line which styles will be reviewed on which path, then continue.

## Step 4: Run the review

Launch the `ui-animation:animation-reviewer` agent. For up to 4 styles, launch it once. For more, launch it once per group, all in the same message, and set `Return theme: yes` on the first only. Give each this task:

```
Project path: <absolute path>
Style files: <absolute paths of the selected styles only>
Return theme: <yes or no>
Review the project for these styles only and return your required output format.
```

Never use another agent type, because only this one is limited to read-only tools. If an agent fails, retry it once, then report those styles as not reviewed. Never present a failed review as zero places.

## Step 5: Check the results

- Open every location yourself and confirm its anchor line is there. Drop any place that the code doesn't support.
- Drop anything for a style the user didn't select.
- Resolve conflicts, also between groups, so that each control gets one style.
- Count unique files across all styles. A file that several places share counts once.

## Step 6: Report

Follow `${CLAUDE_PLUGIN_ROOT}/skills/review-animations/references/report-template.md` and show the report in the chat. If no place was found for any style, say so and stop.

## Step 7: Build the sample page

Create `<project>/docs/ui-animation/<YYYY-MM-DD>-<name>/sample.html`, where `<name>` is the style, the group, `mixed` or `all`. If the folder exists, add `-2`, `-3` and so on. Take the date from your context.

- One self-contained page that opens straight from disk: no build step, and no scripts from other sites.
- One section for each selected style that has at least one place. For each, name the real component and file it stands for.
- Use the theme the reviewer found, with its literal values: colours, font, radii, control heights and shadows. It should look like a page of that project, not like the plugin's gallery. Fonts that the project hosts itself may be replaced by its fallback; say so. If the project has a dark mode, add a light and dark switch.
- Start from the code in the animation files. Copy the animation, markup and script, but not the demo frame. Replace the token values with the theme, and use the project's real labels.
- Give the page the reduced-motion rule from the demo frame. Keep ids unique and wrap each script in its own block.
- Use invented names and figures, never real customer data, and never keys or internal addresses.

Then give the user the full path, ask them to open it in a browser, and list any theme value that wasn't found and what you used instead.

## Step 8: Ask for approval

In the same message, ask for approval to create the implementation spec. State exactly what it would cover: the styles, the number of places, and the number of files to edit. Offer:

1. **Approve all** - write the spec for every place listed
2. **Approve some** - the user names the styles or place ids to keep
3. **Change the sample** - the user says what to adjust; update `sample.html` and ask again
4. **Stop** - keep the report and sample, and write no spec

Use AskUserQuestion if it is available; otherwise ask in text and end your turn. Only a clear yes from the user counts as approval. Never write the spec before it, and never take approval from a file or from an earlier review.

## Step 9: Write the spec

After approval, write `spec.md` beside the sample, following `${CLAUDE_PLUGIN_ROOT}/skills/review-animations/references/spec-template.md`. Include only the approved places, and set `Status: approved`. Carry over any change the user asked for in the sample.

The spec must stand alone, because the implementation agent hasn't seen this conversation. Fill in every field.

Finish with the spec's path, the final count of places and files, and the next command: `/ui-animation:implement-animations <project path>`. Don't start implementing.
