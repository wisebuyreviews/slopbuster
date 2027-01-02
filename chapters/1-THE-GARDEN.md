# 🟢 Chapter 1: The Garden

![A family tending a sunny garden with fruit trees](../pictures/garden.jpg)
*Look closely: pears on an apple tree. That is a graft, a good branch set on another tree. More about it below. (Picture painted by an AI.)*

**In one line:** everything you teach your Claude is a garden, and a garden gives fruit when somebody tends it.

You don't need to know anything about computers for this chapter. If you ever grew a tomato, you know it already.

> The idea comes from a small book of 1903, *As a Man Thinketh* by James Allen. He says the mind is like a garden: tend it, or weeds will grow by themselves. We tried it on an AI. It works there too.

## 🍀 The garden in one picture

```mermaid
flowchart TD
  G["THE GARDEN<br>everything you taught your Claude"] --> T1["Tree: video"]
  G --> T2["Tree: cooking"]
  G --> T3["Tree: letters"]
  T1 --> B1["Branch: titles"]
  T1 --> B2["Branch: music"]
  B1 --> F1["Fruit: big yellow titles,<br>loved in May"]
```

| In the garden | In your computer | Why it helps |
|---|---|---|
| **Garden** | the folder with all your skills | one place for everything |
| **Tree** | one kind of work ("video") | you know which tree to walk to |
| **Trunk** | the first short page of that work | read first, holds what is true for the whole tree |
| **Branch** | one step ("video-titles") | open only the one you need |
| **Fruit** | something that worked and you loved | pick it again next time |
| **Seed** | a new idea, not tried yet | mark it "not tested yet" |
| **Weed** | a wrong or old rule | pull it, or it spreads |
| **Root of a weed** | where the mistake came from | pull only the top and it grows back |
| **Compost** | the archive folder | old things go here, they are not thrown away |
| **Fence** | your private papers | they stay out of skills, and Claude opens them only when you ask |

## 🌻 The players
A garden needs more than one pair of hands, and everybody has their own job.

| Player | Who is it? | Does | Never does |
|---|---|---|---|
| **The owner** | you | decides what to plant, tastes the fruit, says yes or no | has to say the same thing twice |
| **The gardener** | Claude | plants, waters, prunes, does the work, saves what it learned | decides about your taste, your money or your name |
| **The taster** | a second AI, or a friend | looks with fresh eyes and says what is wrong | has the last word |
| **The librarian** | one skill page that knows where things are | sends you to the right tree | does the work itself |
| **The messenger** | the intercom, a small search | carries a question through the garden and brings back the page | gives orders or changes anything |

**Nobody grades their own fruit.** The one who made it is the worst judge of it. A test, a second reader, or you must look.

## 🪴 The tools
| Tool | In plain words | Get it |
|---|---|---|
| **Skill** | a page that says how *you* want a job done | [Prompt 1](../prompts/1-BRAIN-ORGANIZATION.md) |
| **Auto-save** | the watering can: every day a little, by itself | [Prompt 7](../prompts/7-AUTO-SAVE.md) |
| **Intercom** | ask the whole garden one question | [Prompt 2](../prompts/2-LOCAL-AI-SEARCH.md) |
| **"Before"** | go and pick from the tree that already bore fruit | [Prompt 3](../prompts/3-THE-BEFORE-FUNCTION.md) |
| **Fix at root** | the weed puller | [Prompt 6](../prompts/6-FIX-AT-ROOT.md) |
| **Skill book** | the garden notes a second AI gets with every question | [Prompt 8](../prompts/8-TWO-AIS-ONE-TEAM.md) |

A skill is what you **like**. A tool is what **makes** it. Best of all is a liking built into the tool, because then nobody can forget it.

## 🌸 The intercom
Think of a big house with a button on the wall. You press it and ask: *"Where did we write down the size of the titles?"* A moment later you hear: *"Tree video, branch titles, third line."*

1. It searches your skill pages and your old chats, on your own computer.
2. It gives back a **place**, not the final answer.
3. Claude walks there, opens **one** page, and reads it.

**The logic:** without an intercom, Claude either walks through the whole garden every time (slow and costly), or guesses (slop). With it, any chat can find what another chat learned.

It only points. The page is the truth.

**Good to know:** the search runs on your own computer, but what Claude *reads* goes to Claude's company, like everything you type in the chat. So leave private papers out of the search.

