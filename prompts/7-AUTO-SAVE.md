# 🟢 Prompt 7: Auto-save (say it once, never again)

> ⚠️ **Read [Prompt 10: the APPROVED button](10-THE-APPROVED-BUTTON.md) too.** Our first version of this page saved praise as well. It filled our Claude with rules nobody had asked for. This is the corrected one.

**In one line:** you correct Claude once, and every future chat already knows.

**Why:** a chat is like a talk on the phone. When you hang up, it is gone. Tomorrow a new Claude picks up, and you explain everything again. Auto-save makes Claude write the lesson down **while you are still talking**, and tell you in one line what it wrote.

## 📋 Paste this into Claude Code
```
From now on, save what you learn from me by yourself. I should never have to say "remember this".

1. LISTEN for these in every message I send:
   - a rule ("always", "never", "from now on")
   - a correction ("no", "not like that", "I told you")
   - a wish ("I would like", "maybe add")
   Praise counts only for the one thing I name. "Ok", "approved", "love it", jokes and questions save nothing.
2. SAVE IT AT ONCE, before you go on with the work. Do not wait for the end of the chat.
3. PUT IT WHERE IT WILL BE READ: in the skill page of that job (~/.claude/skills/<job>/SKILL.md). A rule for every job goes into my global CLAUDE.md (~/.claude/CLAUDE.md), as one short line. No page for this job yet? Make one, starting like this, or it will never be opened:
   ---
   name: short-name
   description: what it is for, and the words I use when I need it
   ---
4. WRITE IT LIKE THIS: my own words, the date, why it matters (only if I said why; never make up a reason), what to do next time.
5. REPLACE, do not pile up: search for an older line that says the opposite and take it out. The newest word wins. Things already made stay as they are; ask me once if you should change them too.
6. SAY HOW SURE IT IS: "owner loved it", "looked at and good", or "not tested yet".
7. TELL ME, at the end of every answer where you made, changed or saved something:
   Saved: what, and in which file
   Skill: which page you opened first
   If nothing was saved, say "nothing new". Never write "Saved" before the file is really written.
8. NEVER SAVE passwords, keys, bank or health details, or other people's private things. If I give you a password, tell me you did not write it down.
9. ONLY FOR TODAY is not a rule: "not now", "maybe tomorrow", "just this once" are not saved. If you are not sure whether something is a lasting rule or only for today, ask me in one short question.

Start now: show me the exact lines you want to add to CLAUDE.md so that every new chat does this too (two or three short lines), and put the full list above into a skill called "auto-save". Add both after my yes.
The next time I give you a rule, show me the file with the rule in it.
```

## ⚙️ How it works
1. You talk the way you always do.
2. Claude hears a rule, a correction or a wish.
3. It writes that into the page for that job.
4. It ends its answer with `Saved: ...`, so you can see it happened.
5. The next chat opens that page **before** it starts working.

**A small example**

> **You:** The titles are too small, my mother can't read them.
> **Claude:** Made them bigger, they now fill a third of the picture.
> Saved: "titles big enough for my mother to read", in `skills/video-titles/SKILL.md`
> Skill: `video-titles`

Next month, in a new chat, the titles are big from the start.

## 🧠 The logic behind it
- **Claude does not learn from your chats by itself.** The only thing a new chat has is what it can read. So learning = writing it down where it gets read.
- **At once, not later.** Long chats get shortened, and small things fall out first. A lesson saved the same minute cannot get lost.
- **Your own words.** "Fonts were adjusted" helps nobody. "My mother can't read them" tells the next Claude *why*, so it gets the next case right too.
- **Praise counts only for the thing it names.** "The last kiss was so natural" is about that kiss, not about the couple, the song or the year. A plain "I love it" says: the recipe was right, keep it as it is.
- **One line you can see.** Without `Saved:` you never know if it happened, and you keep repeating yourself to be safe.
- **Old lines go out.** Two rules that say the opposite are worse than none.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "I told you this already" | It was not saved, or not read. Find out which, and fix that too. |
| "From now on ..." | A lasting rule. Save it before anything else. |
| "Nice, love it" | The recipe was right. Change nothing, add nothing. |
| "Not now" | Only for today. Do not make it a rule. |
| "Thanks for saving that" | The `Saved:` line gives them peace. Keep it, and keep it true. |

## ✅ Check that it works
Open a **new** chat, ask for the same kind of job, and say nothing about your rule. Did Claude follow it? Then it works. If not, ask: "Which page did you open first?"
