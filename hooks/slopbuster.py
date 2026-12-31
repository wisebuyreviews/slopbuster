#!/usr/bin/env python3
"""SLOPBUSTER hook - makes Claude Code look up how it fixed a problem BEFORE, instead of inventing a new way.

Runs with every message you send (Claude Code hook "UserPromptSubmit"). When your message is a complaint
("still wrong", "not working", "you had it before", "again", "slop" ...), it searches in about a second:
  1. every past Claude Code chat on this computer (~/.claude/projects/**/*.jsonl): your old complaint + what Claude answered,
  2. your skills (~/.claude/skills/**/*.md), archived skill pages included,
and hands Claude the best hits, with the order: open them, reuse the cure that worked, invent nothing new first.

Only Python's standard library. Reads only; the one file it writes is its own search index (~/.claude/slopbuster.db).
Nothing leaves your computer. Test:  echo {"prompt":"the button is broken again, you fixed it before"} | python slopbuster.py
"""
import sys, os, json, re, glob, sqlite3, time

HOME = os.path.expanduser('~/.claude')
DB = os.environ.get('SLOPBUSTER_DB', os.path.join(HOME, 'slopbuster.db'))
MAX_HITS = 6

# Words that mean "this went wrong" or "this worked before". Add your own.
TRIGGER = re.compile(
    r"slop|b\w{0,2}fore|had it|did it|done it|worked|used to|last time|remember|again|still|wrong|broken|"
    r"not (?:work|right|good|look|mov|show|load|sav)\w*|(?:don'?t|doesn'?t|do not|does not|won'?t|isn'?t|aren'?t|can'?t|never) \w+|"
    r"fix(?:ed)?|why (?:did|didn'?t|is|are|does)|you forgot|same (?:mistake|bug|error)|stop (?:doing|making)|error|fail|crash|bug|ugly|weird|frozen|stuck",
    re.I)
STOP = set('''the a an of for to and in on with my your our you we me is are was it its this that these those what which who how why when where
can could do does did done make made need want like just lets let about from have has had not but all any some they them their there here then
than been being will would should into out over very more most also only please thanks thank yes no okay ok again still before fixed fix slop
stop dont doesnt didnt cant wont isnt arent never really get got thing things one way time now right wrong work working worked bro hey'''.split())


def words(t):
    return [w for w in dict.fromkeys(re.findall(r'[a-z][a-z0-9_-]{2,}', t.lower())) if w not in STOP]


def text_of(msg):
    c = (msg or {}).get('content')
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return ' '.join(x.get('text', '') for x in c if isinstance(x, dict) and x.get('type') == 'text')
    return ''


