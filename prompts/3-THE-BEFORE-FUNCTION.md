# 🟢 Prompt 3: The great "before" function

**In one line:** the word "before" makes Claude look first and invent last.

**Why:** when something breaks again, the AI's habit is to invent a brand-new fix. We lost hours that way: the cure was three days old, in one sentence, in an old chat. The simplest habit every grandmother has: "How did we fix this last time?" Our owner's verdict on the first test: "10 to 100 times whatever you were doing before."

## 📋 Paste this into Claude Code
```
Make a skill called "before" and a hook that uses it:
1. The word "before" (also "you had it before", "it worked before", "remember when", and any complaint like "again", "still", "slop") means: go into the old chat or skill where it was RIGHT, find exactly what was done, and do that again. Never invent a new way first.
2. For EVERY fault, even without that word, the first question is: "How did this issue get addressed before?" Only when the honest answer is "never" may something new be made.
3. Search both halves: what was LOVED before (repeat that craft) and what went WRONG before (never again).
4. Make a UserPromptSubmit hook (a small script in settings.json) that runs on every message I send: when my message sounds like a complaint, it searches old chats, skills and archives (use my local search if I have one) and prints the best earlier places above your answer, so you cannot skip it.
5. After the fix works, write the cure into the job's skill the same minute, so the next "before" finds it.
6. Never prune a cure that has proof; the search must read the archives too.
Test it: give me one old problem, and show me that the hook finds the old cure by itself.
```

## ⚙️ How it works
You say "it worked before". Claude goes back to the chat where it worked, copies what was done there, and does that again.

## 🧠 The logic behind it
- **A cure that worked once is worth more than a clever new idea.** It has proof.
- **An AI likes to build.** Nobody tells it that the answer already exists, so it makes a new one. This prompt turns the order around.
- **A complaint is a search order.** "Still broken" means there was an earlier try. Look at it.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "You had it before" | It is in an old chat. Go and get it. |
| "Again?!" | The last fix did not hold. Find out why. |
| "Just like last time" | The same way, not a better way. |

## ✅ Check that it works
Complain about something you fixed weeks ago. The old cure should show up before Claude starts to build.
