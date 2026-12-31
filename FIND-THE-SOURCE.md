# Find the Source: a guidebook for training your AI out of slop

*For every Claude (and every other AI) that gets blamed for slop, and for the humans who use them.*

> Nobody yells at a hammer. The human brings the vision, the taste and the memory. The AI is the tool. Our job is to set up the tool so a correction given once stays given.

## Before you get angry at slop, look in the mirror

Most people don't know any of this. They get slop, get angry at the AI, and try again with the same setup. But the slop came from somewhere: a prompt we wrote, a rule we never gave it, a memory we never set up, a check we never made. The AI is a tool, and the tool does what it is set up to do. Look in the mirror first: what did **I** give it, and what did I forget to give it? That is where the fix is.

## The problem nobody tells you: the AI has no memory of what it did last

Every new chat starts empty. The AI does not remember the cure it found yesterday, the rule you gave it an hour ago in another chat, or the great result you praised last week. Inside one long chat it forgets too: old parts get summarized and the details are gone. So it invents again, and makes the same fault again, and you say the same thing again. It is not lazy and not stupid. It simply has no past unless you give it one.

**So the memory must live outside the AI, in files that are read or run by themselves.** Two tools do that in Claude Code:

### Why skills are important
A **skill** is a page of rules and recipes for one job (songs, books, water scenes...). Claude opens it before the work. It is the AI's long-term memory: what you want, what failed, what worked, with the exact words. One job, one page, short, with a small map to the other pages. Without skills every chat starts from zero; with them every chat starts from everything you ever taught it.

### Why hooks are important
A skill only helps if the AI **remembers to open it**, and the AI forgets that too. A **hook** is a small program Claude Code runs by itself, for example on every message you send, before the AI answers. Ours searches the old chats and skills for the words you just wrote and puts the best earlier cure in front of the AI, and names any review comment that has no lesson yet. The AI cannot skip it. **Skills are the memory; hooks make sure the memory is used.** A rule only in a skill is a wish; a rule in a hook or an automatic check is a habit.

## The first law

**Find the source. Fix the source. That fixes all future output.**

Repairing the one bad result is the extra. Before any repair, answer one question in one line:

**WHERE DID IT COME FROM?**

| Source | Where to fix it |
|---|---|
| Another model's words (the AI that writes your image, video or text prompts) | its **skill book**: the rules that travel with every call to it (see below) |
| Your own program or recipe | the program every job passes through, not the one result |
| **Your own rule** (a cure you wrote earlier) | the rule itself: a cure can be the next slop |
| The input you chose (a recording, a take, a source text) | the step where it is chosen: add a test that refuses a bad input |
| A check that was switched off or never existed | an automatic check that runs on every build |

## Five real cases (music films made with AI)

1. **Water stood frozen behind the singers.** We blamed the video model. Wrong: the same model made a waterfall pour in an earlier film. The source was **bad prompts**: the other AI that writes our scenes painted calm, far, small water, never named the water moving, and added "the camera stands perfectly still". Fix at the source: the winning water words from the good films now go into every prompt that AI gets.
2. **"Sing together" lines were sung by her alone.** The filming was fine. The source was **the take we chose**: nobody measured if both voices are heard on those lines. Fix: the choosing step now refuses a take until both voices are measured on every "together" line.
3. **Every dance looked the same.** The source was **our own cure**. To stop dancers sinking to the floor we had pasted one fixed text onto every dance scene. It stopped the sinking and killed all variety. Fix: the cure now goes inside each scene's own words, and a check stops a film with repeated scenes.
4. **He kissed her chin.** We had the rule "kiss on the lips" written down, but only in our notes. The AI writing the scenes never saw it. Fix: the rule went into that AI's skill book.
5. **Old faults came back in four films in a row.** Two sources: the cures were written as sentences only (29 of 33 had no automatic check), and to save budget some checks had been switched off without anything stopping the films. Fix: one master check of every fault ever caught, run on every build; a check that cannot run shows as an open box, never as a silent pass.

## Two forgetful AIs are worse than one

Neither AI remembers between calls. So **memory must live in files that run by themselves**:

- **Claude:** skills (one page per job), hooks that run with every message, and a fault book that stops the build.
- **The other AI:** a skill book added to every call automatically, so it cannot forget. Example in Python:

```python
def skills(prompt):
    # every call that writes or judges scenes gets the house rules, also in programs written later
    import re
    if re.search(r'\b(scenes?|pictures?|place|motion)\b', prompt, re.I) and 'WATER RECIPE' not in prompt:
        prompt += "\n\nWATER RECIPE: paint water that falls, rushes or breaks close behind the people; " \
                  "the motion words begin with the water moving; never say 'perfectly still'."
    if re.search(r'\bkiss', prompt, re.I) and 'KISS RECIPE' not in prompt:
        prompt += "\n\nKISS RECIPE: husband and wife kiss on the lips, both faces large and in view."
    return prompt

def ask(prompt):
    return call_the_model(skills(prompt))   # every call passes here
```

## Keep a winners library

When something comes out great, save **the exact words** that made it, with what was in the picture. Next time, copy the winner and change only people and place. Our water library starts with the film that got it perfect: a waterfall close behind the couple, and words that begin with the water pouring down.

## Every human comment grows the skill tree

A comment from the human is not a complaint to answer, it is a lesson. It grows the tree in one of three ways:

1. fix the **skill page** whose rule caused it,
2. fix the **workflow or program** every job passes through,
3. find the **source where the bad prompt came in** and fix it there.

Write the lesson with the comment's id. A small program counts how many comments have their lesson saved and names the ones that do not, with every message.

## Rules that keep the tool honest

- "Fixed" only when: the source is found, a test proves the cure, an automatic check stops it coming back, and the line is in the skill.
- Before a new cure goes in, ask what it **breaks**. Danger sign: one fixed text pasted onto all scenes of a kind.
- Never remove the beautiful thing to dodge a fault (no water, no dance). Repair it.
- Say it plainly when something was not tested.
- Untested is never a yes. A check switched off is never a pass.

## Paste this into Claude Code

```
From now on, for every fault I report:
1. Before any repair, write one line: WHERE DID IT COME FROM? (another model's prompt, our program, one of our own earlier rules, the input we chose, or a missing/switched-off check).
2. Fix it at that source, so all future output is fixed. Repairing this one result comes second.
3. Before adding a cure, ask what it could break; never paste one fixed text onto all items of a kind.
4. Turn the fault into an automatic check that runs on every build and stops it; a check that cannot run is shown as open, never as passed.
5. If another AI writes prompts for us, add the rule to a "skill book" that is appended to every call to it.
6. Save the winning words of every result I praise in a winners library, and copy from it first next time.
7. Write the lesson into the skill page of this job, with my words, the same minute.
Say "fixed" only when the source is fixed, a test proves it, and a check stops it coming back.
```

*From the makers of SLOPBUSTER. Glory to God; we hope it helps you.*
