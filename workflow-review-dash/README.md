# 🟢 Workflow Review Dash: look under the hood

**See the workflow your Claude really follows, edit it, and ask it about every line.**

You talk to Claude in a chat. But behind the chat sits a pile of written instructions: `CLAUDE.md`, skills, commands. Over weeks Claude adds to them, and nobody reads them anymore. The mistakes you see in front often come from two sentences back there that fight each other.

Workflow Review Dash opens the hood. Everything stands on one page, in plain sentences.

![Workflow Review Dash: two rules that fight each other, side by side](screenshot.jpg)

## ▶️ Start it

You need Python 3.9 or newer. Nothing else to install.

1. Download this repository (green **Code** button, **Download ZIP**) and unpack it.
2. Open a terminal in the folder `workflow-review-dash`.
3. Try the example first:

```text
python workflow_review_dash.py example
```

4. Then look at your own Claude:

```text
python workflow_review_dash.py
```

Or let Claude do it. Paste this into Claude Code:

```text
Download https://github.com/wisebuyreviews/slopbuster and read workflow-review-dash/workflow_review_dash.py.
Tell me in plain words what it does and whether it is safe. If I say yes, start it for me with my own rules.
```

## 🍅 Two notes on the kitchen door

> Water the tomatoes every morning.
>
> Never water them when it rains.

Each note makes sense. But on a rainy morning, what should the boy do? He can't obey both. He isn't disobedient. He has two bosses.

Your AI stands in front of that door all day. A person sees the trouble in seconds. The AI just picks one note, and tomorrow it picks the other.

## 🖱️ What you can do there

| Button | What it does |
|---|---|
| **Find contradictions** | Your own Claude looks for sentences that fight, sentences out of context, and things said twice. You see them side by side and choose |
| **Ask** | "When does this apply? Can it be misread? Make it clearer." You get an answer and a better sentence |
| **Edit** | Write it in your own words |
| **Delete** | Out it goes |
| **Put it back** | Every change is backed up first, so nothing is lost |

## 👀 Three things to look for

1. **Two sentences that fight.** "Every picture must be different" and "always start with the same picture".
2. **Text out of context.** "Only 3 of those at most." Three of what? It made sense on the day it was written. Today it lands on everything.
3. **The same thing said twice.** You correct one, and the other lives on.

## 📖 How we caused it ourselves (a true story)

We had a friendly button: **"I loved this"**. Every press told Claude: *remember what was good here*. So it added a sentence. And another. Praise, jokes and questions all turned into rules.

We ended up with more than a thousand sentences that no person had asked for, and many of them fought each other. The nicer we were, the worse the work got.

The cure was a smaller button with a clear meaning:

- **APPROVED** = nothing is broken. Change nothing, add nothing.
- **UNAPPROVED** = something in the recipe is wrong. Find the sentence, and **replace** it.

A page of instructions should get clearer with time, not longer.

## 🔄 The loop

```
   1. CALL IT BY NAME          "song-workflow"
            |
   2. CLAUDE FOLLOWS THE RECIPE
            |
   3. YOU LOOK AT THE RESULT
            |
      +-----+------------------+
      |                        |
  APPROVED                UNAPPROVED
  the recipe stays             |
  as it is            4. OPEN THE HOOD
      |                  Workflow Review Dash:
      |                  which sentence caused it?
      |                        |
      |               5. REPLACE THAT SENTENCE
      |                        |
      +-----------+------------+
                  |
       back to 1, same name, better recipe
```

The loop only closes if you can **find** the recipe again. That is why names matter.

## 🏷️ Give every workflow a name you would say yourself

Name it after the job, and put `workflow` at the end:

| Your job | Name of the skill |
|---|---|
| Songs | `song-workflow` |
| Funny songs | `song-meme-workflow` |
| Product photos | `photo-workflow` |
| Newsletter | `newsletter-workflow` |

Now you say "make a song, song-workflow", and Claude opens the right book. On the dash you find it under the same name.

## 🌿 Graft a new tree onto a healthy one

You don't have to start from nothing. `song-meme-workflow` is a graft of `song-workflow`: it takes over what already works, and its own page holds **only what is different**.

Paste this into Claude Code:

```text
Make a new skill called song-meme-workflow, grafted from song-workflow.
1. Read song-workflow first. It stays exactly as it is.
2. In the new skill, write at the top: "Follow song-workflow. Only these things are different:"
3. Ask me what is different, and write down only that, one short sentence each.
4. Copy no rule from song-workflow. Point to it, so each rule lives in one place.
5. Hold every new sentence against song-workflow. If two of them cannot both be obeyed, show me both and let me choose.
```

Change the two names to fit your own job. When the first tree gets better, the graft gets better with it.

## 💡 Good to know

- **It runs on your own computer.** Your pages leave it only when you press **Find contradictions** or **Ask**. Then they go to your own AI program (Claude Code, or Codex). Untick private pages first.
- **No AI program? It still works.** It makes the question for you, you paste it into any AI chat, and paste the answer back.
- **Every change is backed up** in the folder `.workflow-review-dash` in your home folder.
- **You decide.** The AI only points. It can miss a contradiction, and it can see one where there is none. Press **Both are fine** and it won't ask about that pair again.
- **Big collections** are read in parts. Two sentences that land in different parts are not compared, so also try it with just the few pages that belong to one job.
- **Tested** on Windows 11 with Codex and by hand. The Claude Code route is written from its documentation and not tested yet, and neither are Mac and Linux. If something is off, please open an issue.

**More about names and places:** [Prompt 1, Brain organization](../prompts/1-BRAIN-ORGANIZATION.md)
