# SLOPBUSTER: Stop Claude AI Forgetting What Great Job It Did BEFORE

*Claude Code skills + a hook that make Claude search its own past chats and reuse the fix that already worked, instead of re-inventing. Persistent memory for AI agents, prompt engineering, fewer repeated mistakes. Works with Claude Code (Anthropic) on Windows, Mac and Linux.*

**Teach your Claude to find the answer it already found.** One prompt you paste into Claude Code. In a few minutes your Claude has a "before" memory: when something breaks again, it looks up how it fixed it last time, in seconds, instead of spending hours inventing a brand-new way.

> **[Get the prompt: SLOPBUSTER-PROMPT.md](SLOPBUSTER-PROMPT.md)**: copy, paste into Claude Code, done.

> **FIVE SEPARATE PROMPTS** (paste one into Claude Code, each stands alone):
> 1. [Brain organization: the skill tree](prompts/1-BRAIN-ORGANIZATION.md)
> 2. [Local AI search over your own chats and skills](prompts/2-LOCAL-AI-SEARCH.md)
> 3. [The great "before" function](prompts/3-THE-BEFORE-FUNCTION.md)
> 4. [Prompt engineering that sticks](prompts/4-PROMPT-ENGINEERING.md)
> 5. [The source is the prompt, not a stupid AI](prompts/5-SOURCE-IS-THE-PROMPT.md)
> 6. [Fix at root, and everything that grew from it](prompts/6-FIX-AT-ROOT.md) (a full skill: [skills/fix-at-root](skills/fix-at-root/SKILL.md))

> **NEW: [FIND-THE-SOURCE.md](FIND-THE-SOURCE.md)**: a guidebook for training your AI out of slop. Find where the fault came from (another AI's prompt, your program, your own earlier rule, the input, a switched-off check) and fix it there, so all future output is fixed. With a paste-in prompt.

---

## The story (a true one)

We make music films with AI: songs, singers, painted scenes, short film clips. One day the water behind the couple in a film stood frozen like a photo.

I said: *"You had it before. I have seen the water move."*

Claude did not look. It built a tracing program. Then a water-layer program. Then a fallback for the fallback. Hours went by. I kept saying "before". It kept inventing.

When it finally searched its own old chats, the cure was there, **three days old**, in one sentence:

- name the water's motion first, in plain words ("real waves swell, roll in, break and run up the sand"),
- and leave out "the camera stands perfectly still", because those words told our own program to freeze the picture.

**It was the prompt, not a missing tool.** A word search of the old chats found it in under a second. (Measured: 1.2 seconds over 12,960 old messages; the first full read took 86 seconds, once.)

A company worth two trillion dollars builds one of the smartest AIs on earth, and nobody gave it the simplest habit every grandmother has: *"How did we fix this last time?"* So we did. LOL.

## The issues we had (so you can skip them)

| What went wrong | Why | What fixed it |
|---|---|---|
| "You had it before" was heard as small talk | nothing told Claude to search | skill `before`, plus a hook that searches by itself on every complaint |
| Hours of new programs for an old problem | inventing felt smarter than looking | first question, always: **"How did this issue get addressed before?"** |
| The cure was lost | an old skill page was trimmed, and the working fix went into an archive nobody read | never prune a cure with proof; the search reads the archives too |
| Half the cure came back, half didn't | the fix was written down once but not placed in the program that writes the prompts | a fix lives where every job passes (the prompt-writing code), not only in a note |
| Other AIs did odd things | they take words literally: "perfectly still" froze water, "coastal" painted a sea, "no sea" painted a sea, "family" added a child, "walk towards the viewer" walked out of the picture, "bow" made a theatre bow | skill `prompt-rewrite`: suspect the words first, rewrite in the model's language, test one |
| Rigid word lists didn't fit new cases | every scene is different | a prompt council (another model as prompt expert + engineer), fed with every earlier cure, writes three new prompts; Claude redraws with them by itself, looks, and keeps the one that is right |
| The same fault came back after "fixed" | "fixed" was said without proof | "fixed" only when: cause found, test proves it, a check stops it coming back, the line is in the skill |
| The owner repeated himself | the lesson stayed in the chat | every rule and correction goes into the job's skill the same minute |
| The owner got angry | always the same reason: his time was wasted | anger = a signal: name the broken rule, run `before`, write the line |

## How it works: a garden of skills

- **Skills** are small pages Claude reads before a job (`~/.claude/skills/<name>/SKILL.md`). Each says how YOU want that job done.
- **A skill tree:** a short trunk and small branches; open only the branch you need. Each rule has one home; other pages point to it.
- **The garden:** all your trees together. A **gardener** (Claude, guided by `grow-the-skill-tree`) plants each new lesson the moment it is learned and moves old text into `archive/` instead of deleting it.
- **The intercom:** a search over your skills and every old chat, so any chat finds what another chat learned. Here it is `hooks/slopbuster.py`: Python standard library only, a local SQLite index, about a second, nothing leaves your computer.
- **The slop-stop shop:** one page, `slop-stop`, with every fault you ever reported and the cure that worked. *"Your one-stop slop-stop shop to go to before, when things were not so slopilicious."*

## Install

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

## Quick tips that made our Claude better

1. **Say "before".** One word, and Claude searches before it invents.
2. **Ask back, don't guess:** if Claude can't find it, it asks you one question: "which project, about when?" Your memory plus its files beat either alone.
3. **The fix is usually the prompt done right.** Read the exact words the other AI got before building anything.
4. **One finished thing to review, not twenty pieces.**
5. **Every correction into a skill, the same minute.** A chat is forgotten; a skill is read every time.

## License
MIT. Free to use, change and share. Made to help people.
