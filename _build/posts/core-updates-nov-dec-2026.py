ART = '''<svg viewBox="0 0 420 270" role="img" aria-labelledby="cu-t cu-d"><title id="cu-t">Google update calendar, November 2026 to January 2027</title><desc id="cu-d">A timeline showing the November core update from November 10 to 24, the December core update from December 2 to 18, the December spam update on December 8 and 9, and a January 2027 core update that is announced but not started.</desc>
<style>.cu-l{font:700 11px Inter,system-ui,sans-serif;fill:#475467}.cu-b{font:800 12px Inter,system-ui,sans-serif;fill:#fff}.cu-n{font:800 12.5px Inter,system-ui,sans-serif;fill:#101828}.cu-dot{animation:cuMove 14s ease-in-out infinite}.cu-ln{}@keyframes cuMove{0%{transform:translate(0,0)}20%{transform:translate(92px,-14px)}42%{transform:translate(196px,22px)}64%{transform:translate(290px,4px)}84%,94%{transform:translate(376px,-8px)}100%{transform:translate(0,0)}}@media (prefers-reduced-motion:reduce){.cu-dot{animation:none;transform:translate(376px,-8px)}}</style>
<rect width="420" height="270" rx="12" fill="#F8FAFC"/>
<text x="20" y="28" class="cu-n">Google Search Status Dashboard</text>
<g><text x="22" y="56" class="cu-l">NOV</text><text x="158" y="56" class="cu-l">DEC</text><text x="318" y="56" class="cu-l">JAN 2027</text>
<line x1="20" y1="64" x2="400" y2="64" stroke="#D0D5DD" stroke-width="2"/><line x1="156" y1="58" x2="156" y2="150" stroke="#E4E7EC"/><line x1="316" y1="58" x2="316" y2="150" stroke="#E4E7EC"/></g>
<rect x="62" y="74" width="66" height="24" rx="6" fill="#2563EB"/><text x="70" y="90" class="cu-b">Core</text><text x="62" y="112" class="cu-l">Nov 10 to 24</text>
<rect x="162" y="74" width="84" height="24" rx="6" fill="#EA580C"/><text x="170" y="90" class="cu-b">Core</text><text x="162" y="112" class="cu-l">Dec 2 to 18</text>
<rect x="194" y="120" width="14" height="24" rx="4" fill="#DC2626"/><text x="214" y="137" class="cu-l">Spam, Dec 8 to 9</text>
<rect x="318" y="74" width="80" height="24" rx="6" fill="none" stroke="#7C3AED" stroke-width="2" stroke-dasharray="5 4"/><text x="326" y="91" style="font:800 11.5px Inter,system-ui,sans-serif;fill:#6D28D9">Announced</text>
<text x="20" y="176" class="cu-n">Your calls and clicks</text>
<path class="cu-ln" d="M22 222 C60 214,90 204,114 208 S170 250,218 244 S286 220,312 226 S370 210,398 214" fill="none" stroke="#101828" stroke-width="3" stroke-linecap="round"/>
<circle class="cu-dot" cx="22" cy="222" r="7" fill="#F97316" stroke="#fff" stroke-width="3"/>
<text x="20" y="258" class="cu-l">Which window does your change fall in?</text></svg>'''

