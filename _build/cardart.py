# Blog gateway card art: one bright, on-topic illustration per post instead of the old dark grid + icon.
#   python3 _build/cardart.py            rewrites the art in blog/index.html for every simple (label + headline) card
# Scenes are drawn in a 116 x 84 box. {a}=accent {d}=dark accent {t}=tint {i}=ink {m}=muted {l}=light line
import re, html, pathlib, zlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

PAL = [  # tint, tint2, accent, dark
    ('#E0F2FE', '#F0F9FF', '#0EA5E9', '#075985'), ('#FFEDD5', '#FFF7ED', '#F97316', '#9A3412'),
    ('#D1FAE5', '#ECFDF5', '#10B981', '#065F46'), ('#EDE9FE', '#F5F3FF', '#8B5CF6', '#5B21B6'),
    ('#FEF9C3', '#FEFCE8', '#EAB308', '#854D0E'), ('#FFE4E6', '#FFF1F2', '#F43F5E', '#9F1239'),
    ('#CCFBF1', '#F0FDFA', '#14B8A6', '#115E59'), ('#DBEAFE', '#EFF6FF', '#3B82F6', '#1E40AF'),
]
STAR = 'l1.8 3.7 4 .6-2.9 2.8.7 4-3.6-1.9-3.6 1.9.7-4-2.9-2.8 4-.6z'
S = {
'serp': '<rect x="6" y="6" width="104" height="17" rx="8.5" fill="#fff" stroke="{d}" stroke-width="1.6"/><circle cx="17" cy="14.5" r="3.6" fill="none" stroke="{d}" stroke-width="1.6"/><path d="M19.6 17.2l3 3" stroke="{d}" stroke-width="1.6" stroke-linecap="round"/><rect x="28" y="12" width="46" height="5" rx="2.5" fill="{l}"/><rect x="6" y="30" width="104" height="16" rx="5" fill="{a}"/><rect x="12" y="35" width="52" height="6" rx="3" fill="#fff"/><rect x="6" y="51" width="80" height="6" rx="3" fill="{m}"/><rect x="6" y="61" width="96" height="5" rx="2.5" fill="{l}"/><rect x="6" y="72" width="66" height="6" rx="3" fill="{m}"/>',
'map': '<rect x="4" y="4" width="108" height="76" rx="8" fill="{t}"/><path d="M4 30h108M40 4v76M4 58l108-22M78 4l-14 76" stroke="#fff" stroke-width="5"/><g fill="{m}"><path d="M24 44c-4 0-7 3-7 7 0 5 7 11 7 11s7-6 7-11c0-4-3-7-7-7z"/><path d="M94 16c-4 0-7 3-7 7 0 5 7 11 7 11s7-6 7-11c0-4-3-7-7-7z"/></g><path d="M58 22c-8 0-14 6-14 14 0 10 14 24 14 24s14-14 14-24c0-8-6-14-14-14z" fill="{a}" stroke="#fff" stroke-width="2"/><circle cx="58" cy="36" r="5" fill="#fff"/>',
'chat': '<rect x="40" y="4" width="72" height="18" rx="9" fill="{i}"/><rect x="48" y="10" width="52" height="5" rx="2.5" fill="#fff" opacity=".8"/><rect x="4" y="28" width="94" height="52" rx="10" fill="#fff" stroke="{l}" stroke-width="1.6"/><rect x="12" y="37" width="74" height="5" rx="2.5" fill="{m}"/><rect x="12" y="47" width="60" height="5" rx="2.5" fill="{l}"/><rect x="12" y="60" width="54" height="13" rx="6.5" fill="{a}"/><rect x="18" y="64" width="36" height="5" rx="2.5" fill="#fff"/>',
'phone': '<circle cx="50" cy="42" r="30" fill="{a}"/><path d="M38 28c0 18 10 28 28 28l4-8-8-6-4 4c-4-2-8-6-10-10l4-4-6-8z" fill="#fff"/><path d="M86 22a30 30 0 0 1 0 40M96 14a44 44 0 0 1 0 56" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round"/>',
'stars': '<rect x="4" y="4" width="108" height="44" rx="9" fill="#fff" stroke="{l}" stroke-width="1.6"/><g fill="{a}"><path d="M18 12{s}"/><path d="M34 12{s}"/><path d="M50 12{s}"/><path d="M66 12{s}"/><path d="M82 12{s}"/></g><rect x="12" y="30" width="70" height="5" rx="2.5" fill="{m}"/><rect x="12" y="39" width="48" height="4" rx="2" fill="{l}"/><rect x="34" y="54" width="78" height="26" rx="9" fill="{d}"/><rect x="42" y="62" width="50" height="4.5" rx="2.2" fill="#fff"/><rect x="42" y="70" width="34" height="4.5" rx="2.2" fill="#fff" opacity=".7"/>',
'chart': '<path d="M8 6v70h102" fill="none" stroke="{m}" stroke-width="2" stroke-linecap="round"/><rect x="18" y="54" width="13" height="22" rx="3" fill="{l}"/><rect x="37" y="44" width="13" height="32" rx="3" fill="{m}"/><rect x="56" y="34" width="13" height="42" rx="3" fill="{a}" opacity=".6"/><rect x="75" y="22" width="13" height="54" rx="3" fill="{a}"/><rect x="94" y="12" width="13" height="64" rx="3" fill="{d}"/><path d="M20 44l20-10 18-8 20-12 18-6" fill="none" stroke="{i}" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="1 6"/>',
'calendar': '<rect x="10" y="10" width="96" height="70" rx="9" fill="#fff" stroke="{d}" stroke-width="1.8"/><path d="M10 28h96" stroke="{d}" stroke-width="1.8"/><rect x="10" y="10" width="96" height="18" rx="9" fill="{a}"/><rect x="28" y="4" width="5" height="13" rx="2.5" fill="{d}"/><rect x="83" y="4" width="5" height="13" rx="2.5" fill="{d}"/><g fill="{l}"><rect x="20" y="36" width="12" height="10" rx="3"/><rect x="38" y="36" width="12" height="10" rx="3"/><rect x="56" y="36" width="12" height="10" rx="3"/><rect x="74" y="36" width="12" height="10" rx="3"/><rect x="20" y="52" width="12" height="10" rx="3"/><rect x="38" y="52" width="12" height="10" rx="3"/><rect x="74" y="52" width="12" height="10" rx="3"/></g><circle cx="62" cy="57" r="10" fill="{a}"/><path d="M57 57l4 4 7-8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
'contract': '<path d="M22 4h52l20 20v56H22z" fill="#fff" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><path d="M74 4v20h20" fill="{t}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><rect x="32" y="20" width="30" height="5" rx="2.5" fill="{m}"/><g fill="none" stroke="{a}" stroke-width="2"><rect x="32" y="33" width="8" height="8" rx="2"/><rect x="32" y="47" width="8" height="8" rx="2"/></g><path d="M33.5 37l2 2 3.5-4" fill="none" stroke="{d}" stroke-width="1.8" stroke-linecap="round"/><rect x="46" y="35" width="38" height="4.5" rx="2.2" fill="{l}"/><rect x="46" y="49" width="30" height="4.5" rx="2.2" fill="{l}"/><path d="M34 70c6-10 9 6 14-2s7-6 10 0 8-8 14-2 8 2 12 0" fill="none" stroke="{i}" stroke-width="2.2" stroke-linecap="round"/>',
'price': '<path d="M12 44L52 6h46a8 8 0 0 1 8 8v44L66 80a8 8 0 0 1-11 0L12 55a8 8 0 0 1 0-11z" fill="{a}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round" transform="rotate(8 58 42)"/><circle cx="86" cy="24" r="6" fill="#fff" stroke="{d}" stroke-width="1.8"/><text x="34" y="56" font-family="Inter,Arial,sans-serif" font-weight="900" font-size="24" fill="#fff" transform="rotate(-8 58 42)">$&#8211;$$</text>',
'clock': '<rect x="50" y="2" width="16" height="9" rx="3" fill="{d}"/><circle cx="58" cy="47" r="33" fill="#fff" stroke="{d}" stroke-width="3"/><circle cx="58" cy="47" r="26" fill="{t}"/><path d="M58 47V27" stroke="{i}" stroke-width="3.4" stroke-linecap="round"/><path d="M58 47l15 9" stroke="{a}" stroke-width="3.4" stroke-linecap="round"/><circle cx="58" cy="47" r="4" fill="{i}"/><path d="M86 18l6-6" stroke="{d}" stroke-width="3.4" stroke-linecap="round"/>',
'video': '<rect x="4" y="4" width="108" height="58" rx="9" fill="{i}"/><circle cx="58" cy="33" r="15" fill="{a}"/><path d="M53 25l13 8-13 8z" fill="#fff"/><rect x="4" y="68" width="108" height="5" rx="2.5" fill="{l}"/><rect x="4" y="68" width="46" height="5" rx="2.5" fill="{a}"/><rect x="14" y="78" width="88" height="4" rx="2" fill="{m}"/>',
'toggle': '<rect x="4" y="4" width="108" height="76" rx="10" fill="#fff" stroke="{l}" stroke-width="1.6"/><rect x="14" y="16" width="44" height="5" rx="2.5" fill="{m}"/><rect x="74" y="11" width="28" height="15" rx="7.5" fill="{a}"/><circle cx="94.500" cy="18.5" r="5.5" fill="#fff"/><rect x="14" y="39" width="36" height="5" rx="2.5" fill="{m}"/><rect x="74" y="34" width="28" height="15" rx="7.5" fill="{l}"/><circle cx="81.500" cy="41.5" r="5.5" fill="#fff"/><rect x="14" y="62" width="50" height="5" rx="2.5" fill="{m}"/><rect x="74" y="57" width="28" height="15" rx="7.5" fill="{a}"/><circle cx="94.500" cy="64.5" r="5.5" fill="#fff"/>',
'code': '<rect x="4" y="4" width="108" height="76" rx="9" fill="{i}"/><circle cx="14" cy="13" r="3" fill="#F87171"/><circle cx="24" cy="13" r="3" fill="#FBBF24"/><circle cx="34" cy="13" r="3" fill="#34D399"/><rect x="14" y="26" width="34" height="5" rx="2.5" fill="{a}"/><rect x="22" y="37" width="56" height="5" rx="2.5" fill="#fff" opacity=".75"/><rect x="22" y="48" width="42" height="5" rx="2.5" fill="{t}"/><rect x="22" y="59" width="64" height="5" rx="2.5" fill="#fff" opacity=".5"/><rect x="14" y="70" width="20" height="5" rx="2.5" fill="{a}"/>',
'store': '<rect x="12" y="34" width="92" height="46" rx="4" fill="#fff" stroke="{d}" stroke-width="1.8"/><path d="M6 34l8-26h88l8 26z" fill="{a}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><path d="M32 8l-5 26M52 8l-2 26M70 8l2 26M88 8l5 26" stroke="#fff" stroke-width="5" opacity=".7"/><rect x="22" y="46" width="34" height="22" rx="3" fill="{t}" stroke="{d}" stroke-width="1.6"/><rect x="68" y="46" width="24" height="34" rx="3" fill="{d}"/><circle cx="87" cy="64" r="2" fill="#fff"/>',
'funnel': '<path d="M6 6h104L74 44v30l-32 8V44z" fill="{t}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><path d="M18 18h80L80 36H36z" fill="{a}" opacity=".55"/><path d="M36 36h44l-6 8H42z" fill="{a}"/><circle cx="26" cy="2" r="0" /><g fill="{d}"><circle cx="30" cy="12" r="3"/><circle cx="52" cy="11" r="3"/><circle cx="74" cy="12" r="3"/><circle cx="90" cy="11" r="3"/><circle cx="58" cy="60" r="3.4"/></g>',
'shield': '<path d="M58 4l38 12v24c0 22-16 36-38 42C36 76 20 62 20 40V16z" fill="{a}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><path d="M58 14l28 9v17c0 16-11 26-28 31z" fill="#fff" opacity=".22"/><path d="M42 42l11 11 21-23" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
'flag': '<path d="M26 4v78" stroke="{i}" stroke-width="4" stroke-linecap="round"/><path d="M28 8c14-8 26 8 40 0s20-2 26 2v36c-6-4-12-10-26-2s-26-8-40 0z" fill="{a}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><path d="M52 18v14" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="52" cy="41" r="3" fill="#fff"/>',
'globe': '<circle cx="46" cy="42" r="36" fill="{t}" stroke="{d}" stroke-width="1.8"/><path d="M10 42h72M46 6c-16 12-16 60 0 72M46 6c16 12 16 60 0 72M16 22h60M16 62h60" fill="none" stroke="{d}" stroke-width="1.6"/><rect x="66" y="48" width="46" height="26" rx="8" fill="{a}"/><text x="76" y="67" font-family="Inter,Arial,sans-serif" font-weight="900" font-size="15" fill="#fff">ES</text>',
'nfc': '<rect x="6" y="20" width="70" height="46" rx="8" fill="{a}" stroke="{d}" stroke-width="1.8" transform="rotate(-8 41 43)"/><rect x="16" y="32" width="18" height="13" rx="3" fill="#fff" opacity=".85" transform="rotate(-8 41 43)"/><path d="M84 30a16 16 0 0 1 0 26M93 22a28 28 0 0 1 0 42M102 14a40 40 0 0 1 0 58" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round"/>',
'cart': '<path d="M6 10h14l12 44h52l10-30H28" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M30 28h62l-8 22H36z" fill="{a}"/><circle cx="40" cy="68" r="7" fill="{i}"/><circle cx="80" cy="68" r="7" fill="{i}"/><path d="M50 34v10M62 34v10M74 34v10" stroke="#fff" stroke-width="3" stroke-linecap="round"/>',
'gauge': '<path d="M10 66a48 48 0 0 1 96 0" fill="none" stroke="{l}" stroke-width="12" stroke-linecap="round"/><path d="M10 66a48 48 0 0 1 72-41.500" fill="none" stroke="{a}" stroke-width="12" stroke-linecap="round"/><path d="M58 66l26-34" stroke="{i}" stroke-width="4.5" stroke-linecap="round"/><circle cx="58" cy="66" r="7" fill="{i}"/><rect x="34" y="76" width="48" height="6" rx="3" fill="{m}"/>',
'megaphone': '<path d="M14 34h18l40-22v60L32 52H14z" fill="{a}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><path d="M22 52l6 26h12l-5-26" fill="{d}"/><path d="M84 30a16 16 0 0 1 0 24M94 20a30 30 0 0 1 0 44" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round"/>',
'robot': '<path d="M58 4v12" stroke="{d}" stroke-width="3.4" stroke-linecap="round"/><circle cx="58" cy="5" r="4.500" fill="{a}"/><rect x="18" y="16" width="80" height="54" rx="14" fill="#fff" stroke="{d}" stroke-width="2"/><circle cx="42" cy="40" r="9" fill="{a}"/><circle cx="74" cy="40" r="9" fill="{a}"/><circle cx="44" cy="38" r="3" fill="#fff"/><circle cx="76" cy="38" r="3" fill="#fff"/><rect x="42" y="56" width="32" height="5" rx="2.5" fill="{d}"/><rect x="6" y="34" width="8" height="20" rx="4" fill="{d}"/><rect x="102" y="34" width="8" height="20" rx="4" fill="{d}"/><rect x="40" y="74" width="36" height="8" rx="4" fill="{m}"/>',
'swap': '<rect x="4" y="12" width="44" height="34" rx="8" fill="{l}"/><rect x="68" y="38" width="44" height="34" rx="8" fill="{a}"/><path d="M52 22h26l-7-7M78 22l-7 7" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" transform="translate(4,0)"/><path d="M64 62H38l7-7M38 62l7 7" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" transform="translate(-4,0)"/><rect x="12" y="24" width="26" height="5" rx="2.5" fill="{m}"/><rect x="76" y="50" width="26" height="5" rx="2.5" fill="#fff"/>',
'audit': '<rect x="10" y="4" width="66" height="76" rx="8" fill="#fff" stroke="{d}" stroke-width="1.8"/><rect x="20" y="16" width="34" height="5" rx="2.5" fill="{m}"/><rect x="20" y="28" width="46" height="4.500" rx="2.2" fill="{l}"/><rect x="20" y="38" width="40" height="4.500" rx="2.2" fill="{l}"/><rect x="20" y="48" width="46" height="4.500" rx="2.2" fill="{l}"/><circle cx="78" cy="50" r="19" fill="{t}" stroke="{a}" stroke-width="5"/><path d="M92 64l14 14" stroke="{a}" stroke-width="7" stroke-linecap="round"/><path d="M70 50l6 6 11-12" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>',
'tv': '<path d="M40 2l18 14L76 2" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><rect x="6" y="16" width="104" height="58" rx="10" fill="{i}"/><rect x="14" y="24" width="72" height="42" rx="6" fill="{a}"/><path d="M42 36l16 9-16 9z" fill="#fff"/><circle cx="98" cy="32" r="4" fill="{m}"/><circle cx="98" cy="46" r="4" fill="{m}"/><path d="M26 74l-4 8M90 74l4 8" stroke="{d}" stroke-width="3.4" stroke-linecap="round"/>',
'calc': '<rect x="20" y="2" width="76" height="80" rx="10" fill="{i}"/><rect x="28" y="10" width="60" height="20" rx="5" fill="{t}"/><text x="84" y="26" text-anchor="end" font-family="Inter,Arial,sans-serif" font-weight="900" font-size="14" fill="{d}">= $</text><g fill="#fff" opacity=".85"><rect x="28" y="36" width="16" height="12" rx="3"/><rect x="50" y="36" width="16" height="12" rx="3"/><rect x="28" y="52" width="16" height="12" rx="3"/><rect x="50" y="52" width="16" height="12" rx="3"/><rect x="28" y="68" width="38" height="10" rx="3"/></g><rect x="72" y="36" width="16" height="42" rx="3" fill="{a}"/>',
'pins2': '<path d="M26 60c20-34 44-34 64 0" fill="none" stroke="{d}" stroke-width="2.6" stroke-dasharray="2 7" stroke-linecap="round"/><path d="M26 22c-9 0-16 7-16 16 0 12 16 28 16 28s16-16 16-28c0-9-7-16-16-16z" fill="{a}" stroke="#fff" stroke-width="2"/><circle cx="26" cy="38" r="5.500" fill="#fff"/><path d="M90 22c-9 0-16 7-16 16 0 12 16 28 16 28s16-16 16-28c0-9-7-16-16-16z" fill="{d}" stroke="#fff" stroke-width="2"/><circle cx="90" cy="38" r="5.500" fill="#fff"/><rect x="42" y="74" width="32" height="6" rx="3" fill="{m}"/>',
'neck': '<path d="M8 6h100v14L70 38v10l38 18v14H8V66l38-18V38L8 20z" fill="{t}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/><rect x="46" y="36" width="24" height="14" rx="3" fill="{a}"/><g fill="{d}"><circle cx="24" cy="13" r="3.4"/><circle cx="42" cy="13" r="3.4"/><circle cx="60" cy="13" r="3.4"/><circle cx="78" cy="13" r="3.4"/><circle cx="94" cy="13" r="3.4"/><circle cx="58" cy="72" r="3.4"/></g>',
'bolt': '<circle cx="58" cy="42" r="38" fill="{t}"/><path d="M64 6L30 48h22l-6 32 36-44H60z" fill="{a}" stroke="{d}" stroke-width="1.8" stroke-linejoin="round"/>',
'entity': '<path d="M58 42L22 16M58 42l38-24M58 42L20 70M58 42l40 26" stroke="{m}" stroke-width="2.2"/><circle cx="22" cy="16" r="10" fill="{l}" stroke="{d}" stroke-width="1.6"/><circle cx="96" cy="18" r="10" fill="{l}" stroke="{d}" stroke-width="1.6"/><circle cx="20" cy="70" r="10" fill="{l}" stroke="{d}" stroke-width="1.6"/><circle cx="98" cy="68" r="10" fill="{l}" stroke="{d}" stroke-width="1.6"/><circle cx="58" cy="42" r="17" fill="{a}" stroke="{d}" stroke-width="1.8"/><path d="M50 42l6 6 11-12" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>',
}
RULES = [  # first match wins; matched against the post slug
 ('chatgpt-ads', 'bolt'), ('business-hub', 'store'), ('suspension', 'flag'), ('core-update', 'calendar'), ('spam-update', 'shield'),
 ('receptionist|ai-calling|automated-calls|not-getting-calls', 'phone'), ('call-tracking|lead-response', 'clock'),
 ('review', 'stars'), ('price|cost|worth-it|break-even', 'price'), ('instant-quote|marketing-numbers', 'calc'), ('contract|checklist', 'contract'),
 ('first-30-days|timeline|seasonal|reserve-with-google', 'calendar'), ('guaranteed', 'flag'), ('switching|vs-freelancer|vs-google-ads|vs-national|rebuild', 'swap'),
 ('video', 'video'), ('tv-', 'tv'), ('opt-out|settings|changes-2026', 'toggle'), ('agent-cards|llms|mcp|core-web-vitals|speed', 'code'),
 ('press-release', 'megaphone'), ('spanish', 'globe'), ('nfc', 'nfc'), ('ecommerce', 'cart'), ('entity', 'entity'), ('constraint|leads-for', 'neck'),
 ('doorway|second-city|metro', 'pins2'), ('agents|agentic|chatbot', 'robot'), ('track|is-my-seo-working|working', 'chart'), ('audit|readiness|visab', 'audit'),
 ('maps|local-pack|local-rank|business-profile|bing-places|hard-seo-market', 'map'), ('cited|ai-mode|ai-seo|ai-search|ai-is-changing|what-is-ai', 'chat'),
 ('funnel|conversion|traffic-but-no-calls', 'funnel'), ('who-owns|website-job', 'store'), ('outranking|not-showing|ranking-on-google|what-does|choose|small-business|agency', 'serp'),
]
# cards that already carry a custom hand-built scene: keep them
KEEP = {'spanish-language-local-seo-denver', 'call-tracking-local-seo', 'are-your-location-pages-doorway-pages', 'why-is-my-competitor-outranking-me', 'marketing-numbers-every-business-owner-should-know', 'denver-seasonal-search-demand', 'denver-seo-company-vs-freelancer', 'how-much-does-seo-cost-in-denver', 'denver-seo-vs-national-seo', 'seo-vs-google-ads-for-local-business', 'core-web-vitals-2026'}