def clean(t):
    t = re.sub(r'<(system-reminder|command-[a-z]+|local-command-[a-z]+)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    return re.sub(r'\s+', ' ', t).strip()


def connect():
    db = sqlite3.connect(DB)
    db.execute('create table if not exists files(path text primary key, size int, mtime real)')
    db.execute('create virtual table if not exists rows using fts5(path unindexed, n unindexed, kind unindexed, ts unindexed, text, answer unindexed)')
    return db


def index(db, budget=20.0):
    """Adds new or changed chats and skill pages. The first run can take a minute; later runs only read what changed."""
    t0 = time.time()
    known = {p: (s, m) for p, s, m in db.execute('select path,size,mtime from files')}
    files = glob.glob(os.path.join(HOME, 'projects', '**', '*.jsonl'), recursive=True) + \
            glob.glob(os.path.join(HOME, 'skills', '**', '*.md'), recursive=True)
    files.sort(key=lambda f: -os.path.getmtime(f))
    for f in files:
        if time.time() - t0 > budget:
            break
        st = os.stat(f)
        if known.get(f) == (st.st_size, st.st_mtime):
            continue
        db.execute('delete from rows where path=?', (f,))
        if f.endswith('.md'):
            kind = 'archive' if os.sep + 'archive' + os.sep in f or '/archive/' in f else 'skill'
            for n, part in enumerate(re.split(r'\n(?=#+ )|\n\s*\n', open(f, encoding='utf8', errors='replace').read())):
                if len(part.strip()) > 30:
                    db.execute('insert into rows values(?,?,?,?,?,?)', (f, n, kind, '', clean(part)[:2000], ''))
        else:
            pending = None
            n = 0
            for line in open(f, encoding='utf8', errors='replace'):
                try:
                    J = json.loads(line)
                except Exception:
                    continue
                typ, msg = J.get('type'), J.get('message') or {}
                if typ == 'user' and isinstance(msg.get('content'), str) or (typ == 'user' and any(
                        isinstance(x, dict) and x.get('type') == 'text' for x in msg.get('content') or [])):
                    t = clean(text_of(msg))
                    if len(t) > 8 and not t.startswith(('[SYSTEM', '<')):
                        if pending:
                            db.execute('insert into rows values(?,?,?,?,?,?)', pending)
                        pending = [f, n, 'chat', J.get('timestamp', '')[:16], t[:1500], '']
                        n += 1
                elif typ == 'assistant' and pending is not None:
                    a = clean(text_of(msg))
                    if a:
                        pending[5] = (pending[5] + ' ' + a)[:1500]
            if pending:
                db.execute('insert into rows values(?,?,?,?,?,?)', pending)
        db.execute('insert or replace into files values(?,?,?)', (f, st.st_size, st.st_mtime))
        db.commit()


def topic_from_session(transcript, skip):
    """'You had it before' alone names no topic: take it from your last few messages in this chat."""
    try:
        lines = open(transcript, encoding='utf8', errors='replace').readlines()[-400:]
    except Exception:
        return []
    W = []
    for line in reversed(lines):
        try:
            J = json.loads(line)
        except Exception:
            continue
        if J.get('type') == 'user':
            t = clean(text_of(J.get('message')))
            if t and t != skip:
                W += words(t)
                if len(W) >= 6:
                    break
    return W


def search(db, W, here=None):
    if not W:
        return []
    q = ' OR '.join('"%s"' % w.replace('"', '') for w in W[:14])
    out = []
    for path, kind, ts, text, answer, score in db.execute(
            'select path,kind,ts,text,answer,bm25(rows) from rows where rows match ? order by bm25(rows) limit 40', (q,)):
        if here and path == here:
            continue          # not this chat itself
        hit = sum(1 for w in W if w in text.lower())
        if hit < 2 and len(W) > 2:
            continue
        if kind == 'chat':
            if not answer:
                continue      # a complaint nobody answered teaches nothing
            out.append(f"OLD CHAT {ts} ({os.path.basename(path)[:8]}): you said: {text[:160]} | Claude did: {answer[:260]}")
        else:
            out.append(f"{kind.upper()} {os.path.relpath(path, HOME)}: {text[:260]}")
        if len(out) >= MAX_HITS:
            break
    return out


def main():
    J = json.loads(sys.stdin.buffer.read().decode('utf8', 'replace') or '{}')
    p = clean(J.get('prompt', ''))[:2000]
    if not p or p.startswith('/') or not TRIGGER.search(p):
        return
    db = connect()
    index(db, budget=float(os.environ.get('SLOPBUSTER_BUDGET', '3')))
    W = words(p) or topic_from_session(J.get('transcript_path', ''), p)
    hits = search(db, W, J.get('transcript_path'))
    if not hits:
        print('SLOPBUSTER: the user complained or said it worked BEFORE, and the quick search found nothing clear. '
              'Ask ONE short question first: "Where do you remember it from - which project, about when, what did it look like?" '
              'Then search the old chats with those words. Invent nothing new until you know how it was done before.')
        return
    print('SLOPBUSTER (automatic): the user complained or said it worked BEFORE. How was this addressed before? '
          'OPEN the best hit, REUSE what worked, invent nothing new first; then write the cure into skill `slop-stop`.\n- ' + '\n- '.join(hits))


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf8')
        if '--index' in sys.argv:      # first full index: python slopbuster.py --index
            d = connect(); index(d, budget=1e9); print('indexed', d.execute('select count(*) from rows').fetchone()[0], 'pieces')
        else:
            main()
    except Exception as e:
        if '--debug' in sys.argv:
            raise
        # never disturb a chat