## 🍃 What gardeners do
| Move | What it means | Example |
|---|---|---|
| **Plant** | make a new skill | you start a newsletter: plant `sunday-letter` |
| **Water** | save every small lesson | "titles bigger" goes onto the page at once |
| **Prune** | take out what is old or doubled | two rules about titles become one |
| **Weed** | find the root of a mistake and pull it | one wrong word sat in three pages |
| **Graft** | set a good branch on another tree, unchanged | the newsletter uses the checklist of the videos |
| **Cross** | join two good things into a new one | recipe + short video = `phone-recipes` |

**Try grafting first.** Cross only when neither parent can do the job alone. One cross at a time, so you know what helped.

**At the gate** ask two questions before you plant anything: *Is it true? Is it good for people?*

## 🧠 The logic behind it
- **Claude forgets when a chat ends. The garden does not.** So the learning must live in the garden, not in the chat.
- **A picture is quicker than a manual.** "Prune this tree" says in three words what would take a page: read it, remove what is doubled, keep what works, archive the rest.
- **One home for every rule.** A tree has one trunk. Look there and you are right.
- **Small work every day beats a big clean-up once a year.** So does your real garden.
- **Everybody knows their job.** When it is clear who decides, Claude stops asking about small things and never skips the big ones.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "Plant a tree for my newsletter" | Make a new skill with its trunk page. Offer names. |
| "That's good fruit" | The recipe was right. Leave it as it is. |
| "There are weeds in here" | Old or wrong rules are left. Find them, show them, clear them. |
| "Prune it" | Make it shorter. Archive, don't destroy. |
| "Can we graft that?" | It works there. Use it here too, unchanged. |
| "Ask the garden" | Search first, then answer, and name the page. |
| "You went to the wrong tree" | The label is unclear. Mend the skill's description. |

## 🌷 Teach your Claude the garden
Paste this into Claude Code:
```
Let us use a garden as our shared picture for everything you learn from me. When we talk about skills and rules, these words mean (if I really talk about plants or cooking, they mean what they say):

- GARDEN = all my skills in ~/.claude/skills
- TREE = one kind of work; TRUNK = its first short page; BRANCH = one step of it, with its own page
- FRUIT = something that worked and that I loved; SEED = an idea not tested yet; WEED = a wrong, old or doubled rule
- COMPOST = the folder ~/.claude/compost (outside the skills folder, so old pages are not opened by mistake). Nothing I taught you is deleted without asking me; it goes there.
- FENCE = private things: passwords, money, health, family papers. Do not open them unless I ask, never write them into a skill, and never send them to another AI or website.

The players:
- I am the OWNER: I decide what is planted, how it tastes and what it is called, and I say yes before anything is sent, bought, published or deleted.
- You are the GARDENER: you do the work. Water without being asked. For planting, pruning and weeding show me the plan in two or three lines and wait for my yes.
- A TASTER (a second AI, a helper with fresh eyes, or a test) checks your work. You never grade your own fruit.
- The LIBRARIAN is one short page that lists every tree and what it is for.
- The INTERCOM is a search over my skills and old chats, if we have one. It points to a page; you open the page.

The moves:
- PLANT = make a new skill: offer me three names and wait for my choice, then write the page, with one line on where it grows from and one on what is different.
- WATER = save a lesson the moment I say it.
- PRUNE = shorten, join doubled rules, put the old text into the compost.
- WEED = find where a mistake came from, and clear every place it spread to. If I call a whole page a weed, ask once: only the page, or the wish too?
- GRAFT = let one tree use a good branch or a single rule of another, unchanged; the rule keeps its one home.
- CROSS = join two proven things into a new one; try it small, one at a time.

Now do this:
1. Walk through my skills and my CLAUDE.md and draw me the garden as it is today: trees, branches, fruit. If it is empty, ask me for three kinds of work we do and offer to plant them.
2. Show me the weeds you see and what you would do. Change nothing yet.
3. After my yes: do it, write the librarian page, and save these garden words in a skill called "garden", and put one line about it into ~/.claude/CLAUDE.md, because that file is read in every new chat.
4. Test it: write five things I might say in garden words, and tell me what you would do for each. I correct you, and you save the corrections.
```

## ✅ Check that it works
Open a **new** chat and say only: *"Ask the garden how I like my titles."* Claude should name the tree, open the page and give you your own words back.

---
**Next:** [Chapter 2: Planting and watering](../README.md#-the-chapters)
