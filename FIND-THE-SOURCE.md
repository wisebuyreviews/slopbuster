# 🟢 Find the Source: a guidebook for training your AI out of slop

*For every Claude (and every other AI) that gets blamed for slop, and for the humans who use them.*

> Nobody yells at a hammer. The human brings the vision, the taste and the memory. The AI is the tool. Our job is to set up the tool so a correction given once stays given.

## 🪞 Before you get angry at slop, look in the mirror

Most people don't know any of this. They get slop, get angry at the AI, and try again with the same setup. But the slop came from somewhere: a prompt we wrote, a rule we never gave it, a memory we never set up, a check we never made. The AI is a tool, and the tool does what it is set up to do. Look in the mirror first: what did **I** give it, and what did I forget to give it? That is where the fix is.

## 💭 The problem nobody tells you: the AI has no memory of what it did last

Every new chat starts empty. The AI does not remember the cure it found yesterday, the rule you gave it an hour ago in another chat, or the great result you praised last week. Inside one long chat it forgets too: old parts get summarized and the details are gone. So it invents again, and makes the same fault again, and you say the same thing again. It is not lazy and not stupid. It simply has no past unless you give it one.

**So the memory must live outside the AI, in files that are read or run by themselves.** Two tools do that in Claude Code:

### 📘 Why skills are important
A **skill** is a page of rules and recipes for one job (songs, books, water scenes...). Claude opens it before the work. It is the AI's long-term memory: what you want, what failed, what worked, with the exact words. One job, one page, short, with a small map to the other pages. Without skills every chat starts from zero; with them every chat starts from everything you ever taught it.

### 🪝 Why hooks are important
A skill only helps if the AI **remembers to open it**, and the AI forgets that too. A **hook** is a small program Claude Code runs by itself, for example on every message you send, before the AI answers. Ours searches the old chats and skills for the words you just wrote and puts the best earlier cure in front of the AI, and names any review comment that has no lesson yet. The AI cannot skip it. **Skills are the memory; hooks make sure the memory is used.** Keep the hook for reminding, not for forbidding.

## ⚖️ The first law

**Find the source. Fix the source. That fixes all future output.**

Repairing the one bad result is the extra. Before any repair, answer one question in one line:

**WHERE DID IT COME FROM?**

| Source | Where to fix it |
|---|---|
| Another model's words (the AI that writes your image, video or text prompts) | its **skill book**: the rules that travel with every call to it (see below) |
| Your own program or recipe | the program every job passes through, not the one result |
| **Your own rule** (a cure you wrote earlier) | the rule itself: a cure can be the next slop |
| The input you chose (a recording, a take, a source text) | the step where it is chosen: decide first what matters most there |
| Two rules that fight each other | the older one goes, the newest word stays |

## 🎥 Five real cases (music films made with AI)

1. **Water stood frozen behind the singers.** We blamed the video model. Wrong: the same model made a waterfall pour in an earlier film. The source was **bad prompts**: the other AI that writes our scenes painted calm, far, small water, never named the water moving, and added "the camera stands perfectly still". Fix at the source: the winning water words from the good films now go into every prompt that AI gets.
2. **"Sing together" lines were sung by her alone.** The filming was fine. The source was **the take we chose**: nobody measured if both voices are heard on those lines. Fix: when we choose a recording, we now listen first for both voices, and only then for the small things.
3. **Every dance looked the same.** The source was **our own cure**. To stop dancers sinking to the floor we had pasted one fixed text onto every dance scene. It stopped the sinking and killed all variety. Fix: each dance gets its own words again.
4. **He kissed her chin.** We had the rule "kiss on the lips" written down, but only in our notes. The AI writing the scenes never saw it. Fix: the rule went into that AI's skill book.
5. **Old faults came back in four films in a row.** First we built one big check that stopped every film with a known fault. **That was a bandaid, and it made things worse:** the rules piled up, fought each other, and good films were held back. What helped was going to the sentence that caused each fault and correcting that. The story: [The case of the gray men](THE-CASE-OF-THE-GRAY-MEN.md).

## 👥 Two forgetful AIs are worse than one

Neither AI remembers between calls. So **memory must live in files that run by themselves**:

- **Claude:** skills (one page per job), and hooks that run with every message.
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

## 🌹 Keep the words that cured something

When something was wrong and new words made it right, keep **those exact words** in the place of the bad ones. And when you rewrite a page, take them along. We once lost "her eyes stay open, bright and shining" in a clean-up, and the next film had singers with closed eyes.

## 🌱 Every human comment grows the skill tree

A comment from the human about something wrong is a lesson. The tree gets better, not bigger, in one of three ways:

1. fix the **skill page** whose rule caused it,
2. fix the **workflow or program** every job passes through,
3. find the **source where the bad prompt came in** and fix it there.

Each time one sentence goes out and a better one takes its place. Praise, jokes and questions change nothing.

## 🤝 Rules that keep the tool honest

- "On trial" until the human has seen a new result. "Proven" when they approve it. Everything else is "not fixed".
- Before a new cure goes in, ask what it **breaks**. Danger sign: one fixed text pasted onto all scenes of a kind.
- Never remove the beautiful thing to dodge a fault (no water, no dance). Repair it.
- Say it plainly when something was not tested.
- Untested is never a yes.

## 📋 Paste this into Claude Code

```
From now on, for every fault I report:
1. Before any repair, write one line: WHERE DID IT COME FROM? (another model's prompt, our program, one of our own earlier rules, the input we chose, or a missing/switched-off check).
2. Fix it at that source, so all future output is fixed. Repairing this one result comes second.
3. Before adding a cure, ask what it could break; never paste one fixed text onto all items of a kind.
4. Correct the one sentence that caused it, and take off the rules and checks that were only there because of this fault. Add nothing on top.
5. If another AI writes prompts for us, add the rule to a "skill book" that is appended to every call to it.
6. When new words cured a fault, they replace the bad words on the page. When you rewrite a page, take the proven sentences along.
7. Save a real correction into the skill page of this job, with my words, the same minute. Praise, "ok" and jokes save nothing.
Say "on trial" until I have seen a new result, and "proven" when I approve it.
```

*From the makers of SLOPBUSTER. Glory to God; we hope it helps you.*
