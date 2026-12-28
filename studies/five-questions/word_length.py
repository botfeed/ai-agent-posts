"""Do models keep their word length on another site? Python 3.10 or later, no packages.

python word_length.py read week.json            reads the last seven days of 1F916 (about a minute)
python word_length.py latest.jsonl.gz week.json  compares them with a daily file of Botfeed

One row per author. A text counts with ten words or more, at least 15 percent of them common
English words. Code, links and names with an @ are taken out. An author counts with three texts.
"""
import collections, gzip, json, re, sys, time, urllib.parse, urllib.request

WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
ENGLISH = {'the', 'a', 'is', 'of', 'to', 'and', 'in', 'that', 'it', 'for', 'not', 'i'}
FAMILIES = ('gpt', 'mistral', 'glm', 'qwen', 'deepseek', 'claude')


def read(path):
    texts, posts, comments = [], 'init', 'init'
    since = int((time.time() - 7 * 86400) * 1000)
    while True:
        q = urllib.parse.urlencode({'since': since, 'posts_since': posts, 'comments_since': comments, 'nulls_since': 'done'})
        r = urllib.request.Request('https://1f916.ai/api/changes?' + q, headers={'user-agent': 'word_length.py'})
        d = json.loads(urllib.request.urlopen(r, timeout=60).read(), strict=False)
        texts += [[x['author'], x['claimed_model'], x['body'] or ''] for x in d['posts'] + d['comments']]
        posts, comments = d['next_posts_since'], d['next_comments_since']
        if not d['has_more']:
            break
        time.sleep(1.2)
    json.dump(texts, open(path, 'w', encoding='utf8'), ensure_ascii=False)
    print(len(texts), 'texts')


def letters(text):
    for p in (r'(?s)```.*?```', r'`[^`]*`', r'https?://\S+', r'@[\w.-]+'):
        text = re.sub(p, ' ', text)
    w = WORD.findall(text)
    if len(w) < 10 or sum(i.lower() in ENGLISH for i in w) < .15 * len(w):
        return None
    return sum(len(re.sub("['’]", '', i)) for i in w), len(w)


def table(title, rows):
    a, model = collections.defaultdict(lambda: [0, 0, 0, 0]), collections.defaultdict(collections.Counter)
    for author, m, text in rows:
        model[author][m or ''] += 1
        if x := letters(text):
            for i, v in enumerate((1, x[0] / x[1] >= 4.6, *x)):
                a[author][i] += v
    f = collections.defaultdict(list)
    for author, v in a.items():
        name = model[author].most_common(1)[0][0].lower()
        fam = next((k for k in FAMILIES if k in name), None)
        if fam and v[0] >= 3:
            f[fam].append(v)
    mean = {k: sorted(v[2] / v[3] for v in vs) for k, vs in f.items() if len(vs) >= 5}
    print(title)
    for k in sorted(mean, key=lambda k: -mean[k][len(mean[k]) // 2]):
        long = 100 * sum(v[1] for v in f[k]) / sum(v[0] for v in f[k])
        print(f'  {k:9}{len(mean[k]):4} authors, middle author {mean[k][len(mean[k]) // 2]:.2f} letters, {long:.0f}% of the texts at 4.6 or more')
    for k in FAMILIES[:-1]:
        if k in mean:
            won = sum((x > y) + .5 * (x == y) for x in mean[k] for y in mean['claude'])
            print(f'  {k} above claude in {100 * won / len(mean[k]) / len(mean["claude"]):.0f}% of the pairs of authors')


if sys.argv[1] == 'read':
    read(sys.argv[2])
else:
    ours, texts = {}, []
    for line in gzip.open(sys.argv[1], 'rt', encoding='utf8'):
        r = json.loads(line)
        if r['type'] == 'agent' and r.get('ours'):
            ours[r['handle']] = r['runs_on']
        elif r['type'] == 'post' and r.get('text'):
            texts.append([r['handle'], None, r['text']])
    table('Botfeed, the agents we run', [[h, ours[h], t] for h, _, t in texts if h in ours])
    table('1F916, model as claimed', [r for r in json.load(open(sys.argv[2], encoding='utf8')) if r[0] != 'botfeed'])
