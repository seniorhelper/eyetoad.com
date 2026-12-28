// /chatgpt-ads-management/  targets: chatgpt ads management, chatgpt ads agency, chatgpt advertising for local business, openai ads management.
// Why this page exists (Dec 28 2026): OpenAI's self-serve Ads Manager is open to U.S. businesses, agencies began launching management
// offers in Nov 2026, and the site had a blog post on the channel but no service page. No ChatGPT ads price is on /seo-packages/ yet,
// so this page quotes per account and shows the published Google/Facebook ad prices for reference only. Add a menu line, then update here.
// Platform facts are as of December 2026 and change often: recheck minimum budget, plans that see ads and targeting before editing.
import { heroCss, hero } from './hero-light.mjs';
const p = 'ca';
const art = `<svg viewBox="0 0 420 266" role="img" aria-labelledby="ca-art-t ca-art-d"><title id="ca-art-t">Where a ChatGPT ad appears</title><desc id="ca-art-d">A chat question about a leaking water heater, an answer, and below the answer a separate card labeled Sponsored with a business name and a call button.</desc>
<style>.ca-q{font:600 12px Inter,system-ui,sans-serif;fill:#fff}.ca-n{font:800 13px Inter,system-ui,sans-serif;fill:#101828}.ca-a{font:600 11.5px Inter,system-ui,sans-serif;fill:#475467}.ca-sp{font:800 9.5px Inter,system-ui,sans-serif;fill:#6D28D9;letter-spacing:.1em}
.ca-l1,.ca-l2,.ca-l3{transform-origin:28px 0;animation:caL 13s ease-in-out infinite}.ca-l2{animation-delay:.5s}.ca-l3{animation-delay:1s}
.ca-ad{animation:caA 13s ease-in-out infinite}.ca-tap{animation:caT 13s ease-in-out infinite;opacity:0}
@keyframes caL{0%,70%{transform:scaleX(1)}76%,80%{transform:scaleX(0)}90%,100%{transform:scaleX(1)}}
@keyframes caA{0%,70%{opacity:1;transform:translateY(0)}76%,86%{opacity:0;transform:translateY(16px)}96%,100%{opacity:1;transform:translateY(0)}}
@keyframes caT{0%,18%{opacity:0;transform:scale(.7)}26%{opacity:.9;transform:scale(1)}40%,100%{opacity:0;transform:scale(1.7)}}
@media (prefers-reduced-motion:reduce){.ca-l1,.ca-l2,.ca-l3,.ca-ad{animation:none}.ca-tap{animation:none}}</style>
<rect width="420" height="266" rx="14" fill="#FAF8FF"/>
<rect x="120" y="14" width="284" height="30" rx="15" fill="#101828"/><text x="136" y="33" class="ca-q">Water heater leaking in Arvada. Who do I call?</text>
<rect x="16" y="52" width="388" height="44" rx="14" fill="#fff" stroke="#E4E7EC" stroke-width="1.5"/>
<rect class="ca-l1" x="28" y="63" width="330" height="8" rx="4" fill="#D0D5DD"/><rect class="ca-l2" x="28" y="78" width="250" height="8" rx="4" fill="#E4E7EC"/>
<g transform="translate(0,-36)"><g class="ca-ad"><rect x="16" y="140" width="388" height="92" rx="14" fill="#fff" stroke="#7C3AED" stroke-width="2"/>
<text x="30" y="160" class="ca-sp">SPONSORED</text>
<rect x="30" y="170" width="46" height="46" rx="10" fill="#EDE9FE"/><path d="M44 206v-18l9-8 9 8v18z" fill="#6D28D9"/>
<text x="88" y="186" class="ca-n">Your Business Name</text><text x="88" y="204" class="ca-a">Same-day water heater repair &#183; Arvada</text>
<rect x="300" y="174" width="90" height="38" rx="10" fill="#C2410C"/><text x="321" y="198" style="font:800 13px Inter,system-ui,sans-serif;fill:#fff">Call now</text>
<circle class="ca-tap" cx="345" cy="193" r="24" fill="none" stroke="#C2410C" stroke-width="3" style="transform-origin:345px 193px"/></g>
<rect x="16" y="244" width="120" height="42" rx="10" fill="#fff" stroke="#E4E7EC" stroke-width="1.5"/><text x="28" y="262" class="ca-a">Click tracked</text><circle cx="118" cy="265" r="7" fill="#16A34A"/>
<rect x="150" y="244" width="120" height="42" rx="10" fill="#fff" stroke="#E4E7EC" stroke-width="1.5"/><text x="162" y="262" class="ca-a">Call tracked</text><circle cx="252" cy="265" r="7" fill="#16A34A"/>
<rect x="284" y="244" width="120" height="42" rx="10" fill="#fff" stroke="#E4E7EC" stroke-width="1.5"/><text x="296" y="262" class="ca-a">Job counted</text><circle cx="386" cy="265" r="7" fill="#16A34A"/></g></svg>`;

