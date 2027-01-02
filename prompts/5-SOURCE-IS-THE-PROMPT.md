# 🟢 Prompt 5: The source is the prompt, not a stupid AI

**In one line:** ask where the mistake came from before you repair it.

**Why:** people get slop, get angry at the AI, and try again with the same setup. But slop comes from somewhere: a prompt we wrote, a rule we never gave, a memory we never set up, a check we never made. Nobody yells at a hammer. Look in the mirror, find the source, fix it there, and all future output is fixed. Full guidebook: [FIND-THE-SOURCE.md](../FIND-THE-SOURCE.md).

## 📋 Paste this into Claude Code
```
From now on, for every fault I report:
1. Before any repair, write one line: WHERE DID IT COME FROM? Choose: another model's prompt, our own program, one of our own earlier rules or cures, the input we chose (a recording, a source text), or a missing/switched-off check. "The AI is stupid" is never an answer.
2. Fix it at that source, so all future output is fixed. Repairing this one result comes second.
3. Correct the one sentence or setting that caused it. Put no new rule and no new check on top of it, and take off old ones that were only there because of this fault.
4. A comment about something wrong makes a page better, not longer: the new sentence replaces the old one, with my words and the date.
5. Say "on trial" until I have seen a new result made with the corrected sentence. Say "proven" when I approve it.
```

## ⚙️ How it works
Water on the floor? You can mop, or you can close the tap. Claude looks for the tap first, and mops after that.

## 🧠 The logic behind it
- **Repair one result, and you repair it again tomorrow.** Repair the source, and every next result is right.
- **Blame finds nobody and fixes nothing.** "The AI is stupid" cannot be repaired. "This rule was missing" can.
- **A stack of checks is a stack of bandaids.** A healed source needs no guard. Look at the work itself.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "Why does this keep happening?" | You mopped. Find the tap. |
| "Slop!" | One rule was broken. Name it. |
| "Is it fixed?" | Is the source fixed, and what proves it? |

## ✅ Check that it works
Report one mistake. The first thing Claude writes should be where it came from.
