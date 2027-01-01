# final-checklist — a front-end checklist for checking a branch by hand, for Claude Code

A Claude Code plugin and skill that turns the commits of a branch into a checklist for checking the app by hand.
Every item is one new behaviour on screen: a short heading, what to do with concrete data, and what should be seen.
The list is published as a page with checkboxes, so it can be ticked off on a laptop or a phone.

- `/final-checklist`, or asking for a checklist of a branch or feature, starts the skill.
- Items come from the commits and diffs of the branch against `origin/develop`, not from a task card or a spec.
- Old behaviour, code-review fixes, refactors and tests are left out.
- Every item carries a mark of risk (🔴 great damage, 🟡 medium impact, 🟢 small impact), explained at the top of the page.
- The page (`build_check_page.py`, `check_template.html`) has sections by screen, a counter of checked items, and
  remembers the ticks in the browser.
- `reference-example.md` is the approved sample list; the skill copies its shape. The sample is in Russian;
  the list, the page and the reply are in the language you write in.
- `add_evidence.py` puts the pictures of Claude's own check under the items.
- Needs `git` and `python3`.

## Let Claude check the list first

After the list is published, Claude offers to walk it on its own: it starts your server from the branch on your computer,
installs the build on your phone, emulator or browser, does every item and puts a picture of each step under it on the
same page. You look at the pictures and tick what you agree with; only you tick.

To turn it on:

1. Say «yes» to the offer, or ask for it at any moment: «walk the checklist yourself on my phone».
2. Connect the phone by cable with debugging allowed, and unlock it. An emulator, a simulator or a browser needs nothing.
3. Answer what Claude could not find in the project: usually how the server is started and how the app is pointed at it.

The answers are written to `.claude/final-checklist/self-check.md` of your project, so the next branch needs only step 1.
It works with any stack: Claude looks for your own scripts, containers and test accounts first. Your data are copied
before the branch's migrations run, and the device and the server are put back as they were at the end.

## Install

```
/plugin marketplace add JashIbra/final-checklist
/plugin install final-checklist@final-checklist-marketplace
```

Or copy `plugins/final-checklist/skills/final-checklist/` into `~/.claude/skills/`.

If the skill is useful to you, a star on [the repository](https://github.com/JashIbra/final-checklist) helps others find it.

## License

See [LICENSE](LICENSE).
