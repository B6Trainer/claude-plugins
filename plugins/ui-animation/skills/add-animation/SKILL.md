---
name: add-animation
description: Adds one named UI animation to one named component straight away, without a review or spec - toggle squash, hold to confirm, magnetic button, tab pill glide, skeleton handoff, button to progress, origin-aware menu, search expand, velocity tilt or liquid heart. Use only when the user names both the animation and the component, such as "add the liquid heart to LikeButton". For finding places, for several components or for a whole project, use review-animations instead.
argument-hint: "[animation name] [file or component]"
allowed-tools: Read, Grep, Glob, AskUserQuestion
---

# Add animation

Add one animation from this plugin's library to one component, so that it looks and behaves like the project's own. This is the quick route for a small change. Anything wider goes through `/ui-animation:review-animations`.

Request arguments, if any: $ARGUMENTS

## Step 1: Find the animations

Grep `^(Title|Summary|Use for|Avoid for):` in `${CLAUDE_PLUGIN_ROOT}/animations/*.html`. Each file is one animation. Always build the list this way, so newly added animations appear by themselves.

If the user only asked which animations exist, show the list, mention that `${CLAUDE_PLUGIN_ROOT}/gallery.html` shows them all live in a browser, and stop.

## Step 2: Settle what goes where

- If the request names the animation and the component, use them and don't ask.
- If it names only one of the two, or covers several components, or is open ("make this feel alive"), suggest `/ui-animation:review-animations` and stop. The review counts the places and files and shows a sample first.
- If a request matches an `Avoid for` line, say so in one sentence and name the better option. Then do what the user decides.

## Step 3: Learn the project

Before writing code, find:

- the framework, and how components are written
- how styles are done: plain CSS, CSS Modules, Tailwind, styled-components or other
- the existing colour, radius, spacing and motion tokens
- the existing component to change, and everything that uses it
- any animation library already installed

## Step 4: Add it

Read the chosen file and `${CLAUDE_PLUGIN_ROOT}/skills/implement-animations/references/implementation-rules.md` in full. Follow every rule there.

## Step 5: Check and report

Run the project's own type check, lint and tests, if it has them. When a browser is available, try the control with pointer and keyboard.

Then report briefly: which animation went where, the files changed, any TODO left, and what you couldn't check.
