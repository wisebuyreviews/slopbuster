# 🟢 SLOPBUSTER: Grow a Good Workflow With Your Claude

> ## 🟢 Slop in = slop out.
> ## 🌳 Problem? Fix it at the source.

**What we discovered:** our AI was not lazy and not stupid. It was **confused**. It had thousands of saved sentences, and many of them fought each other. Here we show how to find them, correct them, and go round with a little logic until you have **one good workflow and no confusion**.

## 🚪 Two doors

| 🐣 New here? | 🌱 Your workshop is already a mess? |
|---|---|
| **[Adopt your own baby Claude](ADOPT-A-BABY-CLAUDE.md)** and keep him out of the slop factory. No technical knowledge needed | **[Grow a good workflow](GROW-A-GOOD-WORKFLOW.md)**: one short page that gets better with every mistake, and never longer than it has to be |

**🚫 Before you start: [What not to do](WHAT-NOT-TO-DO.md).** We did all of it, so you don't have to.

**Then, in this order:** 🕵️ [The case of the gray men](THE-CASE-OF-THE-GRAY-MEN.md), a true story of how we found a root → 🩺 [the fix-at-root skill](skills/fix-at-root/SKILL.md), newly healed → 🔍 [Workflow Review Dash](workflow-review-dash/README.md), look under the hood.

*Claude Code skills + a hook that help Claude search its own past chats and reuse the fix that already worked, instead of re-inventing. Memory for AI agents, prompt engineering, fewer repeated mistakes. Works with Claude Code (Anthropic) on Windows, Mac and Linux.*

## 🧠 Teach your Claude to find the answer it already found

One prompt you paste into Claude Code. In a few minutes your Claude has a "before" memory: when something breaks again, it looks up how it fixed it last time, in seconds, instead of spending hours inventing a brand-new way.

> **[Get the prompt: SLOPBUSTER-PROMPT.md](SLOPBUSTER-PROMPT.md)**: copy, paste into Claude Code, done.

> **[Workflow Review Dash](workflow-review-dash/README.md), look under the hood.** See every instruction your Claude follows, let it find the ones that fight each other, edit them, and ask about any line. One page on your own computer, nothing to install but Python.

> **One AI, a folder of recipes, and a gardener who keeps them healthy.**
> Your Claude is one good worker. Each skill is a recipe book on the shelf: say "make a song" and it opens the song book. That works wonderfully, until the books fill up with rules that fight each other. Then somebody has to prune. This repository shows you how.

## 🎬 Watch first: how it all started

