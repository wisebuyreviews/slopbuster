# Prompt 1: Give your AI a brain organization (the skill tree)

**Why:** an AI starts every chat empty. If your rules live only in old chats, it forgets them. If they live in one giant notes file, it reads too much and finds too little. Give it a tree: a small trunk, one branch per job, every rule in exactly one place.

## Paste this into Claude Code
```
Organize your memory of my work as a skill tree, so every chat starts from everything I taught you:
1. One skill per job (for example: songs, books, website). Each skill is a folder in ~/.claude/skills/<name>/SKILL.md with a clear description of WHEN to open it, using the words I really use.
2. Each skill page is short: a trunk under about 500 words with the order of work, and small branch pages (one topic each) for details. Open only the branch you need.
3. One rule, one home. Never copy a rule into three pages; point to its home instead.
4. Every page ends with a small map: which skill it grows from, and which pages are its neighbours.
5. A short index file (one line per memory) that is loaded every chat, so you know which page to open.
6. When I give a rule, correction, wish or praise: write it into the job's skill the same minute, with my own words and the date. Never leave a lesson only in the chat.
7. When a page grows too long, prune it into branches, but never delete a cure that has proof; move it to an archive folder that is still searched.
8. Before any job: open the job's skill first, then work from it, not from old chats.
Show me the tree you made: the skills, their descriptions, and the map.
```