def scene_for(slug):
    for pat, sc in RULES:
        if re.search(pat, slug): return sc
    return 'serp'

def esc(s): return html.escape(html.unescape(s), quote=True)

def card_svg(slug, label, lines, idx=None):
    h = zlib.crc32(slug.encode())
    t, t2, a, d = PAL[(idx if idx is not None else h) % len(PAL)]
    sc = S[scene_for(slug)].format(a=a, d=d, t=t, i='#101828', m='#98A2B3', l='#E4E7EC', s=STAR)
    uid = 'c' + format(h, 'x')
    n = len(lines)
    fs = 18 if max(len(html.unescape(x)) for x in lines) <= 27 else 16
    ys = [156 - 22 * (n - 1 - k) for k in range(n)]
    tx = ''.join(f'<text x="18" y="{y}" font-family="Inter,Arial,sans-serif" font-weight="900" font-size="{fs}" fill="{d if k == n - 1 else "#101828"}">{esc(x)}</text>' for k, (x, y) in enumerate(zip(lines, ys)))
    sy = 15
    sc_scale = 1 if n <= 2 else .8
    aria = esc(label + ': ' + ' '.join(lines))
    return (f'<svg class="pc-svg" viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{aria}"><defs><linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t2}"/><stop offset="1" stop-color="{t}"/></linearGradient></defs>'
            f'<rect width="320" height="180" fill="url(#g{uid})"/><circle cx="286" cy="150" r="70" fill="{a}" opacity=".10"/><circle cx="20" cy="-6" r="46" fill="{a}" opacity=".10"/>'
            f'<g transform="translate({190 + (116 - 116 * sc_scale):.0f},{sy}) scale({sc_scale})">{sc}</g>'
            f'<text x="18" y="34" font-family="system-ui,sans-serif" font-weight="800" font-size="8.5" letter-spacing="2.2" fill="{d}">{esc(label)}</text>{tx}</svg>')

