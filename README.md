# frontend-checklist — a front-end checklist for checking a branch by hand, for Claude Code

A Claude Code plugin and skill that turns the commits of a branch into a checklist for checking the app by hand.
Every item is one new behaviour on screen: a short heading, what to do with concrete data, and what should be seen.
The list is published as a page with checkboxes, so it can be ticked off on a laptop or a phone.

- `/frontend-checklist`, or asking for a checklist of a branch or feature, starts the skill.
- Items come from the commits and diffs of the branch against `origin/develop`, not from a task card or a spec.
- Old behaviour, code-review fixes, refactors and tests are left out.
- The page (`build_check_page.py`, `check_template.html`) has sections by screen, a counter of checked items, and
  remembers the ticks in the browser.
- `reference-example.md` is the approved sample list; the skill copies its shape. The sample is in Russian, and so
  are the fixed words of the page and of the item shape.
- Needs `git` and `python3`.

## Install

```
/plugin marketplace add JashIbra/frontend-checklist
/plugin install frontend-checklist@frontend-checklist-marketplace
```

Or copy `plugins/frontend-checklist/skills/frontend-checklist/` into `~/.claude/skills/`.

## License

See [LICENSE](LICENSE).
