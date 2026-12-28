// /google-business-profile-reinstatement/  targets: google business profile suspended, google business profile reinstatement (service),
// gbp suspension help, google my business suspended.
// Why this page exists (Dec 28 2026): the $350 "Profile suspension or verification help" line has been on /seo-packages/ with no page of
// its own, and reports of a suspension wave began Dec 23 2026. Price and wording are copied from the live menu. Change them there first.
import { heroCss, hero } from './hero-light.mjs';
const p = 'gr';
const art = `<svg viewBox="0 0 420 300" role="img" aria-labelledby="gr-t gr-d"><title id="gr-t">From suspended to live</title><desc id="gr-d">A business listing marked suspended. Three documents move into an appeal folder, and the listing returns with a live label and a ringing phone.</desc>
<style>.gr-n{font:800 13px Inter,system-ui,sans-serif;fill:#101828}.gr-a{font:600 11.5px Inter,system-ui,sans-serif;fill:#475467}.gr-w{font:800 11px Inter,system-ui,sans-serif;fill:#fff;letter-spacing:.08em}.gr-s{font:700 11px Inter,system-ui,sans-serif;fill:#101828}
.gr-sus{animation:grS 14s ease-in-out infinite}.gr-live{animation:grL 14s ease-in-out infinite;opacity:0}.gr-card{animation:grC 14s ease-in-out infinite}
.gr-d1{animation:grD 14s ease-in-out infinite}.gr-d2{animation:grD 14s ease-in-out .9s infinite}.gr-d3{animation:grD 14s ease-in-out 1.8s infinite}
.gr-ring{animation:grR 14s ease-in-out infinite;opacity:0;transform-origin:372px 50px}
@keyframes grS{0%,55%{opacity:1}64%,94%{opacity:0}100%{opacity:1}}@keyframes grL{0%,58%{opacity:0}68%,94%{opacity:1}100%{opacity:0}}
@keyframes grC{0%,55%{opacity:.5}66%,94%{opacity:1}100%{opacity:.5}}
@keyframes grD{0%,8%{transform:translate(0,0);opacity:1}30%,94%{transform:translate(var(--dx),78px);opacity:0}100%{transform:translate(0,0);opacity:1}}
@keyframes grR{0%,66%{opacity:0;transform:scale(.8)}74%{opacity:1;transform:scale(1)}84%{opacity:.5;transform:scale(1.25)}94%,100%{opacity:0;transform:scale(1.4)}}
@media (prefers-reduced-motion:reduce){.gr-sus{animation:none;opacity:0}.gr-live{animation:none;opacity:1}.gr-card{animation:none;opacity:1}.gr-d1,.gr-d2,.gr-d3{animation:none}.gr-ring{animation:none;opacity:.5}}</style>
<rect width="420" height="300" rx="14" fill="#FFF8F6"/>
<rect x="16" y="16" width="388" height="96" rx="14" fill="#fff" stroke="#D0D5DD" stroke-width="1.5"/>
<g class="gr-card"><path d="M50 38c-11 0-20 9-20 20 0 15 20 34 20 34s20-19 20-34c0-11-9-20-20-20z" fill="#EA4335"/><circle cx="50" cy="58" r="7" fill="#fff"/>
<text x="86" y="46" class="gr-n">Your Business Name</text><text x="86" y="64" class="gr-a">4.8 &#9733;&#9733;&#9733;&#9733;&#9733; (212) &#183; Open now</text><text x="86" y="82" class="gr-a">Call &#183; Directions &#183; Website</text></g>
<g class="gr-sus"><rect x="282" y="24" width="112" height="28" rx="6" fill="#B42318" transform="rotate(-5 338 38)"/><text x="295" y="43" class="gr-w" transform="rotate(-5 338 38)">SUSPENDED</text></g>
<g class="gr-live"><rect x="262" y="90" width="68" height="18" rx="9" fill="#DCFCE7"/><text x="279" y="103" style="font:800 11px Inter,system-ui,sans-serif;fill:#166534">LIVE</text><circle cx="372" cy="50" r="17" fill="#16A34A"/><path d="M365 43c0 9 5 14 14 14l2-4-4-3-2 2c-2-1-4-3-5-5l2-2-3-4z" fill="#fff"/></g>
<circle class="gr-ring" cx="372" cy="50" r="24" fill="none" stroke="#16A34A" stroke-width="3"/>
<g class="gr-d1" style="--dx:116px"><rect x="30" y="130" width="96" height="62" rx="8" fill="#fff" stroke="#98A2B3" stroke-width="1.5"/><rect x="40" y="142" width="50" height="6" rx="3" fill="#D0D5DD"/><rect x="40" y="154" width="74" height="6" rx="3" fill="#E4E7EC"/><text x="40" y="182" class="gr-s">Registration</text></g>
<g class="gr-d2" style="--dx:0px"><rect x="162" y="130" width="96" height="62" rx="8" fill="#fff" stroke="#98A2B3" stroke-width="1.5"/><rect x="172" y="142" width="50" height="6" rx="3" fill="#D0D5DD"/><rect x="172" y="154" width="74" height="6" rx="3" fill="#E4E7EC"/><text x="172" y="182" class="gr-s">Utility bill</text></g>
<g class="gr-d3" style="--dx:-116px"><rect x="294" y="130" width="96" height="62" rx="8" fill="#fff" stroke="#98A2B3" stroke-width="1.5"/><rect x="304" y="140" width="76" height="30" rx="4" fill="#FED7AA"/><text x="304" y="184" class="gr-s">Signage photo</text></g>
<path d="M130 232h64l10 12h86a8 8 0 0 1 8 8v26a8 8 0 0 1-8 8H130a8 8 0 0 1-8-8v-38a8 8 0 0 1 8-8z" fill="#FDBA74" stroke="#C2410C" stroke-width="1.5"/><text x="150" y="272" style="font:800 13px Inter,system-ui,sans-serif;fill:#7C2D12">One appeal, complete</text></svg>`;

