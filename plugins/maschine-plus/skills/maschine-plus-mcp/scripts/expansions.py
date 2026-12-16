#!/usr/bin/env python3
"""Finds Maschine Expansions for a sound and tells which ones the user can use now.

  expansions.py find [--style S]... [--mood M]... [--genre G] [--offline] [--limit N] [words ...]
      ranks the catalog (data/catalog.json) for the styles, moods, genre and free words, then asks the Maschine+
      (MCP tool list_products) and prints the matches in three groups: installed, owned but not installed (install
      with the MCP tool install_product and the upid shown), and not owned (with the shop page, which has previews).
      --offline skips the device: all matches in one list.
  expansions.py new
      products of the user's account that are neither in the catalog nor known non-expansion products: candidates
      for expansions released after the catalog was made. Also lists catalog entries not analysed on a device.
  expansions.py show <title>
      one catalog entry.

MASCHINE_MCP=http://<host>:3019/mcp overrides the endpoint (default http://maschine-plus.local:3019/mcp).
"""
import argparse, json, os, re, sys, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
URL = os.environ.get('MASCHINE_MCP', 'http://maschine-plus.local:3019/mcp')
# macOS 15 and later can keep a program off the local network; Apple's own Python is let through
LOCAL_NETWORK = ('On macOS, "No route to host" to a device that is on usually means the Local Network '
                 'setting (System Settings > Privacy & Security > Local Network) keeps this Python off the '
                 'network: allow the app you run it from there, or run the script with /usr/bin/python3.')


def catalog():
    return json.load(open(os.path.join(DATA, 'catalog.json')))


def mcp_call(tool, arguments):
    session, ident = [None], [0]

    def rpc(method, params=None, notification=False):
        body = {'jsonrpc': '2.0', 'method': method}
        if params is not None:
            body['params'] = params
        if not notification:
            ident[0] += 1
            body['id'] = ident[0]
        headers = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream'}
        if session[0]:
            headers['Mcp-Session-Id'] = session[0]
        req = urllib.request.Request(URL, json.dumps(body).encode(), headers)
        with urllib.request.urlopen(req, timeout=120) as resp:
            session[0] = resp.headers.get('Mcp-Session-Id') or session[0]
            text = resp.read().decode('utf-8', 'replace')
        if notification or not text.strip():
            return None
        if text.lstrip().startswith('{'):
            msg = json.loads(text)
        else:
            msg = [json.loads(l[5:]) for l in text.splitlines() if l.startswith('data:')][-1]
        if 'error' in msg:
            raise RuntimeError(msg['error'])
        return msg['result']

    rpc('initialize', {'protocolVersion': '2025-03-26', 'capabilities': {},
                       'clientInfo': {'name': 'maschine-plus-mcp', 'version': '1'}})
    rpc('notifications/initialized', notification=True)
    try:
        result = rpc('tools/call', {'name': tool, 'arguments': arguments})
    finally:  # end the session: the server keeps it for 30 minutes otherwise, and refuses new ones at 1024
        try:
            urllib.request.urlopen(urllib.request.Request(URL, method='DELETE',
                                                          headers={'Mcp-Session-Id': session[0]}), timeout=5)
        except Exception:
            pass
    text = ''.join(c.get('text', '') for c in result.get('content', []))
    return json.loads(text[text.find('{'):])


def account_products():
    """{title: product} from list_products, or exit with the reason."""
    try:
        d = mcp_call('list_products', {'wait_seconds': 30})
    except (urllib.error.URLError, OSError, ValueError, RuntimeError) as e:
        sys.exit(f'No product list from {URL} ({e}). Is MCP Server on (Settings > SYSTEM > ADVANCED)? '
                 'Use --offline to rank without the device.'
                 + (' ' + LOCAL_NETWORK if sys.platform == 'darwin' and 'No route to host' in str(e) else ''))
    state = d.get('store', {}).get('state')
    if state != 'ready':
        print(f'note: the store list is "{state}": only installed products are known '
              '(not_logged_in: log in on the device; no_internet: connect it).', file=sys.stderr)
    return {p['title']: p for p in d['products']}, state == 'ready'