BODY = '''<h2 id="s1">What Google ran, with dates</h2>
<p>Everything in this table comes from Google&rsquo;s own Search Status Dashboard, which lists each ranking update with a start date and a duration. Trade publications reported the same dates.</p>
<div class="bl-tw"><table><thead><tr><th scope="col">Update</th><th scope="col">Started</th><th scope="col">Finished</th><th scope="col">What Google said</th></tr></thead><tbody>
<tr><th scope="row">November 2026 core update</th><td>November 10</td><td>November 24</td><td>A regular core update.</td></tr>
<tr><th scope="row">December 2026 core update</th><td>December 2</td><td>December 18</td><td>Announced ahead of time on November 24. Aimed at how Google understands and ranks relevant content, including longer and more complex questions, and at results for people with personalization turned on.</td></tr>
<tr><th scope="row">December 2026 spam update</th><td>December 8</td><td>December 9</td><td>Ran entirely inside the core update&rsquo;s rollout.</td></tr>
<tr><th scope="row">January 2027 core update</th><td>Not started</td><td>&nbsp;</td><td>Announced December 16. No start date given.</td></tr>
</tbody></table></div>
<p>From the first day of the November update to the last day of the December one is 39 days. Two core updates and a spam update landed in that stretch, and a third core update is on the calendar.</p>
<p>One detail matters for anyone reading their own numbers: Google did not confirm that the December core update had started until December 16, two weeks after it began. If your traffic moved in early December and you could not find a reason, that is the likely one.</p>
<p>For the year, the dashboard shows four core updates (March, May, November, December) and five spam updates (March, June, August, September, December). We covered the September one in <a href="/blog/google-september-2026-spam-update/">our spam update checklist</a>.</p>

<h2 id="s2">Find which window your change falls in</h2>
<p>Pick the date your calls, form leads or traffic changed. The tool tells you which update was rolling out that day, if any. It runs in your browser and sends nothing anywhere.</p>
<div class="bl-tool" id="cu-tool">
<label for="cu-date">The date things changed</label>
<input type="date" id="cu-date" min="2026-10-15" max="2027-01-31" value="2026-12-05">
<p class="out" id="cu-out" aria-live="polite"></p>
</div>
<p>A date that lands inside a window is a lead, not a verdict. December is also when many service businesses see fewer searches for seasonal reasons, and when offices close. The next section separates the two.</p>

<h2 id="s3">Read your own numbers before you read anyone&rsquo;s opinion</h2>
<p>You will see a lot of charts this month showing which kinds of sites won and lost. They describe averages across thousands of sites. Your business is one site. Twenty minutes in two free tools tells you more.</p>
<ol>
<li><b>Open Search Console, then Performance.</b> Set the date range to Compare. Use November 25 to December 1 (the quiet week between the two core updates) against December 19 to December 25 (the first week after). Then compare the same December week to last year.</li>
<li><b>Look at pages, not the total.</b> Sort by the change in clicks. A core update usually moves some pages and leaves others alone. If every page dropped by the same share, think season or tracking before you think Google.</li>
<li><b>Look at queries.</b> Did you lose the searches that bring customers (&ldquo;water heater repair Arvada&rdquo;) or the ones that bring readers (&ldquo;how long does a water heater last&rdquo;)? Losing reader traffic rarely costs a local business a call.</li>
<li><b>Check the map separately.</b> Your Google Business Profile has its own Performance screen: calls, direction requests, website clicks. The local pack runs on different signals than the regular results. A site can dip while the map holds steady, and the map is where most local calls start.</li>
<li><b>Check the phone.</b> If booked jobs did not change, rankings moved without costing you anything yet. Note it and keep watching.</li>
</ol>
<p>If you are not sure the data is trustworthy, start with <a href="/blog/is-my-seo-working/">the nine signs SEO is working</a> and <a href="/blog/call-tracking-local-seo/">call tracking that does not hurt local SEO</a>.</p>

<h2 id="s4">What the December update was aimed at</h2>
<p>Google described two targets. The first was relevance for longer, more complex questions. The second was better results for people who have personalization turned on.</p>
<p>For a local service business, the first one is the useful clue. People increasingly type a whole situation: the problem, the town, the timing, the budget. A page that answers the long version in plain sentences has more to match than a page that repeats a keyword. In practice that means each service page should say what the job is, where you do it, what it usually costs, how soon you can come and what happens on the visit.</p>
<p>The second target means two people in the same town can see different results. A single check from your office is one person&rsquo;s view. Use Search Console averages across many searchers, not a screenshot.</p>
<p>Google gave no new instructions with this update. Its standing guidance still applies: there may be nothing specific to fix after a drop, pages can recover between core updates, and the content it wants to reward is written for people first.</p>

<h2 id="s5">What not to do this week</h2>
<ul>
<li><b>Do not rewrite pages that still bring calls.</b> Check each page&rsquo;s numbers first.</li>
<li><b>Do not delete content in bulk.</b> Removing pages that had links or traffic can turn a dip into a hole.</li>
<li><b>Do not change your business name, categories or address on your profile to chase a ranking.</b> Reports of a rise in profile suspensions began around December 23. We wrote up <a href="/blog/google-business-profile-suspensions-december-2026/">what is confirmed and what is not</a>.</li>
<li><b>Do not buy a &ldquo;recovery package.&rdquo;</b> Nobody outside Google can promise a recovery. <a href="/blog/guaranteed-seo-red-flag/">Here is what to ask instead</a>.</li>
<li><b>Do not make three big changes at once.</b> You will not know which one helped.</li>
</ul>

<h2 id="s6">What to do before the January update starts</h2>
<p>The January 2027 update is announced with no date. That gives you a short, quiet window to set a baseline.</p>
<ol>
<li><b>Export today&rsquo;s numbers.</b> Search Console clicks by page and by query for the last 28 days, and your profile&rsquo;s calls and direction requests. Save the file with the date in the name.</li>
<li><b>Write down the five searches that matter most</b> and where you show for each, in the regular results and in the map.</li>
<li><b>Fix what is plainly broken.</b> Dead phone links, forms that do not send, pages that load slowly on a phone. These help no matter what Google does.</li>
<li><b>Finish your thinnest money page.</b> Add the price range, the towns, the steps of the job and two real photos.</li>
<li><b>Ask for reviews this week.</b> Fresh reviews help the map and help people choose you. <a href="/blog/how-to-get-more-google-reviews/">How to ask without being annoying</a>.</li>
</ol>
<p>When January&rsquo;s update finishes, run the same comparison with the same file. You will know in ten minutes whether anything changed for you.</p>

<h2 id="s7">When a drop is worth acting on</h2>
<p>Act when three things are true together: the customer searches fell (not the reader searches), the drop is still there two weeks after the rollout finished, and calls or booked jobs fell with it. At that point the pages that lost ground need real work: a clearer answer, proof, prices, better internal links. That is the kind of work described in <a href="/blog/why-is-my-competitor-outranking-me/">why a competitor outranks you</a>.</p>
<p>If only one of the three is true, write it down and check again in two weeks.</p>'''

