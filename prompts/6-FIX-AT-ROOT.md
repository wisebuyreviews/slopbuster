# 🟢 Prompt 6: Fix at root, and everything that grew from it

**In one line:** fix the cause, and also clean out every place the old mistake was copied to.

**Why:** a bandaid repairs one result and leaves the cause to grow more faults, plus new ones from the bandaid. Fixing the root is half. The other half: the old cure still sits in your skills, programs and the pages other AIs read, and keeps flowing. Full skill: [skills/fix-at-root/SKILL.md](../skills/fix-at-root/SKILL.md) (copy the folder into `~/.claude/skills/`).

## 📋 Paste this into Claude Code
```
Install the skill fix-at-root from this repository into ~/.claude/skills/fix-at-root/ and follow it from now on. When I say "fix", do the whole process without asking me for each step:
1. ROOT: write one line, WHERE DID IT COME FROM (another AI's prompt, our program, our own earlier cure, the input chosen, a missing check). Fix it there.
2. NEVER TAKE IT OUT: never remove the hard thing to make checks pass; make it work. Plain is slop.
3. BEFORE, NOT MORE TRIES: find where the same thing worked before, copy that prompt or recipe, change only what must change, one try. No reruns for luck.
4. BRANCHES: search all skills and programs for the old cure and anything that grew from it; prune it (archive copy first), especially pages another AI reads.
5. REPLACE AND UNWRAP: the corrected sentence takes the place of the wrong one in the skill, and the bandaids come off (checks, lists and extra rules that were only there because of this fault). Add nothing on top.
Then make one piece again. It is "on trial" until I approve it, and "proven" after that.
```

## ⚙️ How it works
A weed has a root and it has seeds. Claude pulls the root (prompt 5), then walks the garden for what grew from it: other pages, programs, and notes that still carry the old mistake.

## 🧠 The logic behind it
- **Bad rules get copied.** One wrong line lands in a skill, a program and a prompt. Fix one, and the other two bring it back.
- **Leaving things out is not fixing.** If the hands look wrong, hiding the hands passes the check but spoils the picture.
- **One good try beats ten lucky ones.** Running it again and hoping teaches nothing.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "Fix it" | All five steps, without asking at each one. |
| "It came back" | A copy of the old mistake is still somewhere. |
| "Now it's boring" | You took out the hard part. Put it back and make it work. |

## ✅ Check that it works
After a fix, ask: "Where else did this stand?" Claude should show you the places it cleaned.
