# Темна тема з м'яким світінням. Дописується після основного CSS (build.py), тому щоб повернути світлу тему,
# досить прибрати DARK_CSS з head().

DARK_CSS = """
:root{--ink:#e9f0e7;--m:#a8b8ac;--bg:#0a120d;--c:rgba(255,255,255,.045);--line:rgba(255,255,255,.10)}
:root,body{--l:color-mix(in srgb,var(--g) 24%,#0d1710);--a:color-mix(in srgb,var(--g) 42%,#e4f6da)}
html{background:var(--bg)}
body{background:transparent;position:relative;min-height:100vh}
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background:
 radial-gradient(60vmax 45vmax at 8% -5%,color-mix(in srgb,var(--g) 55%,transparent),transparent 70%),
 radial-gradient(45vmax 40vmax at 105% 22%,rgba(0,152,166,.24),transparent 70%),
 radial-gradient(50vmax 42vmax at -12% 72%,rgba(140,70,200,.17),transparent 70%),
 radial-gradient(48vmax 40vmax at 85% 108%,rgba(255,160,0,.13),transparent 70%)}
body::after{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background:url(/img/bg-poses.webp) 0 0/1080px repeat;opacity:.09}
@media(max-width:640px){body::after{background-size:720px}}
a{color:var(--a)}
.card,details,.topics a{backdrop-filter:blur(8px)}
.card{box-shadow:0 10px 30px rgba(0,0,0,.18);transition:border-color .2s,transform .2s}
.card.app:hover,.card.pc:hover{border-color:color-mix(in srgb,var(--a) 45%,transparent);transform:translateY(-2px)}
.soon{opacity:.88}
.badge{color:var(--a)}
.band{border:1px solid var(--line)}
.btn{background:color-mix(in srgb,var(--g) 82%,#bfe8a8);box-shadow:0 8px 24px color-mix(in srgb,var(--g) 40%,transparent)}
.btn.off{background:rgba(255,255,255,.08);color:var(--m);box-shadow:none}
.langs a.cur{border-color:var(--a)}.langs img{box-shadow:0 0 0 1px rgba(255,255,255,.2)}
.hero img.h{box-shadow:0 18px 50px rgba(0,0,0,.5)}
.hero img.phone,.shots img,.post figure.phone img{border-color:#25332a;box-shadow:0 0 0 1px rgba(255,255,255,.12),0 14px 36px rgba(0,0,0,.45)}
/* прямокутна віньєтка: краї білого фону картинок плавно розчиняються в темній картці (дві маски, що перетинаються) */
.pc img,.post figure:not(.phone) img{background:#fff;filter:brightness(.88) saturate(1.05);-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,0) 0%,rgba(0,0,0,0.2) 1.8%,rgba(0,0,0,0.45) 4.2%,rgba(0,0,0,0.7) 7.5%,rgba(0,0,0,0.88) 10.8%,rgba(0,0,0,0.97) 13.2%,rgba(0,0,0,1) 15%,rgba(0,0,0,1) 85%,rgba(0,0,0,0.97) 86.8%,rgba(0,0,0,0.88) 89.2%,rgba(0,0,0,0.7) 92.5%,rgba(0,0,0,0.45) 95.8%,rgba(0,0,0,0.2) 98.2%,rgba(0,0,0,0) 100%),linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,0.2) 1.7%,rgba(0,0,0,0.45) 3.9%,rgba(0,0,0,0.7) 7.0%,rgba(0,0,0,0.88) 10.1%,rgba(0,0,0,0.97) 12.3%,rgba(0,0,0,1) 14%,rgba(0,0,0,1) 86%,rgba(0,0,0,0.97) 87.7%,rgba(0,0,0,0.88) 89.9%,rgba(0,0,0,0.7) 93.0%,rgba(0,0,0,0.45) 96.1%,rgba(0,0,0,0.2) 98.3%,rgba(0,0,0,0) 100%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,rgba(0,0,0,0) 0%,rgba(0,0,0,0.2) 1.8%,rgba(0,0,0,0.45) 4.2%,rgba(0,0,0,0.7) 7.5%,rgba(0,0,0,0.88) 10.8%,rgba(0,0,0,0.97) 13.2%,rgba(0,0,0,1) 15%,rgba(0,0,0,1) 85%,rgba(0,0,0,0.97) 86.8%,rgba(0,0,0,0.88) 89.2%,rgba(0,0,0,0.7) 92.5%,rgba(0,0,0,0.45) 95.8%,rgba(0,0,0,0.2) 98.2%,rgba(0,0,0,0) 100%),linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,0.2) 1.7%,rgba(0,0,0,0.45) 3.9%,rgba(0,0,0,0.7) 7.0%,rgba(0,0,0,0.88) 10.1%,rgba(0,0,0,0.97) 12.3%,rgba(0,0,0,1) 14%,rgba(0,0,0,1) 86%,rgba(0,0,0,0.97) 87.7%,rgba(0,0,0,0.88) 89.9%,rgba(0,0,0,0.7) 93.0%,rgba(0,0,0,0.45) 96.1%,rgba(0,0,0,0.2) 98.3%,rgba(0,0,0,0) 100%);mask-composite:intersect}
.contact{background:rgba(255,255,255,.045);border:1px solid var(--line);backdrop-filter:blur(8px)}
/* без ліній-рамок навколо карток і блоків */
.card,.card.app:hover,.card.pc:hover,details,.band,.contact,.topics a{border-color:transparent}

"""
