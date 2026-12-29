#!/usr/bin/env python3
"""Build the first-author ranking for ICLR, ICML and NeurIPS (page: /first-author-ranking/).

Usage:
  python3 scripts/first-author-ranking/build.py --download      # fetch the paper lists, then build
  python3 scripts/first-author-ranking/build.py --data DIR       # build from lists already in DIR

Inputs next to this script (keep them; they hold the hand-made checks):
  fixes.json             name aliases, duplicate profiles, NeurIPS papers with a wrong first author
  australia_checked.json Australian papers checked by hand (first author and affiliation)
  icml_before_2013.json  ICML 1988-2012 from OpenAlex (not in the paper lists)

Outputs (in the site):
  _data/first_author_ranking.json          summary numbers and the default view of the page
  files/first-author-ranking/people.json   everyone, loaded when a visitor filters or searches
  files/first-author-ranking/titles-N.json paper titles in small parts, loaded when needed
"""
import argparse, collections, glob, json, os, re, sys, unicodedata, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
ACC = {'Poster', 'Spotlight', 'Oral', 'Accept', 'Top-25%', 'Top-5%'}
CONF = {'iclr': 0, 'icml': 1, 'nips': 2}
CONFS = ['ICLR', 'ICML', 'NeurIPS']
SHARD = 4000
CC = {'AT': 'Austria', 'AU': 'Australia', 'BE': 'Belgium', 'BR': 'Brazil', 'CA': 'Canada', 'CH': 'Switzerland', 'CN': 'China', 'CO': 'Colombia',
      'CZ': 'Czech Republic', 'DE': 'Germany', 'DK': 'Denmark', 'ES': 'Spain', 'FI': 'Finland', 'FR': 'France', 'GB': 'United Kingdom', 'GP': 'France',
      'GR': 'Greece', 'HK': 'Hong Kong', 'HU': 'Hungary', 'IE': 'Ireland', 'IL': 'Israel', 'IN': 'India', 'IT': 'Italy', 'JP': 'Japan', 'KR': 'South Korea',
      'MX': 'Mexico', 'NL': 'Netherlands', 'NZ': 'New Zealand', 'PL': 'Poland', 'PT': 'Portugal', 'RS': 'Serbia', 'RU': 'Russia', 'SE': 'Sweden',
      'SG': 'Singapore', 'SI': 'Slovenia', 'SK': 'Slovakia', 'TR': 'Turkey', 'TW': 'Taiwan', 'US': 'United States', 'VE': 'Venezuela'}
CNAME = {'United States of America': 'United States', 'USA': 'United States', 'UK': 'United Kingdom', 'Korea': 'South Korea', 'Republic of Korea': 'South Korea'}
AU_WORDS = re.compile(r'australia|sydney|melbourne|monash|deakin|queensland|adelaide|canberra|nicta|data61|csiro|new south wales|unsw|macquarie|griffith|'
                      r'curtin|rmit|wollongong|newcastle|tasmania|telstra|flinders|la ?trobe|swinburne|commonwealth scientific', re.I)
# Australian institutions, for papers that are not in australia_checked.json yet (label, pattern)
AU_INST = [
    ('Deakin University', r'deakin'), ('Monash University', r'monash'),
    ('University of Melbourne', r'univ\w*\.? of melbourne|melbourne univ|unimelb'), ('RMIT University', r'\brmit\b|royal melbourne'),
    ('La Trobe University', r'la ?trobe'), ('Swinburne University', r'swinburne'),
    ('University of Sydney', r'(?<!technology, )(?<!technology )(?<!western )univ\w*\.? of sydney|sydney univ'),
    ('University of Technology Sydney', r'technology,? sydney'), ('University of New South Wales', r'new south wales|\bunsw\b'),
    ('Macquarie University', r'macquarie'), ('Western Sydney University', r'western sydney'), ('University of Wollongong', r'wollongong'),
    ('Australian National University', r'australian national univ|\banu\b'), ('CSIRO (Data61)', r'data61|data 61|csiro'),
    ('University of Queensland', r'(?<!southern )univ\w*\.? of queensland'), ('Queensland University of Technology', r'queensland univ\w* of tech'),
    ('Griffith University', r'griffith univ'), ('University of Adelaide', r'univ\w*\.? of adelaide|australian institute for machine learning'),
    ('University of South Australia', r'univ\w*\.? of south australia'), ('Flinders University', r'flinders'),
    ('University of Western Australia', r'univ\w*\.? of western australia'), ('Curtin University', r'curtin'),
    ('University of Tasmania', r'tasmania'), ('Edith Cowan University', r'edith cowan'), ('University of Southern Queensland', r'southern queensland'),
]
AU_RX = [(l, re.compile(x, re.I)) for l, x in AU_INST]
POS = lambda t, y: y >= 2024 and t.strip().lower().startswith('position:')   # position papers are not counted


