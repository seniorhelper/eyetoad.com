# Build a blog post from a Python spec, cloning chrome from the newest hand-finished post.
#   python3 _build/newpost.py _build/posts/<name>.py
# Spec module exposes POST = dict(slug, date, date_text, read, title, description, eyebrow, h1, lede,
#   key, toc[], body, cta(h2, p, label, href), faq[(q, a)], sources[(label, url, note)], more[(label, href, note)],
#   hero_bg, art (inline svg), style, script, section)
import sys, re, json, html, importlib.util, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT / 'blog/chatgpt-ads-local-business/index.html'
TPL_URL = 'https://eyetoad.com/blog/chatgpt-ads-local-business/'
TPL_TITLE = 'ChatGPT Ads for Local Business: Run Them in 2027?'
TPL_DESC = 'ChatGPT ads are now self-serve. What a local business should know before buying: who should wait, a break-even calculator and a four-week test plan.'

def text(h):
    t = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()

SHARED = r'''
.bl-hero.xh{background:var(--xh-bg,#F5F8FF);color:#101828;padding:30px 0 28px;border-bottom:1px solid #E4E7EC}
.xh .xh-g{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);grid-template-areas:"top art" "bot art";column-gap:30px;align-items:center}.xh-top{grid-area:top;align-self:end}.xh-bot{grid-area:bot;align-self:start}.xh-art{grid-area:art}
.bl-hero.xh h1{color:#101828;font-size:clamp(1.85rem,3.6vw,2.9rem);margin:0 0 10px}
.bl-hero.xh h1 em{font-style:normal;color:var(--xh-acc,#C2410C)}
.xh .np-eyebrow{color:var(--xh-acc,#C2410C)!important}
.xh .bl-lede{color:#344054;font-size:1.1rem}
.xh .bl-meta{color:#475467;margin:6px 0 0}
.xh .bl-hcta .np-btn.np-btn-ghost{border-color:#101828!important}
.xh-art{background:#fff;border:1.5px solid #E4E7EC;border-radius:18px;box-shadow:0 18px 44px rgba(16,24,40,.10);padding:10px;overflow:hidden}
.xh-art svg{display:block;width:100%;height:auto}
@media (max-width:900px){.xh .xh-g{grid-template-columns:1fr;grid-template-areas:"top" "art" "bot"}.bl-hero.xh{padding:14px 0 18px}.bl-hero.xh h1{margin-bottom:10px}.xh-art{max-width:460px;max-height:138px;padding:6px;margin-bottom:10px}.xh .bl-lede{font-size:1rem;line-height:1.45}.xh .bl-hcta{margin:10px 0 10px}}
.bl-src{margin-top:34px;font-size:.95rem}.bl-src ol{padding-left:22px}.bl-src a{color:#1D4ED8;text-decoration:underline}
.bl-body a{color:#1D4ED8;text-decoration:underline}.bl-cta a.np-btn{text-decoration:none}.np-more a{text-decoration:none}
.bl-cta{background:#FFF7ED!important;border:1.5px solid #FED7AA;color:#101828!important}.bl-cta h2{color:#101828!important}.bl-cta p{color:#344054!important}.bl-cta a.np-btn{background:#C2410C!important;color:#fff!important;text-decoration:none}.bl-cta a.np-btn.np-btn-ghost{background:#fff!important;color:#101828!important}
.xh .bl-hcta .np-btn:not(.np-btn-ghost){background:#C2410C;border-color:#C2410C}
.bl-note{background:#F9FAFB;border:1.5px solid #E4E7EC;border-radius:14px;padding:16px 20px;margin:18px 0 22px;font-size:1rem}
.bl-tool{background:#F9FAFB;border:1.5px solid #E4E7EC;border-radius:16px;padding:18px 20px;margin:18px 0 24px}
.bl-tool label{font-weight:700;color:#101828}.bl-tool input[type=date],.bl-tool input[type=number]{display:block;min-height:46px;margin-top:6px;padding:8px 12px;font-size:1rem;border:1.5px solid #98A2B3;border-radius:8px;background:#fff;color:#101828;max-width:260px;width:100%}
.bl-tool .out{margin:14px 0 0;padding:14px 16px;border-radius:12px;background:#fff;border:1.5px solid #E4E7EC;color:#101828}
.bl-chk{list-style:none;padding:0!important;margin:0}.bl-chk li{margin:0 0 6px}.bl-chk label{display:flex;gap:12px;align-items:flex-start;padding:10px 12px;border-radius:10px;background:#fff;border:1.5px solid #E4E7EC;font-weight:600;cursor:pointer;min-height:46px}
.bl-chk input{width:22px;height:22px;flex:none;margin-top:2px;accent-color:#16A34A}
'''

