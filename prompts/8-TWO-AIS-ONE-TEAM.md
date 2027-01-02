# 🟢 Prompt 8: Two AIs, one team (Claude and GPT)

**In one line:** GPT reads the whole poem and writes the picture words, Claude runs the work and keeps the memory, you decide.

**Do this after prompts 1 and 7.** Your Claude must know you first. Then it can speak for you to another AI.

## 🍀 What we learned
We make films from old poems, songs and books: thousands of painted pictures. This is what we saw in our own work. It is our experience, not a law of nature.

| What we tried | What happened | What we do now |
|---|---|---|
| Gave GPT **one line** and asked for a picture | a pretty picture that could belong to any poem | GPT gets the **whole** poem or chapter, and what comes before and after |
| Gave it the poem, the year, the country and who the people are | pictures with feeling, right for that time | the story always travels with the question |
| Shortened GPT's long picture words | plain, flat pictures | the words go to the painter **uncut**, about 70 to 100 words each |
| Asked for "ideas" | nice talk, nothing to use | we ask for **finished** things: "write the exact words for picture 12" |
| Told GPT our rules once | it forgot them on the next call | a **skill book** goes along with every question |
| Let GPT run the whole job | many rounds, no finished scene | GPT writes and judges taste, Claude runs the work |
| Let GPT say if its own work is good | it liked it | Claude looks at every picture, you have the last word |

**Why GPT is good at this:** picture words need more than facts. They need the mood of the poem, the clothes of that year, the light, and what the hands do. Give GPT the full story, and it writes that in one go. Give it one line, and it must guess.

**Why Claude is good at the other half:** Claude Code can read and write files on your computer. So Claude can keep the memory for both of them, start the programs, look at the results and repair.

## 🌻 Who does what
| Player | Job |
|---|---|
| **You** | say what you love and what you don't |
| **GPT** | reads the whole work, writes long, rich picture words |
| **Claude** | sends the full story and the skill book, looks at every result, mends, saves |
| **The painter** (an image model) | paints exactly what the words say |

## 🪴 A good brief for GPT has seven lines
1. **What it is for:** who will see it, and what they should feel.
2. **The whole work:** the full poem or chapter, with year, place and people.
3. **What we loved before,** with the exact words that made it.
4. **What we never want.**
5. **What our tools can and cannot do.** ("The painter takes every word literally.")
6. **Who GPT is today:** "You are a film director and a costume maker. One of you is an honest critic."
7. **What to give back:** one finished thing, in a fixed form, and what is weak in it.

**A small example** (made up, to show the idea). The poem line is: *"She walked home through the rain."*

| Thin question | Full question |
|---|---|
| "Write a picture prompt for: She walked home through the rain." | "Here is the whole poem. It was written in Ireland in 1890. She has just heard that her brother is coming home from sea, so she is happy in this line. Write 80 words: her age, hair, clothes with colours, what her hands do, the road, the light." |
| You will probably get: a sad woman with an umbrella | Now it can write: a young woman, laughing, her shawl over her hair, lamps in the windows ahead |

The line alone sounds sad. The **poem** knows she is happy. That is what context does.

## 🌸 The skill book: how GPT "remembers"
GPT starts empty on every call, just like a new Claude chat. **Two forgetful AIs forget twice as much.** So the memory lives in files, and Claude carries it to GPT every time.

```mermaid
flowchart LR
  Y["You: 'the water stands still'"] --> C["Claude finds the word<br>that caused it"]
  C --> S["Skill page:<br>words that work for water"]
  S --> B["Skill book for GPT"]
  B --> G["GPT's next picture words<br>already have it right"]
  G --> L["Claude looks"]
  L --> Y
```

- Water in the picture? The water page goes along. A dance? The dance page goes along.
- Only the pages that fit. A short book is read better than a thick one.
- Words that cured something go into the skill page in place of the bad ones, and so they reach GPT the next time by themselves.

## 📋 Paste this into Claude Code
```
From now on you and GPT work as one team for my creative work. You lead and keep the memory. GPT writes the picture and scene words. I decide.

BEFORE THE FIRST TIME, ask me two things: who will see this, and which picture or video program do I use ("the painter")? If I have none yet, you stop after the words.

HOW YOU REACH GPT
- If a GPT command line tool is installed and signed in here, use it. If not, write the whole question into a file I can copy into ChatGPT, and I bring the answer back. Do not install or buy anything without asking me.
- Never send passwords, my name or address, money, health or family papers. (People in the poem are fine.) If a text of mine is private or not published, ask me first.

WHAT YOU SEND, every time
1. What it is for, and what people should feel.
2. The WHOLE poem, chapter or text, with year, place and who the people are. Long text: send it in parts, each with what comes just before and just after.
3. Words that gave results I loved, and what I never want. Nothing yet? Write "first time, nothing loved yet".
4. What the picture or video tool can and cannot do.
5. The trade GPT should think in (director, costume maker, writer), with one honest critic at the table.
6. The form of the answer: one entry for every scene, 70 to 100 words: place, year, light, what happens, and if there are people: age, hair, clothes with colours, what the hands do. No writing in the picture.

THE SKILL BOOK
7. Make a skill called "gpt-skill-book" (I may rename it later). It is a list: topic, which skill page belongs to it, why. No page for a topic yet? Make one when we learn the first thing about it. For every question to GPT, look up the topics in it and add those pages to the question. GPT forgets everything between calls, so nothing counts as "already told".
8. If you use a script to ask GPT, build the skill book into that one script, so no question can go out without it.

WHAT YOU DO WITH THE ANSWER
9. Give GPT's words to the painter uncut. Do not shorten them. Only when a picture came out wrong do you change words (11).
10. Look at every result yourself, beside the words of the poem at that place. Does it show what is said there? Check hands, faces, clothes of the time, and odd things in the corners.
11. Something wrong: find the word that caused it, change it yourself, paint that ONE again and look. Works: write "bad word -> what happened -> better word" into the skill page. Not painted again yet: mark it "not tested". Wrong twice: tell GPT what you saw and ask for a new scene.
12. I approve it: the recipe stays as it is. If these words cured something that was wrong before, they replace the old words in the skill page.
13. GPT's facts (years, names, quotes) are checked at the source before we use them. Cannot check? Mark it "not checked".
14. Tell me at the end: what GPT wrote, what you mended, what was saved and where.

Start small: ask me for one poem or one page of text, make THREE scenes this way, then stop and show me the words GPT got, the words it gave back, and what you would save.
```

## 🧠 The logic behind it
- **Context makes taste.** A line has a meaning only inside its poem.
- **Everybody does what they are good at.** One writes, one checks, one decides. Nobody grades their own fruit.
- **One memory for two AIs.** If each kept its own, they would soon say opposite things.
- **Rules travel with the question.** A rule GPT does not see in this question does not exist for it.
- **Winners first.** Words that already worked beat a clever new try.

## 🗣️ You say / Claude should hear
| Your human says | What they mean |
|---|---|
| "Ask GPT" | Send the whole story and the skill book, not one line. |
| "This has nothing to do with the poem" | GPT got too little context. Look at what you sent. |
| "Why so short?" | Somebody cut the picture words. Send them whole. |
| "GPT did it again" | The rule is not in the skill book. Put it there, not only in the chat. |
| "This one is gorgeous" | The recipe was right. Leave it as it is. |

## ✅ Check that it works
Ask Claude: *"Show me the last question you sent to GPT."* You should see the whole text, your rules, and at least one winner in it. If it is one line, you found the reason for the slop.