def norm(n):
    n = re.sub(r'[\u2010-\u2015\-_.]', ' ', n)
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    return ' '.join(re.sub(r'[^a-z ]', ' ', n).split())


def sp(s):
    return [x.strip() for x in s.split(';')] if s and s != 'None' else []


def get(url, token=None):
    req = urllib.request.Request(url, headers={'User-Agent': 'first-author-ranking-build'})
    if token and 'api.github.com' in url: req.add_header('Authorization', 'Bearer ' + token)
    return urllib.request.urlopen(req, timeout=300).read()


def download(dest):
    os.makedirs(dest, exist_ok=True)
    token = os.environ.get('GITHUB_TOKEN')
    for c in CONF:
        names = [x['name'] for x in json.loads(get('https://api.github.com/repos/papercopilot/paperlists/contents/' + c, token))]
        for f in sorted(n for n in names if re.fullmatch(c + r'\d{4}\.json', n)):
            b = get(f'https://raw.githubusercontent.com/papercopilot/paperlists/main/{c}/{f}')
            if len(b) < 1000 and b.startswith(b'version https://git-lfs'):
                b = get(f'https://media.githubusercontent.com/media/papercopilot/paperlists/main/{c}/{f}')
            open(os.path.join(dest, f), 'wb').write(b)
            print('downloaded', f, len(b) // 1024, 'KB', flush=True)


def build(data_dir):
    fixes = json.load(open(os.path.join(HERE, 'fixes.json'), encoding='utf-8'))
    ALIAS, SAME, NFIX = fixes['alias'], fixes['same_person_profiles'], fixes['neurips_first_author']
    COVERED = set(fixes['checked_with_affiliations'])
    NOT_AU = {norm(t) for t in fixes.get('not_australian', [])}
    checked = json.load(open(os.path.join(HERE, 'australia_checked.json'), encoding='utf-8'))
    tkey = lambda c, y, t: (c, y, norm(t))
    AU = {tkey(CONFS.index(c['conf']), c['year'], c['title']): c for c in checked}
    AU_IDS = {c['aid']: c['person'] for c in checked if c['aid']}

    # ---------- all accepted main-track papers ----------
    P = []
    for f in sorted(glob.glob(os.path.join(data_dir, '*.json'))):
        m = re.fullmatch(r'([a-z]+)(\d{4})\.json', os.path.basename(f))
        if not m or m.group(1) not in CONF: continue
        conf, yr = CONF[m.group(1)], int(m.group(2))
        for p in json.load(open(f, encoding='utf-8')):
            if p.get('track', 'main') != 'main' or p.get('status') not in ACC: continue
            au = sp(p.get('author'))
            if not au: continue
            if len(au) == 1 and ', ' in au[0] and all(len(x.split()) >= 2 for x in au[0].split(', ')): au = [x.strip() for x in au[0].split(', ')]
            ids = sp(p.get('authorids'))
            def pick(idx, names):
                out = []
                if idx:
                    for k in idx[0].split('+'):
                        if k.strip().isdigit() and int(k) < len(names): out.append(names[int(k)])
                return list(dict.fromkeys(CNAME.get(o, o) for o in out if o))
            aff = sp(p.get('aff'))
            P.append(dict(c=conf, y=yr, t=' '.join(p['title'].split()), a=au[0], aid=ids[0] if ids and ids[0].startswith('~') else '',
                          ctry=pick(sp(p.get('aff_country_unique_index')), sp(p.get('aff_country_unique'))),
                          inst=pick(sp(p.get('aff_unique_index')), sp(p.get('aff_unique_norm'))), aff=aff[0] if aff else '',
                          covered=f'{CONFS[conf]} {yr}' in COVERED))
    for p in json.load(open(os.path.join(HERE, 'icml_before_2013.json'), encoding='utf-8')):
        P.append(dict(c=1, y=p['year'], t=' '.join(p['title'].split()), a=p['first'], aid='', aff='', covered=True,
                      ctry=list(dict.fromkeys(CC.get(c, c) for _, c in p['insts'] if c)), inst=[n for n, _ in p['insts']]))
    for p in P:   # NeurIPS papers whose listed first author is wrong (checked against the PDFs)
        fx = NFIX.get(p['t']) if p['c'] == 2 and p['y'] <= 2017 else None
        if fx:
            p['a'], p['aid'] = fx['author'], ''
            if fx['country'] != 'Australia': p['ctry'], p['inst'] = [fx['country']], [fx['institution']]
    P = [p for p in P if not POS(p['t'], p['y'])]
    seen, Q = set(), []
    for p in P:
        k = tkey(p['c'], p['y'], p['t'])
        if k not in seen: seen.add(k); Q.append(p)
    P = Q

    # ---------- Australia: checked papers, plus new ones found by affiliation ----------
    new_au, maybe_au = [], []
    for p in P:
        k = tkey(p['c'], p['y'], p['t']); p['au'] = None
        if k in AU:
            c = AU[k]; p['au'], p['a'] = c['person'], c['author']
            p['ctry'] = ['Australia'] + [x for x in p['ctry'] if x != 'Australia']
            p['inst'] = c['institutions'] + [i for i in p['inst'] if not AU_WORDS.search(i)]
            continue
        labels = [l for l, x in AU_RX if x.search(p['aff'])]
        says_au = bool(labels) or bool(re.search(r'\baustralia', p['aff'], re.I))
        # count it only when the first author's own affiliation text is there and points to Australia
        auto = not p['covered'] and norm(p['t']) not in NOT_AU and bool(p['aff']) and (says_au or 'Australia' in p['ctry'])
        if not auto and not p['covered'] and not p['aff'] and 'Australia' in p['ctry']: maybe_au.append(p)
        if auto:
            p['ctry'] = ['Australia'] + [x for x in p['ctry'] if x != 'Australia']
            p['inst'] = (labels or [i for i in p['inst'] if AU_WORDS.search(i)] or ['Other Australian institution']) + [i for i in p['inst'] if not AU_WORDS.search(i)]
            new_au.append(p)
        else:
            p['ctry'] = [x for x in p['ctry'] if x != 'Australia']
            p['inst'] = [i for i in p['inst'] if not AU_WORDS.search(i)]
    missing = set(AU) - {tkey(p['c'], p['y'], p['t']) for p in P}

    # ---------- people ----------
    def reduce(a):
        t = [w for w in norm(re.sub(r'\(.*?\)', ' ', a)).split() if len(w) > 1]
        n = ' '.join(t); return ALIAS.get(n, n)
    for p in P:
        p['r'] = reduce(p['a'])
        if p['aid'] in SAME: p['r'] = SAME[p['aid']]; p['aid'] = ''
    au_by_r = collections.defaultdict(set)
    for p in P:
        if p['au']: au_by_r[p['r']].add(p['au'])
    fl = lambda r: (lambda t: t[0] + ' ' + t[-1] if len(t) >= 2 else r)(r.split())
    tfl, rfl = collections.defaultdict(set), collections.defaultdict(set)
    for p in P:
        rfl[fl(p['r'])].add(p['r'])
        if p['aid']: tfl[fl(p['r'])].add(p['aid'])
    for p in P:   # full middle-name variants, when at most one profile carries them
        k = fl(p['r'])
        if len(rfl[k]) > 1 and len(tfl[k] - set(AU_IDS)) <= 1 and not any(au_by_r.get(r) for r in rfl[k]): p['r'] = k
    tild = collections.defaultdict(set)
    for p in P:
        if p['aid']: tild[p['r']].add(p['aid'])
    au_people = set(AU_IDS.values())
    amb = set()
    for p in P:
        if p['au']: p['k'] = 'au:' + p['au']; continue
        if p['aid'] in AU_IDS: p['k'] = 'au:' + AU_IDS[p['aid']]; continue
        others = tild[p['r']] - set(AU_IDS)
        aus = au_by_r.get(p['r'], set())
        if len(aus) == 1 and not others: p['k'] = 'au:' + next(iter(aus)); continue
        if len(aus) == 1 and len(others) == 1 and next(iter(aus)) not in au_people: p['k'] = 'au:' + next(iter(aus)); continue
        if len(others) + len(aus) <= 1: p['k'] = 'r:' + p['r']; continue
        if p['aid']: p['k'] = 'id:' + p['aid']; continue
        p['k'] = 'amb:' + p['r']; amb.add(p['k'])
    G = collections.defaultdict(list)
    for p in P: G[p['k']].append(p)

    # country from the same author's papers a year either side, when they agree (never Australia)
    for ps in G.values():
        known = [(p['y'], tuple(p['ctry'])) for p in ps if p['ctry']]
        for p in ps:
            if p['ctry']: continue
            near = {c for y, c in known if abs(y - p['y']) <= 1}
            if len(near) == 1:
                c = list(near.pop())
                if len(c) == 1 and c[0] != 'Australia': p['ctry'] = c; p['inf'] = 1

    people = []
    for k, ps in G.items():
        name = collections.Counter(p['a'] for p in (([p for p in ps if p['au']]) or ps)).most_common(1)[0][0]
        people.append((name, 1 if k in amb else 0, sorted(ps, key=lambda p: (-p['y'], p['c'], p['t']))))
    people.sort(key=lambda r: (-len(r[2]), r[1], r[0]))
    return P, people, new_au, missing, maybe_au


def write(P, people, new_au, missing, maybe_au):
    countries = [c for c, _ in collections.Counter(c for p in P for c in p['ctry']).most_common()]
    insts = [i for i, _ in collections.Counter(i for p in P for i in p['inst']).most_common()]
    CI, II = {c: i for i, c in enumerate(countries)}, {c: i for i, c in enumerate(insts)}
    one = lambda xs: xs[0] if len(xs) == 1 else xs
    titles, enc = [], []
    for name, flag, ps in people:
        start = len(titles); pl = []
        for p in ps:
            titles.append(p['t'])
            cs = [CI[c] for c in p['ctry']]
            if p.get('inf'): cs = [-1 - cs[0]]
            pl.append([(p['y'] - 1900) * 3 + p['c'], one(cs), one([II[i] for i in p['inst'][:3]])])
        enc.append([name, flag, start, pl])
    out = os.path.join(SITE, 'files', 'first-author-ranking')
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(os.path.join(out, 'titles-*.json')): os.remove(f)
    dump = lambda o, f: json.dump(o, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    dump(dict(countries=countries, insts=insts, shard=SHARD, people=enc), os.path.join(out, 'people.json'))
    for s in range(0, len(titles), SHARD): dump(titles[s:s + SHARD], os.path.join(out, f'titles-{s // SHARD}.json'))

    # default view: all countries, all years, all conferences, top 100 (ties kept)
    ranked = [r for r in people if not r[1]]
    cut = len(ranked[99][2]) if len(ranked) >= 100 else 0
    rank, seen, last, ids = 0, 0, -1, []
    for i, (name, flag, ps) in enumerate(people):          # people are sorted by number of papers
        if flag:
            if len(ps) >= cut: ids.append(i)
            continue
        seen += 1
        if len(ps) != last: rank, last = seen, len(ps)
        if rank <= 100: ids.append(i)
    ic = {c: i for i, c in enumerate(countries)}
    yrs = collections.defaultdict(lambda: [0, 0, 0])
    for p in P: yrs[p['y']][p['c']] += 1
    cc = collections.Counter(c for p in P for c in p['ctry'])
    dist = collections.Counter(min(len(r[2]), 10) for r in ranked)
    y0, y1 = min(p['y'] for p in P), max(p['y'] for p in P)
    # the default view only carries the institution names it uses
    lst = lambda v: v if isinstance(v, list) else [v]
    used = sorted({k for i in ids for p in enc[i][3] for k in lst(p[2])})
    um = {k: n for n, k in enumerate(used)}
    one2 = lambda xs: xs[0] if len(xs) == 1 else xs
    remap = lambda e: [e[0], e[1], e[2], [[p[0], p[1], one2([um[k] for k in lst(p[2])])] for p in e[3]]]
    summary = dict(
        updated=__import__('datetime').date.today().strftime('%-d %b %Y'),
        researchers=len(people), papers=len(P), countries=len(countries), first_year=y0, last_year=y1,
        researchers_text=f'{len(people):,}', papers_text=f'{len(P):,}',
        country_counts=[[c, cc[c]] for c in countries],
        initial=dict(countries=countries, insts=[insts[k] for k in used], shard=SHARD, people=[remap(enc[i]) for i in ids],
                     years=[[y] + yrs[y] for y in range(y0, y1 + 1)], where=[[c, n] for c, n in cc.most_common(12)],
                     dist=[[k, dist[k]] for k in sorted(dist)]))
    json.dump(summary, open(os.path.join(SITE, '_data', 'first_author_ranking.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

    # report (used as the pull-request text by the yearly workflow)
    L = [f'Researchers: {len(people):,}. Papers: {len(P):,} ({y0}–{y1}). Countries: {len(countries)}.', '', '**Top 20**', '']
    for name, flag, ps in ranked[:20]: L.append(f'- {name}: {len(ps)}')
    recent = [p for p in new_au if p['y'] >= y1 - 1]
    L += ['', f'**Australian papers found automatically**: {len(new_au)} in total, {len(recent)} from {y1 - 1}–{y1} listed below. '
          'They are counted because the first author lists an Australian affiliation. If one is wrong, add its title to '
          '`not_australian` in `scripts/first-author-ranking/fixes.json`.', '']
    for p in sorted(recent, key=lambda p: (p['y'], p['a']))[:400]: L.append(f"- {p['y']} {CONFS[p['c']]}: {p['a']}, \"{p['t']}\" ({p['aff'] or ', '.join(p['inst'])})")
    if maybe_au:
        L += ['', f'**Possibly Australian, not counted ({len(maybe_au)})**: the list gives Australia as the country but no affiliation text. '
              'If the paper shows an Australian affiliation for the first author, add it to `australia_checked.json`.', '']
        for p in sorted(maybe_au, key=lambda p: (p['y'], p['a']))[:200]: L.append(f"- {p['y']} {CONFS[p['c']]}: {p['a']}, \"{p['t']}\"")
    if missing: L += ['', f'**Checked Australian papers no longer in the lists ({len(missing)})**', ''] + [f'- {m}' for m in sorted(missing)[:50]]
    return '\n'.join(L)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default=os.path.join(HERE, '.data'), help='folder with iclrYYYY.json, icmlYYYY.json, nipsYYYY.json')
    ap.add_argument('--download', action='store_true', help='download the paper lists into --data first')
    ap.add_argument('--report', help='write a short report (markdown) to this file')
    a = ap.parse_args()
    if a.download: download(a.data)
    P, people, new_au, missing, maybe_au = build(a.data)
    rep = write(P, people, new_au, missing, maybe_au)
    if a.report: open(a.report, 'w', encoding='utf-8').write(rep + '\n')
    print(rep.split('\n\n')[0])
    print('new Australian papers:', len(new_au), '| checked papers missing:', len(missing))