SCRIPT = r'''(function(){var i=document.getElementById('cu-date'),o=document.getElementById('cu-out');if(!i||!o)return;var W=[['2026-11-10','2026-11-24','the November 2026 core update (November 10 to 24)'],['2026-12-02','2026-12-18','the December 2026 core update (December 2 to 18)']];function f(){var v=i.value;if(!v){o.textContent='Pick a date.';return;}var hit=[];for(var k=0;k<W.length;k++){if(v>=W[k][0]&&v<=W[k][1])hit.push(W[k][2]);}if(v>='2026-12-08'&&v<='2026-12-09')hit.push('the December 2026 spam update (December 8 to 9)');var t;if(hit.length){t='That date falls inside '+hit.join(' and ')+'. Compare the week before the window with the week after it, page by page, before changing anything.';}else if(v>'2026-11-24'&&v<'2026-12-02'){t='That date is in the quiet week between the two core updates. Look first at season, tracking changes and anything you changed on the site or profile that week.';}else if(v>'2026-12-18'&&v<='2026-12-31'){t='That date is after the December core update finished. Holiday search patterns are the first thing to rule out: compare with the same week last year.';}else if(v>='2027-01-01'){t='That date is in January 2027. Google has announced a January core update but, as of December 28, 2026, had not started it. Check the Search Status Dashboard for a start date.';}else{t='No confirmed Google ranking update was rolling out that day. Look at season, tracking, site changes and your Google Business Profile before you look at Google.';}o.textContent=t;}i.addEventListener('input',f);i.addEventListener('change',f);f();})();'''

