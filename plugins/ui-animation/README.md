# UI Animation

Ten ready-made micro-interactions for any web project. A review agent finds where they fit and shows them in your project's own theme. An implementation agent then applies what you approve. No libraries needed.

See them all live: open [gallery.html](gallery.html) in a browser.

## Install

    /plugin marketplace add B6Trainer/claude-plugins
    /plugin install ui-animation@b6-plugins

## Run it

**1. Review**

    /ui-animation:review-animations

It asks which project to review and which styles to look for: one, several, a group or all. You get:

- the number of places that can change, and the number of files affected
- a sample page with those animations in your project's theme
- a question: approve the spec, approve part of it, change the sample, or stop

To skip the first questions: `/ui-animation:review-animations <project path> Navigation`

**2. Implement**

    /ui-animation:implement-animations

It works only from an approved spec. Without one, it asks you to run the review first. It never commits.

**Quick route for one component**, with no review or spec:

    /ui-animation:add-animation liquid-heart src/components/LikeButton.tsx

## What gets written

| Step | Writes |
|---|---|
| Review agent | Nothing. It has only the Read, Grep and Glob tools |
| Review command | `docs/ui-animation/<date>-<name>/sample.html`, and `spec.md` after you approve |
| Implementation agent | Only the files listed in the spec, plus its progress ticks in `spec.md` |

## Your project list

Optional. Set **Your projects** in the plugin's configuration, as `Name=path; Name=path`. It is saved in your own settings, not in this repository.

## Animations

| Animation | File | Group | Use for |
|---|---|---|---|
| Toggle Squash | `toggle-squash` | Feedback | Settings that apply at once |
| Hold to Confirm | `hold-to-confirm` | Actions | Destructive actions |
| Magnetic Button | `magnetic-button` | Actions | The main call to action on a marketing page |
| Tab Pill Glide | `tab-pill-glide` | Navigation | Two to five sibling views |
| Skeleton Handoff | `skeleton-handoff` | Feedback | Loading content with a known layout |
| Button to Progress | `button-to-progress` | Actions | Uploads and exports |
| Origin-Aware Menu | `origin-aware-menu` | Navigation | Context and overflow menus |
| Search Expand | `search-expand` | Navigation | Secondary search in a header |
| Velocity Tilt | `velocity-tilt` | Feedback | Draggable cards |
| Liquid Heart | `liquid-heart` | Feedback | Likes and saves |

## Add an animation

1. Copy a file in `animations/` to `animations/<name>.html`. Keep the comment at the top with its `Title`, `Group`, `Summary`, `Use for`, `Avoid for`, `Look for` and `Timing` lines, because the review builds its list and searches from them.
2. Keep it to one file with no external links, and make it work by keyboard and with reduced motion.
3. Add it to `gallery.html` and to the table above.
4. If people will ask for it by name, add the name to the description in `skills/add-animation/SKILL.md`.
5. Raise `version` in `.claude-plugin/plugin.json`.