def words(s):
    return set(re.findall(r'[a-z0-9&]+', (s or '').lower()))


def score(e, a):
    s = 0
    s += 3 * len({x.lower() for x in a.style} & set(e['styles']))
    s += 2 * len({x.lower() for x in a.mood} & set(e['moods']))
    if a.genre and any(a.genre.lower() in g.lower() for g in e['genres']):
        s += 2
    text = words(' '.join([e['title'], ' '.join(e['styles']), ' '.join(e['moods']), e.get('atmosphere') or '',
                           e.get('best_for') or '']))
    s += len(words(' '.join(a.words)) & text)
    return s


def line(e, extra=''):
    tempo = ''
    if e['tempos']:
        lo, hi = min(e['tempos']), max(e['tempos'])
        tempo = f", {lo:g}–{hi:g} BPM" if lo != hi else f", {lo:g} BPM"
    return (f"- {e['title']}: {', '.join(e['styles'])}; {', '.join(e['moods'])}{tempo}. "
            f"{e.get('best_for') or ''}{extra}")


def find(a):
    ranked = sorted(((score(e, a), e) for e in catalog()), key=lambda x: -x[0])
    ranked = [e for s, e in ranked if s > 0][:a.limit]
    if not ranked:
        sys.exit('No catalog entry matches. Try other styles or moods (references/moods.md lists them).')
    if a.offline:
        for e in ranked:
            print(line(e, f" {e['url']}"))
        return
    prods, ready = account_products()
    unowned = 'not owned' if ready else 'not installed (ownership unknown: the store list is not ready)'
    groups = {'installed': [], 'owned, not installed': [], unowned: []}
    for e in ranked:
        p = prods.get(e['title'])
        if p and p.get('installed'):
            groups['installed'].append(line(e))
        elif p:
            size = round((p.get('size') or 0) / 1e9, 1)
            groups['owned, not installed'].append(line(e, f" upid {p['upid']}, {size} GB"))
        elif not e.get('maschine_plus', True):
            groups.setdefault('not available for the Maschine+', []).append(line(e, f" {e['url']}"))
        else:
            groups[unowned].append(line(e, f" {e['url']}"))
    for g, items in groups.items():
        if items:
            print(f'{g}:')
            print('\n'.join(items))


def new(_a):
    known = {e['title'] for e in catalog()}
    other = set(json.load(open(os.path.join(DATA, 'other-products.json'))))
    prods, ready = account_products()
    unknown = sorted(t for t, p in prods.items() if t not in known and t not in other and p.get('category') != 'plugin')
    print('In the account, not in the catalog (check each on the shop: an expansion or another product?):')
    print('\n'.join(f'- {t}' for t in unknown) or '- none')
    if not ready:
        print('(store list not ready: only installed products were checked)')
    missing = [e['title'] for e in catalog() if not e['analysed']]
    print(f"Catalog entries without measured data: {', '.join(missing)}")


def show(a):
    t = ' '.join(a.title).lower()
    for e in catalog():
        if e['title'].lower() == t:
            print(json.dumps(e, indent=1, ensure_ascii=False))
            return
    sys.exit(f'Not in the catalog: {t}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    f = sub.add_parser('find')
    f.add_argument('--style', action='append', default=[])
    f.add_argument('--mood', action='append', default=[])
    f.add_argument('--genre')
    f.add_argument('--offline', action='store_true')
    f.add_argument('--limit', type=int, default=8)
    f.add_argument('words', nargs='*')
    sub.add_parser('new')
    s = sub.add_parser('show')
    s.add_argument('title', nargs='+')
    a = ap.parse_args()
    {'find': find, 'new': new, 'show': show}[a.cmd](a)


if __name__ == '__main__':
    main()