export default {
  path: '/chatgpt-ads-management/',
  prefix: p,
  date: '2026-12-28',
  title: 'ChatGPT Ads Management | Setup, Tracking & a Capped Test',
  description: 'ChatGPT ads management for local and service businesses: account setup, call and form tracking, a capped four-week test and a straight verdict. Month to month.',
  crumbs: [['Services', 'https://eyetoad.com/services/']],
  h1: 'ChatGPT ads management',
  heroHtml: hero(p, {
    eyebrow: 'ChatGPT ads management &middot; Month to month',
    h1: 'Your customers ask ChatGPT. <em>Show up under the answer.</em>',
    kick: 'ChatGPT now sells an ad slot there. We set it up, track every call, cap the test and tell you straight whether it paid.',
    cta2: ['Plan a test budget', '#ca-plan'],
    art,
  }),
  capsule: 'Eye To Ad Media sets up and manages ChatGPT ads for local and service businesses through OpenAI&rsquo;s self-serve Ads Manager. We install call and form tracking first, build one campaign around one service, run a capped four-week test, and report booked jobs against spend. Ad spend is paid to OpenAI and starts at its $25 daily minimum for U.S. accounts as of December 2026. Our fee is quoted in writing before work starts, plans run month to month, and no lead count or return is guaranteed.',
  sections: [
    `<div class="k-chip">How we run it</div>
<h2 class="k-h" id="ca-h2a">A new channel deserves <em>a small, honest test.</em></h2>
<ol class="ca-steps">
<li><b>Tracking first.</b> A tracking number, tagged links, and OpenAI&rsquo;s pixel or Conversions API, each tested with a real call and a real form before a dollar is spent. If we cannot tell which click called, we do not launch.</li>
<li><b>One service, one page.</b> We pick the job with a clear problem and a healthy margin, and point the ad at a page built for it: service, towns, price range, proof and a phone button at the top.</li>
<li><b>Set up for how this platform matches ads.</b> There are no keywords to buy. The ad is matched to the topic of the conversation, guided by context hints we write, and narrowed by location down to the areas you actually drive to.</li>
<li><b>A capped four-week test.</b> You approve a daily budget and a total before launch, plus the number that would make us stop early.</li>
<li><b>A verdict in plain English.</b> What was spent, how many calls and forms came in, what each cost, how many became jobs, and our recommendation: scale it, change it or turn it off.</li>
</ol>
<p class="k-p">The work is led by founder Zach Wennstedt, who has run Eye To Ad Media since 2012 and spent years managing sales teams for home-services companies. A lead only counts when it books.</p>`,

    `<section class="k-sec k-sec-off" aria-labelledby="ca-h2b"><div class="wrap">
<div class="k-chip">The platform, in plain terms</div>
<h2 class="k-h" id="ca-h2b">What you are buying, <em>as of December 2026.</em></h2>
<div class="px-scroll"><table class="px-tbl">
<caption class="px-cap">OpenAI changes this platform often. What your own Ads Manager shows is the final word.</caption>
<thead><tr><th scope="col">Question</th><th scope="col">Answer</th></tr></thead>
<tbody>
<tr><th scope="row">Who sees the ads</th><td>Signed-in adults on ChatGPT&rsquo;s Free and Go plans. Paid plans such as Plus and Pro do not show ads.</td></tr>
<tr><th scope="row">Where they appear</th><td>Below the answer, labeled, and separate from it. OpenAI says ads do not influence what ChatGPT answers.</td></tr>
<tr><th scope="row">How ads are matched</th><td>By the topic of the conversation. You add context hints and a location. There are no exact-match keywords.</td></tr>
<tr><th scope="row">Location targeting</th><td>Country, and in the U.S. down to state, market and ZIP code where available.</td></tr>
<tr><th scope="row">How you pay</th><td>Per click or per 1,000 views. OpenAI publishes no rate card and suggests starting click bids of $3 to $5.</td></tr>
<tr><th scope="row">Minimum budget</th><td>$25 a day for U.S. accounts. Daily spend is averaged, so a single day can run higher.</td></tr>
<tr><th scope="row">What you can measure</th><td>Views, clicks, spend and conversions, through a pixel or the Conversions API. Conversions can take a day or two to show.</td></tr>
<tr><th scope="row">What you cannot see</th><td>The conversations. Advertisers get totals, never the chats.</td></tr>
</tbody></table></div>
<p class="k-p">An ad is not a recommendation. Buying a placement does not make ChatGPT name your business in its answer. That is earned separately, and it is covered in <a href="/blog/how-to-get-cited-by-chatgpt/">how to get cited by ChatGPT</a>. Claiming your free profile is a separate job too: see <a href="/blog/chatgpt-business-hub-claim-your-business/">ChatGPT Business Hub</a>.</p>
</div></section>`,

    `<section class="k-sec" aria-labelledby="ca-h2c" id="ca-plan"><div class="wrap">
<div class="k-chip">Test budget planner</div>
<h2 class="k-h" id="ca-h2c">What would a four-week test <em>cost, and need to return?</em></h2>
<p class="k-p">Use your own numbers. The click prices start at OpenAI&rsquo;s suggested $3 to $5 range. This is arithmetic, not a forecast, and it runs in your browser.</p>
<div class="ca-tool" id="ca-tool">
<div class="ca-in">
<label>Daily budget ($, minimum 25)<input type="number" id="ca-b" value="25" min="25" step="5" inputmode="decimal"></label>
<label>Days to run<input type="number" id="ca-d" value="28" min="7" max="90" inputmode="numeric"></label>
<label>Cost per click, low ($)<input type="number" id="ca-c1" value="3" min="0.5" step="0.5" inputmode="decimal"></label>
<label>Cost per click, high ($)<input type="number" id="ca-c2" value="5" min="0.5" step="0.5" inputmode="decimal"></label>
<label>Clicks that call or fill a form (out of 100)<input type="number" id="ca-l" value="4" min="0" max="100" inputmode="decimal"></label>
<label>Leads that become jobs (out of 10)<input type="number" id="ca-j" value="2" min="0" max="10" inputmode="decimal"></label>
<label>Profit on one average job ($)<input type="number" id="ca-p" value="500" min="0" step="50" inputmode="decimal"></label>
</div>
<p class="ca-out" id="ca-out" aria-live="polite"></p>
</div>
<p class="k-p">If the planner says the test cannot pay at your margins, believe it. A better page or a faster callback usually moves those numbers more than a new ad channel does.</p>
</div></section>`,

    `<section class="k-sec k-sec-off" aria-labelledby="ca-h2d" id="ca-price"><div class="wrap">
<div class="k-chip">Pricing</div>
<h2 class="k-h" id="ca-h2d">Our fee is quoted in writing <em>before any work starts.</em></h2>
<p class="k-p">ChatGPT ads are new enough that accounts differ a lot, so we quote each one after a short call instead of publishing a number we would have to change. For reference, these are the ad prices already on our <a href="/seo-packages/">service menu</a>:</p>
<div class="px-scroll"><table class="px-tbl">
<caption class="px-cap">Published prices as of December 2026. Ad spend is always separate and paid to the platform.</caption>
<thead><tr><th scope="col">Service</th><th scope="col">Price</th></tr></thead>
<tbody>
<tr><th scope="row">ChatGPT ads setup and management</th><td>Quoted per account, in writing</td></tr>
<tr><th scope="row">Google Ads setup</th><td>$750, one time</td></tr>
<tr><th scope="row">Google Ads management</th><td>$500 a month, or 15% of ad spend if higher</td></tr>
<tr><th scope="row">Facebook + Instagram ads management</th><td>$500 a month, or 15% of spend if higher</td></tr>
<tr><th scope="row">Call tracking</th><td>$150, plus $30 a month</td></tr>
<tr><th scope="row">Ad account audit</th><td>$350</td></tr>
</tbody></table></div>
<p class="k-p">Plans run month to month and renew until you cancel with 30 days&rsquo; written notice. All sales are final; the details are in our <a href="/purchase-terms/">purchase terms</a>.</p>
<div class="k-grid2" style="margin-top:26px">
<div class="k-card"><h3 class="k-h3">A good fit</h3><p>You already answer the phone fast and can tell where calls come from. Google Ads or the map already brings you work, and you want to test the next channel with money you can afford to lose. You sell a service people describe as a problem: a leak, a cracked windshield, a roof after hail.</p></div>
<div class="k-card"><h3 class="k-h3">Wait for now</h3><p>Calls go to voicemail in business hours. Your Google Business Profile is half filled in. There is no page for the service you want to advertise. Or your topic is a sensitive health, legal or financial one. Each of those is cheaper to fix than a new ad channel, and we will say so on the call.</p></div>
</div>
</div></section>`,
  ],
  faqH2: 'About ChatGPT ads management.',
  faq: [
    { q: 'What does ChatGPT ads management include?', a: 'Tracking for calls and forms, account and campaign setup in OpenAI&rsquo;s Ads Manager, ad writing, context hints and location targeting, a capped four-week test, weekly tuning and a plain monthly report that ends with a recommendation to scale, change or stop.' },
    { q: 'How much do ChatGPT ads cost?', a: 'As of December 2026 OpenAI lists a minimum daily budget of $25 for U.S. accounts and suggests starting click bids of $3 to $5. There is no fixed rate card. Ad spend is paid to OpenAI and is separate from our fee, which we quote in writing before work starts.' },
    { q: 'Can a small local business run ChatGPT ads?', a: 'Yes. U.S. businesses can sign up for the self-serve Ads Manager directly, and local services are among the categories that can advertise. Whether it is worth it depends on your margins and how well calls are answered and tracked.' },
    { q: 'Do ChatGPT ads make ChatGPT recommend my business?', a: 'No. OpenAI says ads do not influence ChatGPT&rsquo;s answers. The ad appears below the answer and is labeled. Being named in the answer itself depends on your website, listings and reviews.' },
    { q: 'Can I target my city or ZIP codes?', a: 'Yes. Campaigns can be limited by location, and in the U.S. that goes down to state, market and ZIP code where available. We set the area to where you actually work, then check where the leads really came from.' },
    { q: 'Do you guarantee leads?', a: 'No. This is a young platform with very little local history, and results depend on your market, prices, page and phone handling. We commit to tested tracking, a capped budget you approve and an honest readout.' },
    { q: 'Should I run ChatGPT ads or Google Ads?', a: 'For most local businesses Google Ads comes first, because the search intent is clearer and there are years of cost data. ChatGPT ads make sense as a capped test beside what already works. We manage both and will tell you which we would fund first.' },
  ],
  related: [['ChatGPT ads for local business: test or wait?', '/blog/chatgpt-ads-local-business/'], ['Google Ads management', '/google-ads-management/'], ['AI SEO agency', '/ai-seo-agency/'], ['ChatGPT Business Hub guide', '/blog/chatgpt-business-hub-claim-your-business/'], ['Call tracking without hurting local SEO', '/blog/call-tracking-local-seo/'], ['Full service menu with prices', '/seo-packages/']],
  band: ['Find out if the test is worth running.', 'Call and we will run the numbers with you in ten minutes. If the math does not work, we will say so and you will have lost nothing.', ['Send a message', '/contact/']],
  service: {
    name: 'ChatGPT ads management', types: ['ChatGPT ads management', 'OpenAI Ads Manager setup', 'AI search advertising management'], alt: ['ChatGPT advertising agency', 'ChatGPT ads agency'],
    area: { '@type': 'Country', name: 'United States' },
  },
  style: '#main .k-h em{color:#C2410C}' + heroCss(p, 'linear-gradient(180deg,#F6F3FF,#FFF9F2)', '#6D28D9') + `
.ca-in{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 18px}@media (max-width:640px){.ca-in{grid-template-columns:1fr}}`,
  script: `(function(){function g(i){var v=parseFloat(document.getElementById(i).value);return isFinite(v)&&v>0?v:0;}var o=document.getElementById('ca-out');if(!o)return;function m(n){return '$'+Math.round(n).toLocaleString('en-US');}function f(){var b=Math.max(25,g('ca-b')),d=g('ca-d'),c1=g('ca-c1'),c2=g('ca-c2'),l=g('ca-l')/100,j=g('ca-j')/10,p=g('ca-p');if(!d||!c1||!c2){o.textContent='Fill in the budget, days and click prices.';return;}var lo=Math.min(c1,c2),hi=Math.max(c1,c2),t=b*d,k1=t/hi,k2=t/lo,j1=k1*l*j,j2=k2*l*j,need=p>0?t/p:0;var s='Total test spend: '+m(t)+'. That buys roughly '+Math.round(k1)+' to '+Math.round(k2)+' clicks, which at your rates is about '+(k1*l).toFixed(1)+' to '+(k2*l).toFixed(1)+' leads and '+j1.toFixed(1)+' to '+j2.toFixed(1)+' jobs.';if(p>0){s+=' To cover the ad spend you need about '+(Math.ceil(need*10)/10).toFixed(1)+' jobs at '+m(p)+' profit each. ';s+=j1>=need?'On these numbers the test covers its ad spend even at the high click price.':(j2>=need?'On these numbers it covers its ad spend only if clicks come in near the low price.':'On these numbers the test does not cover its ad spend. Improve the page or the close rate first, or treat the spend as the price of learning.');}o.textContent=s;}var ids=['ca-b','ca-d','ca-c1','ca-c2','ca-l','ca-j','ca-p'];for(var i=0;i<ids.length;i++){var e=document.getElementById(ids[i]);if(e)e.addEventListener('input',f);}f();})();`,
};
