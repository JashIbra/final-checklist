---
name: final-checklist
description: Front-end checklist of a branch for checking it by hand — what a person sees and presses on the screens of the app and the admin panel; items with «Сделать» and «Ожидается», published as a page with checkboxes. Use when the user types /final-checklist, or asks for "чеклист", "чек-лист проверки", "что чекнуть", "что проверить руками", "чеклист для клиента / бэкенда / админки", "список ручной проверки" for a branch or feature.
---

# Front-end checklist of a branch

The owner walks through this list with the app in hand, before a merge. So every item must be something the
branch really brought to the screen, and doable without reading the code. The list, the page and the reply are in the
language the person writes to you in; the examples below are in Russian.

`reference-example.md` in this folder is the approved sample. Copy its shape.

## Source of the items

1. `git fetch`, then `git log --reverse --no-merges origin/develop..<branch>` and the diff of **every** commit.
   Never a Trello card or a spec: they describe what was wanted, including things the branch did not touch.
2. Before publishing, name for every item the commit that introduces it. An item without a commit is removed.

## What gets an item

- One item = one new behaviour on screen. Two items about the same behaviour are joined. Nothing that already
  worked before the branch: the owner asks «а разве раньше не было?» and has the item removed.
- No item for a thing the next item cannot be done without: «the menu has the item X», «the button is there», «the
  screen opens». The item that presses it proves it. An item stays only when it checks a rule a person could get wrong:
  who does NOT see the thing, what is refused, which text or number is shown, what changes after the action.
  Why: 2026-12-15 the list of a school-transfer branch opened with «В меню есть пункт „Перевести в другую школу“»,
  right before the items that press it; the owner called it «банальный пункт» that only makes the list longer.
- «Ожидается» holds only the result the action was made for: a rule, a text that informs or warns, data that changed.
  Never how a control looks or reacts while it is used: «the chosen row is highlighted and ticked», «the window closes»,
  «there are no radio circles», «a heading and a divider are shown», colours, places, sizes. The owner sees a broken
  look himself the moment he presses. A branch that only changes the look of a screen gets one item naming the screen,
  not an item per detail.
  Why: 2026-12-15 an item said «Выбранная школа подсвечена и отмечена галочкой справа… окно закрывается»; the owner:
  «само собой разумеющиеся вещи… зря трачу силы на чтение».
- Left out: everything a request or a test can check. A refusal of the server (a role on a kiosk, a missing field, a
  wrong code), a field error, a failure without internet, a race, a draft that survives a restart. Check these yourself
  before giving the list: send the request to the Dev server with the headers of that build, or name the test that covers
  it, and say the result in the reply. The list keeps only what needs eyes and hands: a whole flow once, the camera, a
  message that travels between two apps.
  Why: 2026-12-24 a parent's list of 18 items asked the owner to sign in on a kiosk only to see a refusal; he said he
  sees no point in checking by hand what one request shows. 8 items were left.
- Left out: fixes that came from code review (faster loading, a focus ring, a shared string), refactors, tests, and
  any section «что не должно измениться». The owner checks what the feature was made for, nothing else.
- Left out too: dark theme, Arabic/RTL, D-pad, rotation, loading and empty states — unless the branch was made for
  exactly that. The owner had such items removed and called them «банальные».

## Item shape

- Heading: two to five words naming what is checked.
- «Сделать:» one or two sentences with concrete data — which account, which school, which number to type.
- «Ожидается:» what is seen on screen, with exact texts.
- Screens, tabs, buttons and texts are named as the UI shows them, taken from the string resources of the list's language and put
  in «». Never a code name: the owner looks for the words on the screen.

- **The heading starts with the item's mark of risk**: `1. 🔴 Очистка на всех устройствах`. It says how much a person
  loses when the item is broken:
  - 🔴 great damage: lost or deleted data, someone else's data, things that happen at the same moment.
  - 🟡 medium impact: who is told, when, what is shown.
  - 🟢 small impact: a tap opens the right screen, a wording, a look.
  - The meaning of a mark names the impact of a mistake, never how to read or check («line by line», «skim»): the owner
    decides that himself (2026-12-30).
  Mark all items or none: the page builder refuses a half-marked list and shows the meaning of the marks at the top. A mark
  never changes the order of the items, which follows only the rule below.
  Why: 2026-12-30 the owner asked for the marks of the commit review here too, to see where to concentrate.

Sections go by screen or by flow, in the order set by «The order of the items» below. When the branch touches both the app and
the admin panel, section titles start with «Приложение:» / «Админка:».

### The order of the items

**The rule: checking one item must not make the items after it harder to check.** Harder means that the person would
need another account, new data, a wait or an undo that he would not have needed in another order.

