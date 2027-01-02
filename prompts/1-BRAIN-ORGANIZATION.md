# 🟢 Prompt 1: Give your AI a brain organization (the skill tree)

**In one line:** your rules get one clear place each, so Claude finds them.

**Why:** an AI starts every chat empty. If your rules live only in old chats, it forgets them. If they live in one giant notes file, it reads too much and finds too little. Give it a tree: a small trunk, one branch per job, every rule in exactly one place.

## 📋 Paste this into Claude Code
```
Organize your memory of my work as a skill tree, so every chat starts from everything I taught you. Use what you already have (my skills, CLAUDE.md, notes) and what I tell you now. Nothing there yet? Ask me which three kinds of work we do. Copy before you change, and show me the plan before you move anything.
1. One skill per job (for example: songs, books, website). Each skill is a folder in ~/.claude/skills/<name>/SKILL.md with a clear description of WHEN to open it, using the words I really use.
2. Each skill page is short: a trunk under about 500 words with the order of work (if I never told you one, write "order: not told yet"), and small branch pages (one topic each) for details. Open only the branch you need.
3. One rule, one home. Never copy a rule into three pages; point to its home instead.
4. Every page ends with a small map: which skill it grows from, and which pages are its neighbours.
5. A short index: one line for each skill (name, what it is for), in my global CLAUDE.md (~/.claude/CLAUDE.md), because that file is read in every chat. Put these rules themselves into a skill called "skill-tree", so later chats keep them.
6. When I give a real rule, correction or wish: write it into the job's skill the same minute, with my own words and the date. It REPLACES the old sentence about the same thing. "Ok", "approved", jokes and questions save nothing.
7. When a page grows too long, prune it into branches, but never delete a fix that really worked; move it to an archive folder and say where it is.
8. Before any job: open the job's skill first, then work from it, not from old chats.
9. The tree needs a LOGIC. Start every skill page with these four lines:
   - Purpose: what this skill is for, in one sentence
   - Grows from: which older skill it comes from (the first one: "nothing, this is a trunk")
   - Same: what it shares with that parent (do not write it again, point to it)
   - Different: what is new here (only this is written down)
   No honest answer for "Different"? Then it is not a new skill, only a new branch page of the old one. A branch page needs just its purpose and one line on what is different.
10. NAMES: I name the skills. When a new one is needed, offer me three short names, each time, (job + thing, like "song-voices"), and take mine if I say another. Put the name AND the words I really say for that job into the description.
11. TRAIN THE NAME: after a new skill is made, test it. Write five sentences I might really say, and check that each one leads you to the right skill. One goes wrong? Then change the description; do not ask me to talk differently.
At the end show me one map of the whole tree with one line for each skill.
```

## ⚙️ How it works
Think of a kitchen. Forks in one drawer, spices in another, and a label on each door. Claude reads only the labels first (short descriptions), then opens the one drawer it needs.

## 🧠 The logic behind it
- **Claude reads before it works, and reading costs time and money.** Ten short pages beat one giant one.
- **One rule, one home.** If a rule stands in three places, you change one and the other two still say the old thing.
- **Labels in your own words.** You say "fix the shop page", not "e-commerce frontend". The label must say what you say, or the drawer stays shut.

## 🍀 Every tree needs a logic
A pile of skills is not a tree. In a tree you can say **why** each branch grows where it does.

```
video                      purpose: make films people enjoy
 ├── video-titles          same: our colors    different: big letters
 ├── video-music           same: our mood      different: quiet under the voice
 └── video-upload          same: the checklist different: YouTube steps
```

Learn something about colors, and you write it **once**, in `video`. All three branches have it. That is the whole trick: **same goes up to the parent, different stays in the branch.**

## 🏷️ Name your skills, then teach Claude the names
You are the one who talks, so you pick the names. A name works when you would say it without thinking.

| Weak name | Good name | Why |
|---|---|---|
| `content-pipeline-v2` | `video-upload` | It says the job and the thing. |
| `helper` | `before` | One word you already use. |
| `quality-assurance` | `slop-stop` | You remember it, and it makes you smile. |

**Training takes three small steps:**
1. **Name it.** "Call this one slop-stop."
2. **Give it your words.** "Open it when I say slop, ugly, or not again."
3. **Try it in a new chat.** Say "this looks like slop". Did Claude open `slop-stop`? If not, add the words you used to its description.

From then on one word from you carries a whole page of know-how.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "You forgot again" | The page was not opened, or it has no good label. Fix the label. |
| "Call it slop-stop" | That is the name now, everywhere. Use it back to me. |
| "This is too long" | Split the page into branches. |
| "Where did you put that?" | It needs one home, and the index must name it. |

## ✅ Check that it works
Open a new chat and name a job in your own words. Claude should tell you which page it opened.
