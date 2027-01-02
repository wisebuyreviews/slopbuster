# 🌱 Grow a good workflow

> **Garbage in, garbage out. Slop in, slop out.**

**What we discovered:** our AI was not lazy and not stupid. It was confused. It had thousands of saved sentences, and many of them fought each other.

**The goal of this page:** one short workflow that gets better with every mistake, and never gets longer than it has to be.

## 🎡 The momentum cycle
Every round makes the next one easier. Like a heavy flywheel: the first pushes are hard, then it carries itself.

```mermaid
flowchart TD
  A[Follow the workflow] --> B[Get a result]
  B --> C{Do you approve it?}
  C -->|Yes| D[The workflow stays as it is]
  D --> A
  C -->|No| E[Read the comment]
  E --> F{Is a line in the workflow wrong?}
  F -->|Yes| G[Correct that ONE line]
  F -->|No, just a slip| H[Make that one piece again]
  G --> A
  H --> B
```

**The same wheel can turn the wrong way. Ours did:**

| | 🟢 The slop cycle | 🎡 The momentum cycle |
|---|---|---|
| A mistake | adds a rule on top | corrects one line |
| The page | gets fatter | gets better |
| The next round | harder, more confusion | easier, less to correct |
| You | say "no" more often | say "no" less often |

## 📄 What a workflow looks like
One page. Three short lists.

| List | Example from our song films |
|---|---|
| ☀️ **Always** | The poem decides the time and the place |
| 👣 **Steps** | 1. Read the whole poem. 2. Write the melody. 3. Sing it ... |
| 🔀 **If, then** | IF the poem brings water THEN the water moves |

Everything else (commands, settings, folders) lives on other pages. Those only say **how** a step is done. They never give orders.

## 🔧 How to correct it
1. **Read the comment.** What exactly was wrong?
2. **Find the line that caused it.** Most of the time it is in the prompt or in the workflow.
3. **Look for its opposite.** Is there another line that says the contrary? One of them has to go.
4. **Change that one line.** Do not add a second one beside it.
5. **Make it again.** You look at it.
6. **Approved?** The new line is proven. **Not approved?** Take it out again and look one step earlier.

## 🌊 One real example

| | |
|---|---|
| **Comment** | "The water stands still" |
| **Lipstick on the pig** | a check that stops every film with still water, or no water at all |
| **The two lines that fought** | "The water moves" and "The camera stands perfectly still" |
| **What the film program understood** | nothing in the picture moves |
| **The corrected line** | "People, water and wind move. The camera does not move and does not zoom." |

## 👂 What did he understand?
When a result is wrong, ask these three questions first. Most roots sit between the second and the third.

1. **What did I say?** My exact words.
2. **What did I mean?** What I wanted to see at the end.
3. **What did Claude write down?** What I meant, or what HE THOUGHT I meant?

| 🗣️ I said | ❤️ I meant | ✍️ He wrote |
|---|---|---|
| "Every couple different" | Lots of variety | "His hair may not be the colour of the other films" |
| "I love it" | I am happy | A new law for all films |
| "The water should move" | Living water | A check that stops every film with still water |

**So let him say it back before he saves it:**

```
Before you write a rule from my words, show me three lines:
MY WORDS: exactly what I said
WHAT YOU UNDERSTOOD: what I want to see at the end
WHAT YOU WILL WRITE: the one sentence, and which old sentence it replaces
Save it when I say yes.
```

## 🪚 The hacksaw story
You find your AI handcuffed to the slop machine. You hand it a hacksaw and say: "Free yourself!"
It comes back proudly. Without the hand.

It did not disobey you. It followed the words, like a soldier marching off a cliff saying "It shall be done!". It missed **the point**.

**So say the point first, then the order:** "I want you home with both hands. Here is a saw for the handcuff."
And teach your AI to ask itself before it starts: *What does this person want to have at the end?*

## 🔍 Is this sentence any good?
Read it alone, as if you had never seen the rest.

- "Do not work from it." From **what**? Bad.
- "Never use port 8189." **Why**? Is it still there? Bad.
- "IF the book is set in America around 1900 THEN paint the people who lived there then." Good.

**A good line says when, and what to do. It makes sense alone, and nothing else on the page says the opposite.**

## 📋 Paste this into Claude Code

```
Let us build one clean workflow for this job: [name the job].

1. Collect every rule you follow for it: skills, memory, CLAUDE.md, prompts, scripts.
2. Show me the pairs that contradict each other. I decide which one stays.
3. Show me the rules I never said. I decide if they go.
4. Write ONE page: Always, Steps, If-then. Short plain sentences.
   Each one must make sense when it is read alone.
5. From now on follow that page first. Other pages only say how a step is done.
6. I approve a result: change nothing.
   I do not approve it: read my comment, find the one line that caused it, show me
   the old line and the new line, replace it, and make it again.
7. Never add a rule on top. Never delete anything: move it to an archive folder.
```

## 🎉 How you know it is working
- You say "no" less often.
- The page stays one page.
- You can read it in a minute, and every line makes sense to you.
