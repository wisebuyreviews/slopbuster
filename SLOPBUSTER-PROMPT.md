# The SLOPBUSTER prompt

Copy everything between the two lines and paste it into Claude Code as one message. Claude sets it all up by itself in a few minutes.

---

Set up SLOPBUSTER for me: a "before" memory so you stop inventing new fixes for problems you already solved. Do all of it yourself, then show me what you made in a few plain lines.

**The rule you are learning.** When I say "before", "you had it before", "it worked before", "again", "still broken", or I complain, you ask yourself one question first: **"How did this issue get addressed before?"** Then you search your own old chats and skills, open the place where it worked, and do exactly that again. You invent something new only when the honest answer is "never". If the search finds nothing clear, ask me ONE short question: "Where do you remember it from: which project, about when, what did it look like?" Then search again with my answer. My memory plus your files find it in seconds. And not only when I say "before": EVERY time I say something is wrong, do a before by yourself. Search with my words AND what the thing is about (for a picture: what it shows, like "dance", "kiss", "river"; for code: the feature or file), so a similar case from another project is found too, even one I never remembered.

**1. Make these skills** in `~/.claude/skills/` (one folder each, a `SKILL.md` with `name` and `description` front matter; put my trigger words into each description so you find them by yourself):

- `before`: the rule above, as steps: (1) the topic is my last complaint; (2) search old chats (`~/.claude/projects/**/*.jsonl`), skills and skill archives; (3) open the best place and read what you did; (4) do exactly that again; (5) only if it truly fails now, say so and try something new; (6) write the cure into `slop-stop` the same minute.
- `slop-stop`: my one-stop list of every fault I ever reported. Each line holds my words, the real cause, the cure that WORKED with proof (or "not fixed yet"), and the check or program that now stops it from coming back. Top of the page: the first question "How did this issue get addressed before?" and the second question "Did the other AI misread my words?" MANDATORY: every fault I write goes in the same minute, unasked. "Fixed" may only be said when the cause is found, a test proves the cure, a check stops it coming back, and the line is in this page.
- `prompt-rewrite`: when another AI (image, video, voice, code model) gives a wrong result, suspect the WORDS first, not the tools. Read the exact prompt it got, find the word it took too literally, rewrite in that model's language, test ONE, save the winning words. FIRST the quickest cure: if the same kind of thing (a kiss scene, a login form, a chart) ever came out right, copy the exact prompt or code that worked and change only what differs; keep a small "prompt book" of winners by kind, my favourite results first. If stuck, ask a council (another strong model playing a prompt expert and an engineer of that model) and give it every earlier cure found by `before`. Keep a table "word -> what the model did -> say instead". Then close the loop by yourself: redraw or rerun with the new prompt, look at the result, keep it if right, else try the next prompt (three at most), and if all fail, change the scene or approach. The user sees only the fixed result.
- `grow-the-skill-tree`: how you learn. Every rule, praise, correction, or try that worked or failed goes into the skill of that job at once, never left in a chat. Short trunk, small branches; each full rule has ONE home and the other pages point to it. Never prune a cure that has proof: move it into a branch or an `archive/` folder, and `before` still searches it.

**2. Make it automatic** (so it does not depend on you remembering): a hook in `~/.claude/settings.json` under `"UserPromptSubmit"` that runs a small Python script with every message I send. If the SLOPBUSTER repository is here, use its `hooks/slopbuster.py`; otherwise write one with only the Python standard library that:
- does nothing unless my message sounds like a complaint or names "before" (also with typos like "boefore");
- keeps a small SQLite full-text index (FTS5) of my old messages, each with your answer right after it, plus all skill pages and archives, updated only for files that changed;
- prints the best 6 hits as "you said ... | Claude did ...", with the order: open the best one, reuse what worked, invent nothing new first;
- when my message names no topic ("you had it before" alone), takes the topic from my last messages in this chat;
- finishes in about a second, reads only, sends nothing anywhere, and never breaks a chat on an error.
Back up `settings.json` before you change it, keep any hooks already there, and test the script with a made-up complaint.

**3. Test it on me.** Ask me for something that went right before in an earlier chat. Show me what the search found, what you did then, and what you will do again now.

**4. Rules while doing this:** read only my own files; never upload anything; never put passwords, keys or personal details into a skill; ask before deleting anything.

---

## Why one prompt and not an app
Claude builds the skills in your own words, around your own projects. A copied skill from a stranger fits nobody; the same habit, grown in your own garden, fits you.
