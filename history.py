import collections
import concurrent.futures as cf
import json
import sys
import urllib.error

import update as u

COMP = {'eng.fa': 'FA컵', 'eng.league_cup': '리그컵', 'eng.charity': '커뮤니티 실드', 'esp.copa_del_rey': '국왕컵', 'esp.super_cup': '스페인 슈퍼컵', 'ger.dfb_pokal': 'DFB 포칼', 'ger.super_cup': '독일 슈퍼컵', 'ita.coppa_italia': '코파 이탈리아', 'ita.super_cup': '이탈리아 슈퍼컵', 'fra.coupe_de_france': '쿠프 드 프랑스', 'fra.coupe_de_la_ligue': '쿠프 드 라 리그', 'fra.super_cup': '프랑스 슈퍼컵', 'uefa.champions': '챔피언스리그', 'uefa.europa': '유로파리그', 'uefa.europa.conf': '콘퍼런스리그', 'uefa.super_cup': 'UEFA 슈퍼컵', 'fifa.cwc': '클럽 월드컵', 'club.friendly.none': ''}
COMP.pop('club.friendly.none')
TEAM = {n: lg + ':' + c for lg, v in u.M.items() for n, c in v.items()}


def fetch(slug, d):
    try:
        return json.loads(u.get(f'{u.ESPN}{slug}/scoreboard?dates={d}&limit=900', 2)).get('events', [])
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return type(e).__name__


def main():
    if len(sys.argv) > 1:
        for d in ('20251001-20251231', '20251001-20251031', '202510', '2025', '20251029'):
            r = fetch('eng.league_cup', d)
            print(d, r if not isinstance(r, list) else (len(r), [e['name'] for e in r if 'Arsenal' in e['name']][:3]))
        return
    first, last = 2010, 2026
    jobs = [(s, f'{y}{m:02d}') for s in COMP for y in range(first, last + 1) for m in range(1, 13) if f'{y}{m:02d}' <= '202607' and f'{y}{m:02d}' >= '201007']
    out, bad, seen = {}, collections.Counter(), collections.Counter()
    with cf.ThreadPoolExecutor(6) as ex:
        for (slug, d), r in zip(jobs, ex.map(lambda j: fetch(*j), jobs)):
            if not isinstance(r, list):
                bad[slug, str(r)] += 1
                continue
            for e in r:
                seen[slug] += 1
                try:
                    c = e['competitions'][0]
                    s = {x['homeAway']: x for x in c['competitors']}
                    h, a = (TEAM.get(s[k]['team']['displayName']) for k in ('home', 'away'))
                    if not h or not a or not c['status']['type'].get('completed'):
                        continue
                    row = [e['date'][:16] + ':00Z' if len(e['date']) > 10 else e['date'], h, a, u.num(s['home'].get('score')), u.num(s['away'].get('score')), COMP[slug]]
                    p = [s[k].get('shootoutScore') for k in ('home', 'away')]
                    if p[0] is not None and p[1] is not None and p[0] != p[1]:
                        row.append([int(p[0]), int(p[1])])
                    out[e['id']] = row
                except (KeyError, IndexError, TypeError, ValueError):
                    bad[slug, 'parse'] += 1
    rows = sorted(out.values(), reverse=True)
    print(dict(seen), dict(bad), len(rows))
    print([r for r in rows if {r[1], r[2]} == {'EPL:ARS', 'EPL:BRI'}])
    if len(rows) > 500:
        u.write('cuph.json', rows)


if __name__ == '__main__':
    main()
