# Prompt 2: Local AI search over your own chats and skills

**Why:** the answer to most problems is already in your old chats and skill pages. Without a search the AI either re-reads everything (slow, expensive) or invents a new answer (slop). A small local search finds the old answer in a fraction of a second, on your own PC, private.

What we run: a little always-on service on the PC (words + a tiny meaning model, about 84 MB) over every old chat, skill page and archive. One question, about 0.1 seconds, returns the best few places. The AI then opens ONE page. The found line is a finger pointing, not the truth.

## Paste this into Claude Code
```
Build me a private local search over my own Claude Code history and skills, on this PC only, no internet:
1. Index: every chat transcript (~/.claude/projects/**/*.jsonl, my messages and your answers), every skill page (~/.claude/skills/**), including archive folders, and my notes folder.
2. Words first: SQLite FTS5 (Python standard library). Add a small sentence-embedding model only if words miss too often.
3. Run it as a small always-awake web service on 127.0.0.1 with GET /find?q=... returning the best 6 places: file, date, the matching lines.
4. Re-index new messages by itself every few minutes.
5. Write a one-line rule into my global CLAUDE.md: before opening several files or old chats to find a rule, decision or old message, call /find first, then open the ONE page it names.
6. Test it on 10 questions I really asked before, and tell me how many it found on the first try. Measure the time.
Keep it stdlib where possible; tell me plainly what you did not test.
```