def headline_parts(svg):
    """label + headline lines from an ORIGINAL card svg: headlines are the heavy texts at x=18; scene captions are dropped."""
    label, lines = None, []
    for m in re.finditer(r'<text([^>]*)>([\s\S]*?)</text>', svg):
        at, tx = m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
        x = re.search(r'\bx=["\']([\d.]+)', at); fs = re.search(r'font-size=["\']([\d.]+)', at)
        if 'letter-spacing' in at and label is None and x and float(x.group(1)) <= 20: label = tx
        elif x and float(x.group(1)) == 18 and fs and float(fs.group(1)) >= 15: lines.append(tx)
    return label, lines

def main():
    import subprocess
    p = ROOT / 'blog/index.html'; s = p.read_text(); done = 0; skipped = []; last = None
    orig = subprocess.run(['git', 'show', 'HEAD:blog/index.html'], cwd=ROOT, capture_output=True, text=True).stdout
    osvg = {}
    for c in re.findall(r'<article class="post-card rv"[\s\S]*?</article>', orig):
        a = re.search(r'href="/blog/([^/"]+)/"', c); g = re.search(r'<svg class="pc-svg"[\s\S]*?</svg>', c)
        if a and g: osvg[a.group(1)] = g.group(0)
    def rep(m):
        nonlocal done, last
        card = m.group(0)
        slug = re.search(r'href="/blog/([^/"]+)/"', card)
        svg = re.search(r'<svg class="pc-svg"[\s\S]*?</svg>', card)
        if not slug or not svg: return card
        src = osvg.get(slug.group(1), svg.group(0))
        label, lines = headline_parts(src)
        if slug.group(1) in KEEP or not label or not (1 <= len(lines) <= 3) or any(len(html.unescape(t)) > 34 for t in lines):
            skipped.append(slug.group(1)); return card.replace(svg.group(0), src)
        h = zlib.crc32(slug.group(1).encode()) % len(PAL)
        if h == last: h = (h + 3) % len(PAL)   # never the same color twice in a row
        last = h; done += 1
        return card.replace(svg.group(0), card_svg(slug.group(1), label, lines, h))
    s = re.sub(r'<article class="post-card rv"[\s\S]*?</article>', rep, s)
    # bright art needs a light card head (the old one was a dark gradient)
    if '.pc-head.pc-art{display:block;padding:0;background:#F8FAFC}' not in s:
        s = s.replace('.pc-head.pc-art{display:block;padding:0}', '.pc-head.pc-art{display:block;padding:0;background:#F8FAFC}')
    p.write_text(s); print('card art rewritten:', done, 'left as is:', skipped)

if __name__ == '__main__':
    main()
