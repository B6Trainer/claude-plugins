# Implementation rules

Used by the `animation-implementer` agent and the `add-animation` skill.

Each animation file has a demo frame, tokens, the animation, and its markup and script.

## Fit it into the project

- Change the existing component. Don't add a second version beside it, and keep its props, events and labels.
- Never copy the demo frame, its global rules or the sample text.
- Map every token to one of the project's own. Add only `--out` and `--spring` when the project has no match. If its browser targets lack CSS `linear()`, declare a `cubic-bezier` fallback first.
- Rename the classes to the project's convention. The short names in the files (`.row`, `.box`, `.menu`) will clash.
- Keep the timings, unless the spec or the user says otherwise or the project has motion tokens.
- Don't add a dependency. If the project already uses an animation library, use it only where it makes the code simpler.

## Make it work more than once

- The scripts drive one element through `document.querySelector`. Make each instance independent: use refs in a framework, or loop over the elements in plain JavaScript.
- Element ids, including the `clipPath` id in the liquid heart, must be unique per instance.
- In a framework, keep state such as open, selected or pressed in component state. Write per-frame values straight to the element's style.
- On unmount, clear timers, animation frames, observers and document listeners.

## Connect real events

Replace each simulated timer with the real event: the fetch for the skeleton, real progress for the button, and the real action for hold to confirm. If nothing real exists yet, leave a clearly marked TODO and report it. Never fake progress.

## Keep it accessible

- Keep every role, ARIA attribute and keyboard path from the file.
- Under `prefers-reduced-motion: reduce`, turn off the new animations and transitions, scoped to the new classes. The control must still work. The magnetic button and velocity tilt also need the check in their script.
- Never make logic wait for `transitionend` or `animationend`, because neither fires when motion is off.
- Check that text contrast still holds with the project's colours, in dark mode too if it has one.
