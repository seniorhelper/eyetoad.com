# One-time registration for the Dec 28 2026 round: 3 posts, 2 money pages. Safe to re-run (every step checks first).
import re, json, html, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / '_build'))
from cardart import card_svg
rd = lambda p: (ROOT / p).read_text()
wr = lambda p, s: (ROOT / p).write_text(s)
POSTS = [
 dict(slug='google-business-profile-suspensions-december-2026', cat='local', catLabel='Local SEO', title='Google Business Profile Suspensions, Dec 2026: What We Know', label='SUSPENSION REPORTS', lines=['Suspended over Christmas?', 'Do not touch it yet.'],
      blurb='Reports of a rise in Business Profile suspensions began around December 23. What is confirmed, what is disputed, the three things to leave alone and how the single-form appeal works now.',
      search='google business profile suspended suspension december 2026 christmas appeal reinstatement evidence 60 minutes virtual office coworking address service area'),
 dict(slug='chatgpt-business-hub-claim-your-business', cat='ai', catLabel='AI search', title='ChatGPT Business Hub: How to Claim Your Business (2026)', label='CHATGPT BUSINESS HUB', lines=['ChatGPT has your profile.', 'Claim it.'],
      blurb='ChatGPT shows a profile for your business whether you claimed it or not. The steps, the four ways to verify, what the insights count and what claiming will not do.',
      search='chatgpt business hub claim business profile openai verify phone email dns shopify persona insights mentions website clicks business agent'),
 dict(slug='google-core-updates-november-december-2026', cat='strategy', catLabel='Strategy', title='Google Core Updates, Nov and Dec 2026: A Local Checklist', label='GOOGLE UPDATES', lines=['Two core updates, 39 days.', 'Check your own numbers.'],
      blurb='A core update ran November 10 to 24, another December 2 to 18, a spam update between them, and a January one is announced. A date checker and the 20-minute way to read your own numbers.',
      search='google core update december 2026 november 2026 january 2027 spam update search console compare dates local business rankings dropped'),
]
PAGES = [
 dict(path='/google-business-profile-reinstatement/', name='Google Business Profile Suspension Help', line='appeal or video verification worked with you until the profile is live, $350 one time; reason read from the appeals tool, evidence prepared before the 60-minute form, one complete appeal, additional review if denied; Google makes the decision, reinstatement not guaranteed'),
 dict(path='/chatgpt-ads-management/', name='ChatGPT Ads Management', line='ChatGPT ads setup and management through OpenAI Ads Manager: call and form tracking first, one service and one page, context hints and location targeting, a capped four-week test, a plain verdict; ad spend paid to OpenAI from its $25/day U.S. minimum (Dec 2026); fee quoted in writing per account; month to month, no guarantees'),
]
esc = lambda s: html.escape(html.unescape(s), quote=True)
def card(p):
    return f'''<article class="post-card rv" data-cat="{p['cat']}" data-search="{esc(p['search'])}">
<div class="pc-head pc-art">{card_svg(p['slug'], p['label'], p['lines'])}</div>
<div class="pc-top">
<div class="pc-meta"><span class="pc-cat cat-{p['cat']}">{p['catLabel']}</span><span class="pc-date">Dec 2026</span></div>
<h3><a href="/blog/{p['slug']}/">{esc(p['title'])}</a></h3>
<p>{esc(p['blurb'])}</p>
</div>
<div class="pc-foot"><span class="pc-read">Read More &rarr;</span></div>
</article>
'''
# 1. blog gateway
s = rd('blog/index.html')
first = s.index('<article class="post-card rv"')
fresh = [p for p in POSTS if f"/blog/{p['slug']}/" not in s]
s = s[:first] + ''.join(card(p) for p in fresh) + s[first:]
cards = re.findall(r'<article class="post-card rv"[\s\S]*?</article>', s)
n = len(cards) + 1  # plus the featured post
s = re.sub(r'<span><b>\d+</b> articles</span>', f'<span><b>{n}</b> articles</span>', s)
def fix(m):
    g = json.loads(m.group(1))
    for node in g['@graph']:
        if node['@type'] == 'ItemList':
            items = []
            for c in cards:
                a = re.search(r'<h3><a href="(/blog/[^"]+/)">([\s\S]*?)</a></h3>', c)
                if a: items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': html.unescape(re.sub(r'<[^>]+>', '', a.group(2))).strip(), 'url': 'https://eyetoad.com' + a.group(1)})
            node['numberOfItems'] = len(items); node['itemListElement'] = items
        if node['@type'] == 'Blog' and 'Thirty guides' in node.get('description', ''):
            node['description'] = node['description'].replace('Thirty guides, no fluff', 'Plain-English guides, no fluff')
    return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False, separators=(',', ':')) + '</script>'