| The walk and talk | The song it ended in |
|---|---|
| [![Why Does Claude Keep Forgetting? Watch on YouTube](pictures/walk-and-talk.jpg)](https://youtu.be/gUGExLxKYoI) | [![Slop Busters, the music film. Watch on YouTube](pictures/slop-busters-film.jpg)](https://youtu.be/OhSMwrw8Bt4) |
| **[Why Does Claude Keep Forgetting?](https://youtu.be/gUGExLxKYoI)** I went for a walk and told the whole story: two AIs, one garden, the magic word BEFORE, and what really helped. It ends with the song | **[SLOP BUSTERS!](https://youtu.be/OhSMwrw8Bt4)** Sunny is handcuffed to the slop machine. Who are you going to call? [Listen (MP3)](song/Slop-Busters.mp3), [sing along (words)](song/lyrics.md) |

## 📚 The chapters

Read it like a small book, or jump to what you need.

| Chapter | What you learn | Pages |
|---|---|---|
| **1. [The Garden](chapters/1-THE-GARDEN.md)** **NEW, start here** | The whole idea in one picture: the players, the tools, the intercom and the logic | [The Garden](chapters/1-THE-GARDEN.md) |
| **2. Planting and watering** | Give every rule a home, name your skills, let Claude save by itself | [Prompt 1](prompts/1-BRAIN-ORGANIZATION.md), [Prompt 7](prompts/7-AUTO-SAVE.md) |
| **3. Finding your way** | The intercom, and picking what already worked | [Prompt 2](prompts/2-LOCAL-AI-SEARCH.md), [Prompt 3](prompts/3-THE-BEFORE-FUNCTION.md) |
| **4. Pulling weeds** | Wrong words, wrong rules, and getting them out by the root | [Prompt 4](prompts/4-PROMPT-ENGINEERING.md), [Prompt 5](prompts/5-SOURCE-IS-THE-PROMPT.md), [Prompt 6](prompts/6-FIX-AT-ROOT.md) |
| **5. Take off the straitjackets** **NEW** | Bandaids and stops pile up when the root is not healed. How to find them and take them off | [Prompt 9](prompts/9-TAKE-OFF-THE-STRAITJACKETS.md) |
| **6. Two AIs, one team** | How to brief GPT with the whole poem or chapter, and give it a skill book it can't forget | [Prompt 8](prompts/8-TWO-AIS-ONE-TEAM.md) |
| **7. The guidebook** | Real cases, and how to train slop out of your AI for good | [Find the source](FIND-THE-SOURCE.md) |
| **8. Grow a good workflow** **NEW** | One short workflow, approved or unapproved, and the one sentence that gets corrected | [Grow a good workflow](GROW-A-GOOD-WORKFLOW.md), [Prompt 10](prompts/10-THE-APPROVED-BUTTON.md), [The case of the gray men](THE-CASE-OF-THE-GRAY-MEN.md) |

## 🧩 Pick your prompt

Each one stands alone. Open it, copy the grey box, paste it into Claude Code. Every page also tells you **how it works**, **the logic behind it**, and **what your words mean to Claude**.

| What bothers you | Paste this | What it does |
|---|---|---|
| "I explain the same thing every day" | [7. Auto-save](prompts/7-AUTO-SAVE.md) **NEW** | Claude writes your rules down by itself and tells you what it saved |
| "It forgets my rules" | [1. Brain organization](prompts/1-BRAIN-ORGANIZATION.md) | One clear place for each rule, a logic behind the tree, and skill names you choose yourself |
| "We talked about this already" | [2. Local AI search](prompts/2-LOCAL-AI-SEARCH.md) | Finds it in your old chats, on your own PC |
| "It worked before!" | [3. The "before" function](prompts/3-THE-BEFORE-FUNCTION.md) | Looks up the old cure first, invents last |
| "The pictures come out wrong" | [4. Prompt engineering](prompts/4-PROMPT-ENGINEERING.md) | Finds the word the AI took literally |
| "Why does it keep happening?" | [5. The source is the prompt](prompts/5-SOURCE-IS-THE-PROMPT.md) | Finds where the mistake comes from |
| "The pictures don't fit the poem" | [8. Two AIs, one team](prompts/8-TWO-AIS-ONE-TEAM.md) **NEW** | GPT gets the whole story, Claude keeps the memory for both |
| "So many rules and nothing gets done" | [9. Take off the straitjackets](prompts/9-TAKE-OFF-THE-STRAITJACKETS.md) **NEW** | Finds the rules that tie your AI up, shows whose they are, takes off the ones that only hide a mistake |
| "Two rules fight each other and I can't see where" | [Workflow Review Dash](workflow-review-dash/README.md) **NEW** | Shows all instructions on one page and puts contradictions side by side |
| "Which recipe was that again?" | [The loop, easy names and grafting](workflow-review-dash/README.md#-the-loop) **NEW** | `song-workflow`, `song-meme-workflow`: names you would say yourself, and how one healthy workflow grows the next |
| "It is not listening to me!" | [9. Too many bosses](prompts/9-TAKE-OFF-THE-STRAITJACKETS.md) **NEW** | Finds the rules that fight each other, so your newest word wins |
| "The more I review, the worse it gets" | [10. The APPROVED button](prompts/10-THE-APPROVED-BUTTON.md) **NEW** | Praise stops turning into rules. A correction replaces the old sentence |
| "It came back!" | [6. Fix at root](prompts/6-FIX-AT-ROOT.md) ([full skill](skills/fix-at-root/SKILL.md)) | Fixes the cause and every copy of it |

**Not sure? Start with 1, then 7, then 3.** A place for the rules, saving by itself, looking back first. Do 8 last: your Claude must know you before it can brief another AI.

**How they work together:** you say something → Claude **looks back** (2, 3) → does the work, and if it breaks, **finds the source** (4, 5, 6) → **saves the lesson** (7) in its **place** (1) → the next chat starts smarter.

> **Chapter 7: [FIND-THE-SOURCE.md](FIND-THE-SOURCE.md)**: a guidebook for training your AI out of slop. Find where the fault came from (another AI's prompt, your program, your own earlier rule, the input, a switched-off check) and fix it there, so all future output is fixed. With a paste-in prompt.

---

## 📖 The story (a true one)

We make music films with AI: songs, singers, painted scenes, short film clips. One day the water behind the couple in a film stood frozen like a photo.

I said: *"You had it before. I have seen the water move."*

Claude did not look. It built a tracing program. Then a water-layer program. Then a fallback for the fallback. Hours went by. I kept saying "before". It kept inventing.

When it finally searched its own old chats, the cure was there, **three days old**, in one sentence:

- name the water's motion first, in plain words ("real waves swell, roll in, break and run up the sand"),
- and leave out "the camera stands perfectly still", because those words told our own program to freeze the picture.

**It was the prompt, not a missing tool.** A word search of the old chats found it in under a second. (Measured: 1.2 seconds over 12,960 old messages; the first full read took 86 seconds, once.)

A company worth two trillion dollars builds one of the smartest AIs on earth, and nobody gave it the simplest habit every grandmother has: *"How did we fix this last time?"* So we did. LOL.

## 🪵 The issues we had (so you can skip them)

| What went wrong | Why | What fixed it |
|---|---|---|
| "You had it before" was heard as small talk | nothing told Claude to search | skill `before`, plus a hook that searches by itself on every complaint |
| Hours of new programs for an old problem | inventing felt smarter than looking | first question, always: **"How did this issue get addressed before?"** |
| The cure was lost | an old skill page was trimmed, and the working fix went into an archive nobody read | never prune a cure with proof; the search reads the archives too |
| Half the cure came back, half didn't | the fix was written down once but not placed in the program that writes the prompts | a fix lives where every job passes (the prompt-writing code), not only in a note |
| Other AIs did odd things | they take words literally: "perfectly still" froze water, "coastal" painted a sea, "no sea" painted a sea, "family" added a child, "walk towards the viewer" walked out of the picture, "bow" made a theatre bow | skill `prompt-rewrite`: suspect the words first, rewrite in the model's language, test one |
| Rigid word lists didn't fit new cases | every scene is different | a prompt council (another model as prompt expert + engineer), fed with every earlier cure, writes three new prompts; Claude redraws with them by itself, looks, and keeps the one that is right |
| The same fault came back after "fixed" | "fixed" was said without proof | "on trial" until a new result was seen, "proven" only when the owner approved it |
| The owner repeated himself | the lesson stayed in the chat | every real rule and correction goes into the job's skill the same minute, in place of the old sentence |
| The owner got angry | always the same reason: his time was wasted | anger = a signal: name the broken rule, run `before`, write the line |

## ⚙️ How it works: a garden of skills

*The long, easy version with all the players: [Chapter 1, The Garden](chapters/1-THE-GARDEN.md).*

- **Skills** are small pages Claude reads before a job (`~/.claude/skills/<name>/SKILL.md`). Each says how YOU want that job done.
- **A skill tree:** a short trunk and small branches; open only the branch you need. Each rule has one home; other pages point to it.
- **The garden:** all your trees together. A **gardener** (Claude, guided by `grow-the-skill-tree`) plants each new lesson the moment it is learned and moves old text into `archive/` instead of deleting it.
- **The intercom:** a search over your skills and every old chat, so any chat finds what another chat learned. Here it is `hooks/slopbuster.py`: Python standard library only, a local SQLite index, about a second, nothing leaves your computer.
- **The slop-stop shop:** one page, `slop-stop`, with the faults you reported and the cure that worked. *"Your one-stop slop-stop shop to go to before, when things were not so slopilicious."*

## 🛠️ Install

1. Paste [SLOPBUSTER-PROMPT.md](SLOPBUSTER-PROMPT.md) into Claude Code. It writes the skills and the hook for you.
2. Or by hand: copy `hooks/slopbuster.py` somewhere, run `python slopbuster.py --index` once, and add it to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [ { "type": "command", "command": "python /full/path/to/slopbuster.py" } ] }
    ]
  }
}
```

Test: `echo {"prompt":"the login is broken again, you fixed it before"} | python slopbuster.py`

## 💡 Quick tips that made our Claude better

1. **Say "before".** One word, and Claude searches before it invents.
2. **Ask back, don't guess:** if Claude can't find it, it asks you one question: "which project, about when?" Your memory plus its files beat either alone.
3. **The fix is usually the prompt done right.** Read the exact words the other AI got before building anything.
4. **One finished thing to review, not twenty pieces.**
5. **Every correction into a skill, the same minute.** A chat is forgotten; a skill is read every time. [Prompt 7](prompts/7-AUTO-SAVE.md) makes Claude do it by itself.

## 📜 License
MIT. Free to use, change and share. Made to help people.
