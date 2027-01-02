# 📘 Prompt 2: Local AI search over your own chats and skills

**In one line:** a search box for Claude over everything you two ever said, on your own computer.

**Why:** the answer to most problems is already in your old chats and skill pages. Without a search the AI either re-reads everything (slow, expensive) or invents a new answer (slop). A small local search finds the old answer in a fraction of a second, on your own PC, private.

What we run: a little always-on service on the PC (words + a tiny meaning model, about 84 MB) over every old chat, skill page and archive. One question, about 0.1 seconds, returns the best few places. The AI then opens ONE page. The found line is a finger pointing, not the truth.

## 📋 Paste this into Claude Code
```
Build me a private local search over my own Claude Code history and skills, on this PC only, no internet:
1. Index: every chat transcript (~/.claude/projects/**/*.jsonl, my messages and your answers), every skill page (~/.claude/skills/**), including archive folders, and my notes folder. Leave out private papers (money, health, family, passwords); ask me which folders those are.
2. Words first: SQLite FTS5 (Python standard library). Add a small sentence-embedding model only if words miss too often.
3. Run it as a small always-awake web service on 127.0.0.1 with GET /find?q=... returning the best 6 places: file, date, the matching lines.
4. Re-index new messages by itself every few minutes.
5. Write a one-line rule into my global CLAUDE.md: before opening several files or old chats to find a rule, decision or old message, call /find first, then open the ONE page it names.
6. Test it on 10 questions I really asked before, and tell me how many it found on the first try. Measure the time.
Keep it stdlib where possible; tell me plainly what you did not test.
```

## ⚙️ How it works
Like the index at the back of a book. Claude asks one question, gets a few places back, and opens **one** page instead of reading the whole shelf.

## 🧠 The logic behind it
- **You remember that it was said; the search remembers where.** Together you find it in seconds.
- **The found line is a finger, not the truth.** It can be old. So Claude opens the page and reads around it.
- **The search stays on your PC** and needs no internet. But the lines Claude reads go to Claude's company, like everything you type in the chat. So leave private papers out of the index.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "We talked about this" | Search first, then answer. Do not guess. |
| "Some weeks ago, about the garden" | Those are the search words and the date. |
| "Don't read everything again" | One question, one page. |

## ✅ Check that it works
Ask about something you two decided long ago. Claude should name the file and the date.