export default {
  path: '/google-business-profile-reinstatement/',
  prefix: p,
  date: '2026-12-28',
  title: 'Google Business Profile Suspended? Reinstatement Help, $350',
  description: 'Google Business Profile suspended or stuck in verification? We work the appeal with you until the profile is live. $350, one time. Google makes the call.',
  crumbs: [['Services', 'https://eyetoad.com/services/']],
  h1: 'Google Business Profile suspended',
  heroHtml: hero(p, {
    eyebrow: 'Google Business Profile suspension help &middot; $350, one time',
    h1: 'Your Google listing vanished. <em>So did the calls.</em>',
    kick: 'Do not create a new profile. Do not start editing. Call us first and we will read the notice with you.',
    cta2: ['See what $350 covers', '#gr-price'],
    art,
  }),
  capsule: 'Eye To Ad Media helps businesses appeal a suspended or disabled Google Business Profile, or get through video verification. The fee is $350, one time. We read the reason Google recorded, check the profile against the guidelines, prepare the evidence with you, submit the appeal and follow it until the profile is live. Google makes the decision, so reinstatement cannot be guaranteed, and we tell you before you pay if we think a profile is not eligible.',
  sections: [
    `<div class="k-chip">What we do</div>
<h2 class="k-h" id="gr-h2a">Three steps, <em>in this order.</em></h2>
<div class="k-grid3">
<div class="k-card"><h3 class="k-h3">1. Read the real reason</h3><p>Google&rsquo;s appeals tool shows the restricted profile, the reason it recorded and the policy involved. We read that with you, then check the profile, the website and your other listings for whatever set it off. An appeal aimed at the wrong reason is the most common way to lose one.</p></div>
<div class="k-card"><h3 class="k-h3">2. Build the evidence first</h3><p>Google&rsquo;s evidence form closes 60 minutes after it opens. So we put the file together before anyone clicks: registration, license, a bill or lease at the address, photos of signage or vehicles. Names and addresses are checked against the profile line by line.</p></div>
<div class="k-card"><h3 class="k-h3">3. Appeal once, then follow it</h3><p>One short, factual appeal with everything attached. We watch the status, answer any request for more information, and if the appeal is denied we prepare the request for an additional review. We stay on it until the profile is live.</p></div>
</div>
<p class="k-p">The work is led by founder Zach Wennstedt, who has run Eye To Ad Media since 2012 and operates a home-services company of his own, with its own Google listing to protect.</p>`,

    `<section class="k-sec k-sec-off" aria-labelledby="gr-h2b" id="gr-price"><div class="wrap">
<div class="k-chip">Published price</div>
<h2 class="k-h" id="gr-h2b">What it costs, <em>written down.</em></h2>
<div class="px-scroll"><table class="px-tbl">
<caption class="px-cap">Our prices as of December 2026, the same ones on our <a href="/seo-packages/">full service menu</a>.</caption>
<thead><tr><th scope="col">Service</th><th scope="col">Price</th><th scope="col">What it covers</th></tr></thead>
<tbody>
<tr><th scope="row">Profile suspension or verification help</th><td>$350, one time</td><td>We work the appeal or video verification with you until the profile is live.</td></tr>
<tr><th scope="row">Google Business Profile setup + optimization</th><td>$350, one time</td><td>Categories, services, products, photos and description done right once. Useful after a reinstatement.</td></tr>
<tr><th scope="row">Citation cleanup + build (50 listings)</th><td>$300 each</td><td>Your business listed correctly on 50 directories and data sources, so the name and address match everywhere.</td></tr>
</tbody></table></div>
<p class="k-p">Nothing is billed until you approve the scope. All sales are final; the details are in our <a href="/purchase-terms/">purchase terms</a>. The $350 pays for the work. It cannot buy a decision from Google, and anyone who says their fee does is guessing.</p>
</div></section>`,

    `<section class="k-sec" aria-labelledby="gr-h2c"><div class="wrap">
<div class="k-chip">Check it yourself</div>
<h2 class="k-h" id="gr-h2c">Are you ready to open <em>the 60-minute form?</em></h2>
<p class="k-p">Tick what you have on your screen right now. The check runs in your browser and sends nothing.</p>
<div class="gr-tool" id="gr-tool">
<ul class="gr-chk">
<li><label><input type="checkbox" data-k="1"> I am signed in to the Google account that manages the profile</label></li>
<li><label><input type="checkbox" data-k="1"> I have read the reason and the policy shown in the appeals tool</label></li>
<li><label><input type="checkbox" data-k="1"> A registration, DBA filing or license showing the exact business name</label></li>
<li><label><input type="checkbox" data-k="1"> A utility bill or lease showing the business at the profile&rsquo;s address</label></li>
<li><label><input type="checkbox" data-k="0"> Photos of permanent signage, or of branded vehicles if I travel to customers</label></li>
<li><label><input type="checkbox" data-k="1"> I have not created a second profile for this business</label></li>
</ul>
<p class="gr-out" id="gr-out" aria-live="polite"></p>
</div>
<h3 class="k-h3" style="margin-top:34px">The appeal, start to finish</h3>
<ol class="gr-steps">
<li><b>Stop.</b> Do not edit the profile and do not create a new one. Google&rsquo;s help page says plainly not to create a new Business Profile for the same business.</li>
<li><b>Open the appeals tool</b> while signed in to the managing account. Note the reason and open the linked policy.</li>
<li><b>Fix what is actually wrong.</b> If the profile breaks the guideline it was flagged for, correct it and say so in the appeal.</li>
<li><b>Gather the evidence.</b> Google lists business registration, a license, tax certificates and utility bills as examples.</li>
<li><b>Submit the appeal and attach the evidence within 60 minutes</b> of opening the evidence form.</li>
<li><b>Check the status in the same tool.</b> If it is denied, Google has a form to request an additional review.</li>
</ol>
<p class="k-p">Since November 2026 the appeal is a single form where you can add context and attach several documents at once. If you can do the six steps yourself, you do not need us.</p>
</div></section>`,

    `<section class="k-sec k-sec-off" aria-labelledby="gr-h2d"><div class="wrap">
<div class="k-chip">Straight talk</div>
<h2 class="k-h" id="gr-h2d">When we can help, <em>and when nobody can.</em></h2>
<div class="k-grid2">
<div class="k-card"><h3 class="k-h3">Usually recoverable</h3><p>A real business that got caught by an automated check. A name on the profile that drifted from the legal name. An address that changed and never got updated everywhere. A duplicate profile someone created years ago. A category that did not fit. Verification that keeps failing on video. These are paperwork and clarity problems, and they are what the $350 is for.</p></div>
<div class="k-card"><h3 class="k-h3">Not ours to fix</h3><p>If the business does not meet Google&rsquo;s guidelines for the profile it has, an appeal will not change that. We will tell you so before you pay, and talk through the options Google does provide, such as a service-area profile for a business that travels to its customers. We do not file appeals we believe are untrue.</p></div>
</div>
<p class="k-p">While the profile is down, the rest of your marketing has to carry the calls: the website, your <a href="/blog/bing-places-apple-business-connect/">Bing and Apple listings</a>, and if needed a small <a href="/google-ads-management/">Google Ads</a> campaign. For the December 2026 reports of a suspension wave, see <a href="/blog/google-business-profile-suspensions-december-2026/">what is confirmed and what is not</a>.</p>
</div></section>`,
  ],
  faqH2: 'About Google Business Profile suspensions.',
  faq: [
    { q: 'How much does Google Business Profile reinstatement help cost?', a: 'Our profile suspension or verification help is $350, one time. We work the appeal or video verification with you until the profile is live. Nothing is billed until you approve the scope, and all sales are final.' },
    { q: 'Can you guarantee my profile will be reinstated?', a: 'No. Google makes the decision, and nobody outside Google can promise it. What we commit to is the work: finding the real reason, preparing complete evidence, submitting a clear appeal and following it. If we think the profile is not eligible, we say so before you pay.' },
    { q: 'Why was my Google Business Profile suspended?', a: 'Google&rsquo;s appeals tool shows the reason it recorded and links to the policy. Common causes are a business name that does not match the real-world name, an address the business does not really operate from, duplicate profiles, and categories or service areas that misdescribe the business. Automated checks also make mistakes.' },
    { q: 'Should I make a new profile while I wait?', a: 'No. Google&rsquo;s help page on suspended profiles says not to create a new Business Profile for the same business. A duplicate can make the original harder to recover.' },
    { q: 'How long does reinstatement take?', a: 'It varies, and Google does not promise a timeline you can plan around. A complete appeal with matching evidence gives Google less to ask about, which is the part you control. Plan for your website, other listings and ads to carry calls in the meantime.' },
    { q: 'What is the 60-minute rule?', a: 'When you appeal, Google offers a form to attach evidence. Per Google&rsquo;s help page, the evidence must be submitted within 60 minutes of opening that form or it is not attached to the appeal. That is why the documents get gathered first.' },
    { q: 'Do you also help with video verification?', a: 'Yes, it is the same $350 service. We plan the recording with you so it shows what Google asks to see: the location, signage or equipment, and proof that you manage the business.' },
  ],
  related: [['Suspension reports, December 2026', '/blog/google-business-profile-suspensions-december-2026/'], ['Google Business Profile management', '/google-business-profile-management/'], ['Profile not getting calls? Fix list', '/blog/google-business-profile-not-getting-calls/'], ['Google Business Profile changes 2026', '/blog/google-business-profile-changes-2026/'], ['Full service menu with prices', '/seo-packages/'], ['Purchase terms', '/purchase-terms/']],
  band: ['Read the notice with someone who has seen a few.', 'Call before you appeal. Ten minutes on the phone can save you a wasted appeal, whether or not you hire us.', ['Send a message', '/contact/']],
  service: {
    name: 'Google Business Profile suspension and verification help', types: ['Google Business Profile reinstatement', 'Google Business Profile appeal preparation', 'Google Business Profile verification help'], alt: ['GBP reinstatement service', 'Google Business Profile suspension help'],
    area: { '@type': 'Country', name: 'United States' },
    offers: [{ '@type': 'Offer', name: 'Profile suspension or verification help', price: '350', priceCurrency: 'USD', url: 'https://eyetoad.com/google-business-profile-reinstatement/', description: 'One-time. We work the appeal or video verification with you until the profile is live. Google makes the decision; reinstatement is not guaranteed.' }],
  },
  style: '#main .k-h em{color:#C2410C}' + heroCss(p, 'linear-gradient(180deg,#FFF5F3,#FFFBF5)', '#B42318') + `
.gr-chk{list-style:none;padding:0;margin:0;display:grid;gap:8px}.gr-chk label{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border-radius:10px;background:#F9FAFB;border:1.5px solid #E4E7EC;font-weight:600;cursor:pointer;min-height:48px;color:#101828}
.gr-chk input{width:22px;height:22px;flex:none;margin-top:1px;accent-color:#16A34A}.gr-tool label{font-size:.98rem}`,
  script: `(function(){var t=document.getElementById('gr-tool'),o=document.getElementById('gr-out');if(!t||!o)return;var b=t.querySelectorAll('input[type=checkbox]');function f(){var n=0,miss=0;for(var i=0;i<b.length;i++){if(b[i].checked)n++;else if(b[i].getAttribute('data-k')==='1')miss++;}if(n===b.length){o.textContent='6 of 6. You are ready to open the appeal and attach everything inside the 60 minutes.';}else if(miss===0){o.textContent=n+' of 6. The essentials are covered. Photos strengthen the appeal, so add them if you can before you start.';}else{o.textContent=n+' of 6. Do not open the evidence form yet. Get the unticked items first, or call 1-800-481-8638 and we will work out what can stand in for them.';}}for(var i=0;i<b.length;i++)b[i].addEventListener('change',f);f();})();`,
};