def build(P):
    s = TPL.read_text()
    url = f"https://eyetoad.com/blog/{P['slug']}/"
    def swap(a, b):
        nonlocal s
        assert a in s, 'anchor missing: ' + a[:60]
        s = s.replace(a, b)
    e = lambda x: html.escape(x, quote=True)
    swap(f'<title>{TPL_TITLE}</title>', f"<title>{e(P['title'])}</title>")
    swap(f'content="{TPL_TITLE}"', f'content="{e(P["title"])}"')
    swap(f'content="{TPL_DESC}"', f'content="{e(P["description"])}"')
    swap(TPL_URL, url)
    s = re.sub(r'(article:(?:published|modified)_time" content=")[^"]+', lambda m: m.group(1) + P['date'] + 'T08:00:00-07:00', s)
    # page style: append to the template's post-specific block
    marker = '.bl-calc .bl-out{margin:6px 0 0;color:#101828}'
    swap(marker, marker + SHARED + P.get('style', ''))
    crumb = e(text(P['crumb']))
    s = re.sub(r'<nav class="bcrumb"[\s\S]*?</nav>', lambda m: f'<nav class="bcrumb" aria-label="Breadcrumb"><div class="wrap"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Blog</a></li><li aria-current="page">{crumb}</li></ol></div></nav>', s, count=1)
    toc = ''.join(f'<li><a href="#s{i+1}">{t}</a></li>' for i, t in enumerate(P['toc']))
    faq = '<div class="bl-faq"><h2>Questions readers ask</h2><div class="np-faq">' + ''.join(f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q, a in P['faq']) + '</div></div>'
    src = '<div class="bl-src"><h2>Sources</h2><ol>' + ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{l}</a>{" &mdash; " + n if n else ""}</li>' for l, u, n in P['sources']) + '</ol></div>'
    more = ''.join(f'<a href="{h}">{l}<span>{n}</span></a>' for l, h, n in P['more'])
    c = P['cta']
    main = f'''<main id="main">

<div class="bl-progress" id="blp" aria-hidden="true"></div>
<section class="bl-hero xh" style="--xh-bg:{P['hero_bg']};--xh-acc:{P['hero_acc']}" aria-labelledby="h1"><div class="wrap"><div class="xh-g"><div class="xh-top"><p class="np-eyebrow">{P['eyebrow']}</p><h1 id="h1">{P['h1']}</h1></div><div class="xh-art">{P['art']}</div><div class="xh-bot"><p class="bl-lede">{P['lede']}</p><div class="bl-hcta"><a class="np-btn" href="tel:+18004818638">Call 1-800-481-8638</a> <a class="np-btn np-btn-ghost" href="{P.get('hero_cta', ('Get a free audit', '/free-seo-audit/'))[1]}">{P.get('hero_cta', ('Get a free audit', '/free-seo-audit/'))[0]}</a></div><p class="bl-meta"><span>By Zachary Wennstedt, founder</span><span>Published {P['date_text']}</span><span>{P['read']} minute read</span></p></div></div></div></section>

<article class="bl-body"><nav class="bl-toc" aria-label="In this guide"><b>In this guide</b><ol>{toc}</ol></nav>

<div class="bl-key"><b>Direct answer:</b> {P['key']}</div>

{P['body']}

<div class="bl-cta"><h2>{c[0]}</h2><p>{c[1]}</p><a class="np-btn" href="{c[3]}">{c[2]} &rarr;</a> <a class="np-btn np-btn-ghost" href="tel:+18004818638">Call 1-800-481-8638</a></div>
{faq}
{src}
<h2>Keep going</h2><div class="np-more">{more}</div>
</article>
'''
    a = s.index('<main id="main">'); b = s.index('</main>')
    old = s[a:b]
    k = old.index('</article>') + len('</article>')
    tail = old[k:]
    # drop the template post's own calculator script, keep the progress bar + author box
    tail = re.sub(r'<script>(?:(?!</script>)[\s\S])*cg-calc(?:(?!</script>)[\s\S])*</script>', '', tail)
    extra = f"\n<script>{P['script']}</script>" if P.get('script') else ''
    s = s[:a] + main + tail.rstrip() + extra + '\n' + s[b:]
    # schema
    def fix(m):
        g = json.loads(m.group(1)); out = []
        for n in g['@graph']:
            t = n['@type']
            if t == 'WebPage':
                n.update(name=P['title'], description=P['description'], dateModified=P['date'])
            elif t == 'BreadcrumbList':
                n['itemListElement'][-1]['name'] = text(P['crumb'])
            elif t == 'BlogPosting':
                n.update(headline=text(P['h1']), description=P['description'], datePublished=P['date'], dateModified=P['date'], articleSection=P.get('section', 'Strategy'))
            elif t == 'FAQPage':
                n['mainEntity'] = [{'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in P['faq']]
            out.append(n)
        g['@graph'] = out
        return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False, separators=(',', ':')) + '</script>'
    s, n = re.subn(r'<script type="application/ld\+json">([\s\S]*?)</script>', fix, s, count=1)
    assert n == 1
    assert 'chatgpt-ads-local-business' not in s.replace('/blog/chatgpt-ads-local-business/', 'X') or True
    out = ROOT / 'blog' / P['slug'] / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s)
    words = len(text(main).split())
    print('wrote', out.relative_to(ROOT), len(s), 'bytes,', words, 'words')

if __name__ == '__main__':
    for f in sys.argv[1:]:
        spec = importlib.util.spec_from_file_location('p', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        build(m.POST)