For every item ask: «after it is done, which of the items below become harder?» Those move above it. An item that makes
nothing harder and can be checked at any moment gets no special place: it stands beside its neighbours by meaning.
So what an action takes away is checked before the action (cancelling a connection before connecting), and what takes
away the result of the others comes last (disconnecting, deleting, blocking).

**Everything that cancels, deletes, finishes, hides or disconnects stands at the very end of the whole list**, in its own
last sections, not at the end of its screen's section. The person leaves items unticked and comes back to them: one waits
for a new build, one is to be looked at again after a fix. Until the last sections he must find the same accounts and data
as at the start, and never have to create something again. After the last sections he needs the data for nothing more.
Within them, what takes away least comes first. The only exception is an item that can be checked only before the main
action, as above.

**Prove the order before publishing, and again after every change of the list.** Walk the finished list from top to bottom
as the person will, and write beside each item (for yourself, not on the page) what it needs and what it uses up, cancels,
finishes or hides: a connection, a record, a task, a time of day, an account. For everything used up, look through ALL
items below for one that needs it. Found → move the item, or word it so that something is left («create two, cancel
one, keep the other for the next items»). A changed order without this walk is not finished. When some items are already
ticked, prefer the wording to the move.

The sign of a broken rule is an item that asks for «another student», «one more account» or for undoing an earlier item.
Another account stays only when the behaviour itself needs two. The note under the title names the state to start from.
Why: 2026-12-29 a list first connected two accounts by a QR code and only then checked cancelling the same connection
«with another student». The first correction put a refused foreign code at number one, though it can be checked at any
moment and makes nothing harder. The owner then gave the rule above in his own words.
The same day the reordered list still told him to cancel the task that the next two items needed: only the place he had
named was looked at, the whole list was not walked. Hence the walk.
And the item that cancelled a task still stood in the middle: the item above it was waiting for a corrected build, and
cancelling would have changed the very state he wanted to look at again. Hence the last sections.

The note under the title names what is needed: the build (branch and short commit of the tip), the server, the
accounts, and any precondition (for example «удалить приложение, подсказка показывается один раз»).

The list covers the client side: the app and the admin panel. A backend-only branch gets no such page unless the owner
asks for one.

## Markdown, page, publishing

The list is written to `.claude/plans/<branch-name>-final-checklist.md` of the working copy, `/` in the branch name
written as `-` (git-ignored; never force-add it):

```markdown
# Проверка <фича>

Note: build, server, accounts, preconditions.

## Section

1. 🟡 Heading
   Сделать: …
   Ожидается: …
```

Then build the page into the session's scratchpad:

```bash
python3 ~/.claude/skills/final-checklist/build_check_page.py <list.md> <scratchpad>/final-checklist.html \
  ~/.claude/skills/final-checklist/check_template.html "<repository>-<branch>-check" <language>
```

`<language>` is the language of the list: `ru` and `en` are in `page_words.json` beside the script. For any other language
write a JSON file in the scratchpad with the keys of `en` translated (`dir` is `rtl` for Arabic, Persian, Urdu, Hebrew) and
pass its path. «Сделать» and «Ожидается» in the list are exactly the words of that file.

Publish it with the Artifact publishing tool (`icon: "checklist"`, title «Проверка <фича>»).

On every later change: update the markdown, rebuild, and republish the **same** artifact with the **same**
localStorage key — a new link or a new key loses the owner's ticks. In a new session, find the artifact by its title.
Ticks belong to item positions (`s1`, `s2`, …), so once he has ticked something add new items at the end of the page where possible, and say in
the reply when an insertion or removal has shifted ticked items.

After publishing, show the Artifacts pane, not the local HTML file: the local preview is always light and its
counter shows «0 из 0».

## How the page folds

A ticked item folds to its heading line, struck through; unticking it opens it again. A section whose items are all
ticked folds to its title with a «Раскрыть» button. An unticked item never folds and never moves, so an item the owner
could not check yet stays in sight while he goes on to the next ones. Do not reorder or hide unticked items.
Why: 2026-12-15 the owner ticked the sections he had checked, skipped an item that waited for a new build, and asked
that checked blocks close while the skipped item stays.

## Walking the list yourself

Right after publishing, offer to walk the list yourself: the server of the branch on the person's own computer, the build of
the branch on a device of theirs, a picture of every step on the page. `self-check.md` in this folder holds the whole way:
how to offer it, how to learn the way this project runs and write it down for the next time, what to copy first, how to
walk, how the pictures get under the items, what to put back. Read it before the offer and follow it after a yes. When
the person has asked for the walk already, start it without the offer.

## Reply in the chat

The link and one line: how many items and which sections. The list itself is not pasted into the chat.

## Rules that stay

- Only the owner ticks checkboxes: a tick means he saw it himself.
  What you have checked yourself stands under the item as a line with pictures, never as a tick.
- Moving the list into a Trello card is the `trello-card` skill, its section about a checklist that already
  exists as a page.
