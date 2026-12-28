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

Sections go by screen or by flow, in the order set by «The order of the items» below. When the branch touches both the app and
the admin panel, section titles start with «Приложение:» / «Админка:».

### The order of the items

One pass from top to bottom, with the same accounts and the same data, and nothing set up twice. An action changes the
state, and what could be seen before it may be out of reach afterwards. So before writing the numbers, name for every
item the state it needs and the state it leaves behind, then order:

1. Before the item that does the action stands only what the action makes impossible or costly to check: after it the
   person would need another account, new data or an undo. Ask of every such item: «can he still check this afterwards,
   with what he already has?». Yes → it does not go first; it stands after the main action, beside its neighbours by
   meaning. A wrong input that is refused, for example, can usually be checked at any moment.
2. Then the action itself, then everything that needs its result.
3. What takes the result away comes last: disconnecting, deleting, blocking, a limit reached, anything that hides what
   the other items look at.
4. What one state can show is checked together, before the state is left.

The sign of a wrong order is an item that asks for «another student», «one more account», «sign out and in again» or for
undoing an earlier item. Move that item first; another account stays only when the behaviour itself needs two.
The note under the title names the state to start from.
Why: 2026-12-29 a list first connected two accounts by a QR code and only then checked cancelling the same connection
«with another student»; the owner would have had to set up one more student for one press of «cancel».
The first correction then put a refused foreign code at number one, though it can be checked at any time: being checkable
before the action is not a reason to go first.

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

1. Heading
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

## Reply in the chat

The link and one line: how many items and which sections. The list itself is not pasted into the chat.

## Rules that stay

- Only the owner ticks checkboxes: a tick means he saw it himself.
- Moving the list into a Trello card is the `trello-card` skill, its section about a checklist that already
  exists as a page.
