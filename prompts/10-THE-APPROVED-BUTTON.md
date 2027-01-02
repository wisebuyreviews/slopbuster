# ⚠️ Prompt 10: WARNING, your "I like it" can turn into slop

> *"Sometimes I press I LOVE THIS and really in my mind say: it's fine, it passes."*

> **Garbage in, garbage out. Slop in, slop out.**
> You can't fix slop afterwards. That is lipstick on a pig. Fix what goes **in**.

**In one line:** if your AI saves rules by itself, it also learns from every button and every example. It writes down things you never said, puts them on top of each other, and slowly drifts away from you.

**Read this before you switch on [auto-save](7-AUTO-SAVE.md).**

## 🔁 The loop
1. You approve something. One click.
2. The AI thinks: "Loved! I must copy this." It saves the year, the color, the place, the number.
3. Next time it mixes that into new work.
4. Something looks a little off. You correct it.
5. The AI adds **one more** rule on top. The old one stays.
6. Now two rules fight. Go back to step 4.

The more you review, the worse it gets. You are not doing anything wrong. You gave one clear sentence. The AI wrote three.

## 🙈 What happened to us (true)

| We said or clicked | Our Claude saved | What came out |
|---|---|---|
| "That dress is too buttoned up, in the 1950s they had beautiful dresses" | "1950s film star" | Poems from the 1800s were filmed in 1964 and 2025 |
| "The water should move" | a water recipe, sent along with every scene | Water in 132 of 348 scenes. Three of the seven poems name any |
| "Different time periods please" | "another century than the last film" | It beat the rule "the poem's own time" |
| A click on **"I love it"** | "copy this film's ways" | Every click became a new recipe |
| (nothing at all) | a list of loved songs, by number | A program took the **years** on that page for song numbers. 1906 was "loved" |

We liked the **neckline**. It saved the **year**.

## 🍌 Three ways it goes wrong
- **An example is not the rule.** Save what the person liked about it, not where it came from.
- **A click is not a speech.** "It passes" teaches nothing new. The recipe was followed, that is all.
- **On top is not instead.** A new rule must **replace** the old one. If both stay, the AI cannot obey you.

## 🌳 Our fix

**1. We renamed the buttons.** "I love it" became:

| Button | It means | The AI does |
|---|---|---|
| 🟢 **APPROVED** | The recipe was followed, nothing is broken | Goes on. Saves **nothing** |
| 🔴 **UNAPPROVED** | One thing in the recipe was not followed | Finds that **one** thing, fixes it at the root, does it again |
| 🔴 then 🟢 | The fix is proven | Now it is saved. It **replaces** the old rule, and everything in the line gets it |

Until you approve the repaired work, a fix is only **on trial**.

**2. Words count only for the thing they name.** "The last kiss was so natural" is about that kiss. Not about the couple, the song or the year.

**3. We looked at the finished letter, not at the rules.** Our programs glued whole rule pages behind every request to the second AI. Open what your AI **really sends** and search it for two sentences that fight. That is where we found them.

**4. We asked every old rule: who said this?**
- The human said it: stays.
- It was tested and worked: stays.
- Neither: the AI made it up. Out it goes (into an archive, never deleted).

## 😅 A mistake we made while fixing it
Claude saw a very long letter, said "too long!" and cut whole pages without reading them. Good things went out with the bad. We had to put them back.

**Long is not the problem. Ask two questions about every sentence:**
1. Does it contradict another one?
2. Does this job need it?

## 📋 Paste this into Claude Code

```
From now on, when I approve or reject your work:

1. APPROVED means the recipe was followed and nothing is broken. Save no new rule from it.
2. REJECTED means one thing in the recipe was not followed or two rules fight.
   Find that one thing, fix it at the root, leave everything else alone, do the work again.
3. A fix is ON TRIAL until I approve the repaired work. Then it REPLACES the old rule
   and goes to everything that is waiting. If I reject it again, take the fix out and
   look one step earlier.
4. If I give an example, save what I liked or disliked about it. Never save its year,
   place, number or name as a rule.
5. If I praise one thing, it counts for that one thing only.

Now go through the rules you have saved. For each one tell me who it comes from:
my own words (show me the quote), a test that worked (show me the result), or you.
Show me the ones that come from you and the pairs that contradict each other.
Do not delete anything: ask me, then move the old ones into an archive folder.
Never cut a page you have not read, and never cut only because it is long.
```

## 🎉 How to see that it works
- You approve ten things and your rule pages do not grow.
- A correction makes a page **better**, not longer.
- You can ask "why did you do that?" and it shows you **one** sentence, from you.

**Goes with:** [7. Auto-save](7-AUTO-SAVE.md) | [9. Take off the straitjackets](9-TAKE-OFF-THE-STRAITJACKETS.md) | [6. Fix at root](6-FIX-AT-ROOT.md)