s = re.sub(r'<script type="application/ld\+json">([\s\S]*?)</script>', fix, s, count=1)
wr('blog/index.html', s); print('gateway: +', len(fresh), 'cards; total', n)
# 2. feed
s = rd('blog/feed.xml'); fresh = [p for p in POSTS if f"/blog/{p['slug']}/" not in s]
items = ''.join(f"<item><title>{esc(p['title'])}</title><link>https://eyetoad.com/blog/{p['slug']}/</link><guid isPermaLink=\"true\">https://eyetoad.com/blog/{p['slug']}/</guid><description>{esc(p['blurb'])}</description><pubDate>Mon, 28 Dec 2026 08:00:00 -0700</pubDate><author>Zach Wennstedt</author></item>\n" for p in fresh)
if items:
    s = s.replace('<item>', items + '<item>', 1); s = re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>', '<lastBuildDate>Mon, 28 Dec 2026 08:00:00 -0700</lastBuildDate>', s)
wr('blog/feed.xml', s); print('feed +', len(fresh))
# 3. sitemap
s = rd('sitemap.xml'); add = []
for p in PAGES:
    if f"<loc>https://eyetoad.com{p['path']}</loc>" not in s: add.append(f"  <url><loc>https://eyetoad.com{p['path']}</loc><lastmod>2026-12-28</lastmod><priority>0.8</priority></url>")
for p in POSTS:
    if f"/blog/{p['slug']}/" not in s: add.append(f"  <url><loc>https://eyetoad.com/blog/{p['slug']}/</loc><lastmod>2026-12-28</lastmod><priority>0.6</priority></url>")
if add: s = re.sub(r'\n?</urlset>', '\n' + '\n'.join(add) + '\n</urlset>', s)
s = re.sub(r'(<loc>https://eyetoad\.com/blog/</loc><lastmod>)[^<]*', r'\g<1>2026-12-28', s)
wr('sitemap.xml', s); print('sitemap +', len(add))
# 4. llms.txt
s = rd('llms.txt'); nl = '\r\n' if '\r\n' in s else '\n'
anchor = '- [Google Ads Management](https://eyetoad.com/google-ads-management/)'
i = s.index(anchor); j = s.index('\n', i) + 1
key = ''.join(f"- [{p['name']}](https://eyetoad.com{p['path']}): {p['line']}{nl}" for p in PAGES if f"https://eyetoad.com{p['path']})" not in s)
s = s[:j] + key + s[j:]
blog = ''.join(f"- [{p['title']}](https://eyetoad.com/blog/{p['slug']}/): {p['blurb']}{nl}" for p in POSTS if f"/blog/{p['slug']}/" not in s)
s = re.sub(r'## Blog\r?\n', lambda m: m.group(0) + blog, s, count=1)
wr('llms.txt', s); print('llms.txt updated')
# 5. internal links from existing pages (each checked so a re-run adds nothing)
def link(f, find, add, marker):
    s = rd(f)
    if marker in s: return
    assert find in s, (f, find[:50]); wr(f, s.replace(find, add, 1)); print('linked from', f)
link('google-ads-management/index.html', 'Related: <a href="/seo-packages/">', 'Related: <a href="/chatgpt-ads-management/">ChatGPT ads management</a> &middot; <a href="/seo-packages/">', '/chatgpt-ads-management/')
link('blog/chatgpt-ads-local-business/index.html', 'start with <a href="/blog/seo-vs-google-ads-for-local-business/">SEO versus Google Ads for a local business</a>.</p>', 'start with <a href="/blog/seo-vs-google-ads-for-local-business/">SEO versus Google Ads for a local business</a>.</p>\n<p>If you would rather hand the test to someone, our <a href="/chatgpt-ads-management/">ChatGPT ads management</a> sets up the tracking, runs the capped test and reports booked jobs against spend.</p>', '/chatgpt-ads-management/')
link('google-business-profile-management/index.html', '<a href="/local-seo-denver/">Local SEO in our own market<small>', '<a href="/google-business-profile-reinstatement/">Profile suspended or stuck in verification?<small>What to do first, and our $350 appeal help</small></a>\n<a href="/local-seo-denver/">Local SEO in our own market<small>', '/google-business-profile-reinstatement/')
link('blog/google-business-profile-not-getting-calls/index.html', '<h2 id="s1">Is it really a calls problem?</h2>\n', '<h2 id="s1">Is it really a calls problem?</h2>\n<p>First rule out the simple case. If the profile no longer appears at all when you search your business name, it may be suspended, and that is a different job: see <a href="/google-business-profile-reinstatement/">what to do when a Google Business Profile is suspended</a>.</p>\n', '/google-business-profile-reinstatement/')
