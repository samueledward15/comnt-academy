# Comnt UI v1 · Comnt Nav

Shared navigation layer for every Comnt app: home folders → (sub)folders → units → steps.
Content is never rewritten; Comnt Nav shows/hides the app's own sections.

Use in an app (vendor the two files into `comnt-nav/`, bump `?v=` on updates):
```html
<link rel="stylesheet" href="comnt-nav/comnt-nav.css?v=1">
<script>window.COMNT_NAV = { /* config */ };</script>
<script src="comnt-nav/comnt-nav.js?v=1"></script>
```
Config keys: `title, storeKey, hubUrl, fabIcon, mountAfter, hide[], theme{}, home{eyebrow,title,lead,art}`,
`folders[{id, title, sub, icon, big, soon, parent, units[], children[], unit, skip[]}]`,
`units[{id, container, steps, mode:'steps'|'raw', title, num, teaser, ...}]`, `alias{}`, `titles{}`, `titlesBySuffix{}`, `badges{}`, `onShow(unit, step)`.
Button-only mode: `{ fabOnly: true, hubUrl, fabIcon, text:{hub} }`.

Routes: `#home`, `#f-<folder>`, `#u-<unit>` (resume), `#<step id>`; any id inside a step opens that step.
Progress: visited steps per unit in localStorage (`storeKey`).
Used by: comnt-physics, comnt-bio (full), comnt-statics (button only).
