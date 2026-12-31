# Prompt 5: The source is the prompt, not a stupid AI

**In one line:** ask where the mistake came from before you repair it.

**Why:** people get slop, get angry at the AI, and try again with the same setup. But slop comes from somewhere: a prompt we wrote, a rule we never gave, a memory we never set up, a check we never made. Nobody yells at a hammer. Look in the mirror, find the source, fix it there, and all future output is fixed. Full guidebook: [FIND-THE-SOURCE.md](../FIND-THE-SOURCE.md).

## Paste this into Claude Code
```
From now on, for every fault I report:
1. Before any repair, write one line: WHERE DID IT COME FROM? Choose: another model's prompt, our own program, one of our own earlier rules or cures, the input we chose (a recording, a source text), or a missing/switched-off check. "The AI is stupid" is never an answer.
2. Fix it at that source, so all future output is fixed. Repairing this one result comes second.
3. Turn the fault into an automatic check that runs on every build and stops it; a check that cannot run is shown as open, never as passed.
4. Every comment I give is a lesson: it grows a skill (fix the skill page whose rule caused it, fix the workflow every job passes, or fix the place the bad prompt came in). Write it with my words and the date.
5. Say "fixed" only when the source is fixed, a test proves it, a check stops it coming back, and the line is in the skill.
```

## How it works
Water on the floor? You can mop, or you can close the tap. Claude looks for the tap first, and mops after that.

## The logic behind it
- **Repair one result, and you repair it again tomorrow.** Repair the source, and every next result is right.
- **Blame finds nobody and fixes nothing.** "The AI is stupid" cannot be repaired. "This rule was missing" can.
- **A check never gets tired.** People and AIs forget; a small test that runs every time does not.

## You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "Why does this keep happening?" | You mopped. Find the tap. |
| "Slop!" | One rule was broken. Name it. |
| "Is it fixed?" | Is the source fixed, and what proves it? |

## Check that it works
Report one mistake. The first thing Claude writes should be where it came from.