POST = dict(
  slug='google-core-updates-november-december-2026', date='2026-12-28', date_text='December 28, 2026', read=8, section='Strategy',
  title='Google Core Updates, Nov and Dec 2026: A Local Checklist',
  description='Two Google core updates and a spam update ran between November 10 and December 18, 2026, with another due in January. How to read your own numbers.',
  crumb='Google core updates, Nov and Dec 2026',
  eyebrow='Google updates &middot; Local business',
  h1='Two core updates in 39 days. <em>Check your own numbers first.</em>',
  lede='A third is announced for January. Here is what ran, when, and how to tell if it touched you.',
  hero_bg='linear-gradient(180deg,#F5F8FF,#FFF7ED)', hero_acc='#C2410C', art=ART,
  key='Google ran a core update from November 10 to 24, 2026, another from December 2 to 18, and a spam update on December 8 and 9. It has announced a January 2027 core update with no start date. A local business should compare the week before each window with the week after it in Search Console, check Google Business Profile calls separately, and change nothing on pages that still bring calls.',
  toc=['What Google ran, with dates', 'Find which window your change falls in', 'Read your own numbers first', 'What the December update was aimed at', 'What not to do this week', 'What to do before the January update', 'When a drop is worth acting on'],
  body=BODY, script=SCRIPT,
  cta=('Want a second pair of eyes on the numbers?', 'Send us your site and we will tell you which pages moved, whether it cost you calls, and what we would fix first. The audit is free.', 'Get a free SEO audit', '/free-seo-audit/'),
  faq=[
    ('When was the Google December 2026 core update?', 'It started on December 2, 2026 and finished on December 18, 2026, about 16 days. Google announced it in advance on November 24 and confirmed on December 16 that it had begun on December 2.'),
    ('How many Google core updates were there in 2026?', 'Google&rsquo;s Search Status Dashboard lists four: March, May, November and December. It also lists five spam updates, in March, June, August, September and December.'),
    ('Is there a January 2027 core update?', 'Google announced one on December 16, 2026. As of December 28, 2026 it had not started and no start date had been given.'),
    ('Do core updates change Google Maps rankings?', 'The local pack and Google Maps run on their own signals, mainly relevance, distance and prominence. A core update can move your website in the regular results without moving your map position. Check your Business Profile performance separately from Search Console.'),
    ('My traffic dropped in December. Was it the update?', 'Maybe. Check whether the date falls inside an update window, then compare the same week last year, because many service searches slow down over the holidays. If only informational searches fell and calls held steady, it has not cost you anything yet.'),
    ('How do I recover from a core update?', 'Google says there may be nothing specific to fix. Improve the pages that lost customer searches: answer the full question, show prices and proof, and keep the page fast on a phone. Recovery often shows at a later update, and nobody can guarantee it.'),
  ],
  sources=[
    ('Google Search Status Dashboard: ranking history', 'https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history', 'start dates and durations for every 2026 update'),
    ('Search Engine Land: December 2026 core update rollout is now complete', 'https://searchengineland.com/google-december-2026-core-update-rollout-is-now-complete-504537', 'dates and Google&rsquo;s stated focus'),
    ('Search Engine Roundtable: December 2026 core update began rolling out two weeks ago', 'https://www.seroundtable.com/google-december-2026-core-update-42666.html', 'the late confirmation and the spam update overlap'),
    ('Search Engine Journal: Google announces December 2026 core update ahead of rollout', 'https://www.searchenginejournal.com/google-december-2026-core-update/598760/', 'the advance announcement'),
  ],
  more=[('Is my SEO working? 9 signs', '/blog/is-my-seo-working/', 'What to check before rankings move'), ('Denver local rankings 2026', '/blog/denver-local-ranking-changes-2026/', 'What moved the map pack this year'), ('Track AI search traffic and leads', '/blog/track-ai-search-traffic-and-leads/', 'GA4 and Search Console setup')],
)
