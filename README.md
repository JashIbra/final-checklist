# final-checklist — a front-end checklist for checking a branch by hand, for Claude Code

A Claude Code plugin and skill that turns the commits of a branch into a checklist for checking the app by hand.
Every item is one new behaviour on screen: a short heading, what to do with concrete data, and what should be seen.
The list is published as a page with checkboxes, so it can be ticked off on a laptop or a phone.

- `/final-checklist`, or asking for a checklist of a branch or feature, starts the skill.
- Items come from the commits and diffs of the branch against `origin/develop`, not from a task card or a spec.
- Old behaviour, code-review fixes, refactors and tests are left out.
- Every item carries a mark of risk (🔴 check with care, 🟡 check the rule, 🟢 one look), explained at the top of the page.
- The page (`build_check_page.py`, `check_template.html`) has sections by screen, a counter of checked items, and
  remembers the ticks in the browser.
- `reference-example.md` is the approved sample list; the skill copies its shape. The sample is in Russian;
  the list, the page and the reply are in the language you write in.
- Needs `git` and `python3`.

## Install

```
/plugin marketplace add JashIbra/final-checklist
/plugin install final-checklist@final-checklist-marketplace
```

Or copy `plugins/final-checklist/skills/final-checklist/` into `~/.claude/skills/`.

If the skill is useful to you, a star on [the repository](https://github.com/JashIbra/final-checklist) helps others find it.

## License

See [LICENSE](LICENSE).
