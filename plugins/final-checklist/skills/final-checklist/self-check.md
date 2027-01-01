# Walking the list yourself, before the person does

The list is made for a person. Most of its items can first be done by you: you start the product with the branch in it on
the person's own computer, put a build on a device, do every item as written and keep a picture of every step. The person
then looks at the pictures and ticks what they have seen. A defect found here costs an hour; found by the person, a day.

## 1. Offer it

Right after the list is published, unless the person has said they want to check it alone, offer the walk in two
sentences: what you will start, on which device, and that you will add a picture of every step to the page. Say what you
need from them (a cable, an unlocked phone). One question. A yes covers this walk: starting the server, making test
accounts, installing the test build, signing in with the test passwords. It covers nothing else on the device or the computer.

If the person asks for the walk in the same breath as the list, that is the yes.

## 2. Learn the project once, and write it down

The way to run a product is different in every project. It is written in one file of the project,
`.claude/final-checklist/self-check.md` (commit it or keep it ignored, as the project does with its other notes). If the
file is there, read it and do what it says: **the person never explains the same thing twice**. If it is not, find the
answers yourself, in this order: the project's instructions and README, its scripts, an earlier conversation in which such
a check was done, and only then the person. Then write the file:

| Question | Examples of an answer |
|---|---|
| What does the server need, and which command starts it from a branch? | a script, `docker compose up`, `npm run dev`; none: the product has no server of its own |
| Where is its data, how is a copy made and put back? | a Docker volume, a local database, a file |
| How do test accounts come to be, in every role the list names? Where do their passwords stand? | a seed script, a fixture, the registration of the product |
| How does a code of a second step (mail, SMS, authenticator) get in on a local server? | a catcher of mail, a log line, a code computed from the test secret |
| What is the client, and where is it run? | a phone by cable, an emulator, a simulator, a browser, a desktop window |
| How is the client told to use the local server? | a debug menu, a build setting, an address in a config file |
| How does the device reach the computer? | `adb reverse` for Android by cable, `localhost` in a simulator, the address in the home network |
| What works differently on a local server? | push messages, payments, mail, files in a cloud |
| What does the person have on the device that must stay? | another build of the same app, its sign-in, its data |

Names of commands and files go into that file, never into this skill. Passwords and keys go into neither: only the place
where they stand.

## 3. Prepare

1. **Copy the data first.** The branch may bring migrations that cannot be undone. No copy, no start.
2. Start the server from the pushed tip of the branch, closed to the outside, and wait for its own sign that it is ready.
   Check that what answers is that commit.
3. Make the cast the note of the list asks for (accounts, their connections, their schools or teams) with names that read
   well in a picture. Make it **before** the migrations of the branch run when that can be done: then the walk also shows
   what happens to people who were there before the update.
4. Build the client of the same branch and install it **beside** what the person uses, or over a test build of theirs.
   Never over the build they work with. Write down what was set before (the server's address, the language, the
   account, the screen's time-out), so that it can be put back.
5. Two programs that eat memory are not run at once: build first, then start the server.

Write the values of step 4 to a file, not only into the conversation: the walk is long.

## 4. Walk

- **The items are done as written**, through the screen, with the gestures a person makes. The person you are watching acts on
  the device; the other people of the item may act through the server's own interface, with their own sign-in. Never by a
  write into the database: such a check proves only that the screen can draw.
- **A picture of every step that proves something**, taken when the screen has stopped changing. Look at every picture
  yourself, whole: what stands beside the thing you check is often where the defect is. A picture of another app, of a
  notification or of personal data is deleted.
- Before every press make sure that the tested app is in front. The person may pick the device up at any moment.
- Read positions of elements from the device's own tree of elements, not by eye.
- «Passed» means that you saw the whole of «expected». Half of it is «not yet», with the reason.
- What needs a second device, a voice, a camera or a real cloud is either done another way that proves the same (say which)
  or left to the person, in plain words.
- A defect: stop at that item, find the cause in the logs of both sides, have it fixed where the branch is made, take the
  new build, do the item again, **and the earlier items that the fix touches**. An item blocked by a defect is not
  passed by arranging the data around it.
- The same order as the list. The items that take something away come last there, and so do they here.

## 5. Put the proof on the page

Write one file `evidence.json` beside the list:

```json
{
  "1": {"ok": true, "text": "one short sentence: what was seen", "shots": [["name-of-picture", "caption of the step"]]},
  "7": {"ok": false, "text": "what is left and why"}
}
```

```bash
python3 <this folder>/add_evidence.py <built page> <evidence.json> <folder with the pictures> <out folder> <language>
```

Publish the out folder (the page and its `shots/`) as the same page as before, so that the ticks stay. Under each item the
person sees «checked by Claude», the sentence, and the row of pictures, which open large.
**The checkbox stays the person's.** Your mark never ticks it.

## 6. Put everything back

Whether the walk passed, failed or was cut short: the device gets back its server address, its account where that can be
done, its settings; the forwarding of ports is removed; the server and what it needed are stopped; the data go back to the copy
when the branch's migrations would be in the way of the person's next work. Then say in two lines: how many items
passed, which did not and why, what was put back and what could not be (a sign-in the person has to do again).

Last, correct the project's file of section 2: whatever took you more than one try this time stands there for the next.
