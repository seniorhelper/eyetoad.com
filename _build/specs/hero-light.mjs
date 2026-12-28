// Light split hero for money pages: copy left, one animated scene right. On phones the scene sits between the
// headline and the buttons, clipped to a strip, so headline, picture and both buttons fit the first screen.
export const heroCss = (p, bg, acc) => `.${p}-hero{background:${bg};color:#101828;padding:34px 0 34px;border-bottom:1px solid #E4E7EC}
.${p}-g{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);grid-template-areas:"top art" "bot art";column-gap:38px;align-items:center}
.${p}-top{grid-area:top;align-self:end}.${p}-bot{grid-area:bot;align-self:start}.${p}-art{grid-area:art;background:#fff;border:1.5px solid #E4E7EC;border-radius:20px;box-shadow:0 22px 54px rgba(16,24,40,.12);padding:12px;overflow:hidden}
.${p}-art svg{display:block;width:100%;height:auto}
.${p}-eye{font-size:.74rem;font-weight:800;letter-spacing:.13em;text-transform:uppercase;color:${acc};margin:0 0 12px}
.${p}-hero h1{font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;font-weight:900;font-size:clamp(2rem,4.1vw,3.3rem);line-height:1.05;letter-spacing:-.02em;color:#101828;margin:0 0 12px}
.${p}-hero h1 em{font-style:normal;color:${acc}}
.${p}-kick{font-size:clamp(1.05rem,1.6vw,1.25rem);line-height:1.5;color:#344054;font-weight:600;margin:0 0 18px;max-width:38ch}
.${p}-hero .k-btn-a{background:#C2410C;color:#fff}.${p}-hero .k-btn-b{color:#101828;border-color:#101828;background:#fff}
.${p}-hero .k-proof{color:#475467;margin-top:16px}.${p}-hero .k-proof b{color:#101828}
@media (max-width:900px){.${p}-g{grid-template-columns:1fr;grid-template-areas:"top" "art" "bot"}.${p}-hero{padding:14px 0 22px}.${p}-hero h1{margin-bottom:10px}.${p}-art{max-height:140px;padding:6px;margin-bottom:10px;border-radius:14px}.${p}-kick{font-size:1rem;margin-bottom:12px}}
#main .k-grid3{display:grid;gap:16px;grid-template-columns:repeat(3,minmax(0,1fr))}#main .k-grid2{display:grid;gap:16px;grid-template-columns:repeat(2,minmax(0,1fr))}@media (max-width:900px){#main .k-grid3,#main .k-grid2{grid-template-columns:1fr}}
.px-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;margin-top:22px;border:1.5px solid #E4E7EC;border-radius:14px;background:#fff}
.px-tbl{width:100%;min-width:560px;border-collapse:collapse;font-size:.93rem}.px-tbl th,.px-tbl td{padding:12px 14px;border-bottom:1px solid #EEF0F3;text-align:left;vertical-align:top;line-height:1.5}
.px-tbl thead th{background:#101828;color:#fff;font-weight:800}.px-tbl tbody th{font-weight:700;color:#101828}.px-tbl td{color:#344054}.px-tbl tbody tr:last-child>*{border-bottom:0}
.px-cap{caption-side:top;text-align:left;padding:12px 14px 10px;font-weight:600;font-size:.86rem;color:#475467}.px-cap a{color:#B54708;text-decoration:underline}
.${p}-tool{background:#fff;border:1.5px solid #E4E7EC;border-radius:18px;padding:22px;margin-top:22px;box-shadow:0 12px 34px rgba(16,24,40,.06);max-width:860px}
.${p}-tool label{display:block;font-weight:700;color:#101828;font-size:.95rem}
.${p}-tool input[type=number]{display:block;width:100%;min-height:48px;margin-top:6px;padding:8px 12px;font-size:1rem;color:#101828;background:#fff;border:1.5px solid #98A2B3;border-radius:8px}
.${p}-out{margin:18px 0 0;padding:16px 18px;border-radius:12px;background:#F9FAFB;border:1.5px solid #E4E7EC;color:#101828;line-height:1.6}
.${p}-steps{counter-reset:s;list-style:none;padding:0;margin:22px 0 0;display:grid;gap:12px;max-width:860px}
.${p}-steps li{counter-increment:s;position:relative;padding:16px 18px 16px 62px;background:#fff;border:1.5px solid #E4E7EC;border-radius:14px;color:#344054;line-height:1.6}
.${p}-steps li:before{content:counter(s);position:absolute;left:16px;top:14px;width:32px;height:32px;border-radius:50%;background:#101828;color:#fff;font-weight:800;display:grid;place-items:center}
.${p}-steps b{color:#101828}`;

export const hero = (p, { eyebrow, h1, kick, cta2, art }) => `<section class="${p}-hero" aria-labelledby="${p}-h1"><div class="wrap"><div class="${p}-g">
<div class="${p}-top"><p class="${p}-eye">${eyebrow}</p><h1 id="${p}-h1">${h1}</h1></div>
<div class="${p}-art">${art}</div>
<div class="${p}-bot"><p class="${p}-kick">${kick}</p>
<div class="k-cta"><a href="tel:18004818638" class="k-btn k-btn-a">Call 1-800-481-8638</a><a href="${cta2[1]}" class="k-btn k-btn-b">${cta2[0]}</a></div>
<div class="k-proof"><span><b>5.0</b> from 60 Google reviews</span><span><b>A+</b> BBB Accredited</span><span><b>Founder-led</b> since 2012</span></div></div>
</div></div></section>`;
