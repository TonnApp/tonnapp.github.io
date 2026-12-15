# Блок контактів і соцмереж унизу всіх сторінок (підключається в build.py).

EMAIL = "shyshakovanton@gmail.com"

# мова: (надпис над заголовком, заголовок, текст, підпис над іконками)
T = {
 "en": ("Contact", "Come say hello.", "Questions, ideas, partnership or app feedback: write to us.", "Follow Tonn"),
 "uk": ("Контакти", "Напишіть нам.", "Запитання, ідеї, співпраця чи відгук про додаток: пишіть.", "Ми в соцмережах"),
 "es": ("Contacto", "Escríbenos.", "Preguntas, ideas, colaboraciones u opiniones sobre las apps: escríbenos.", "Sigue a Tonn"),
 "de": ("Kontakt", "Sag Hallo.", "Fragen, Ideen, Kooperationen oder Feedback zu den Apps: Schreib uns.", "Folge Tonn"),
 "fr": ("Contact", "Écrivez-nous.", "Questions, idées, partenariats ou avis sur les applis : écrivez-nous.", "Suivez Tonn"),
 "pt": ("Contato", "Fale com a gente.", "Dúvidas, ideias, parcerias ou opiniões sobre os apps: escreva para nós.", "Siga a Tonn"),
 "pl": ("Kontakt", "Napisz do nas.", "Pytania, pomysły, współpraca lub opinie o aplikacjach: napisz.", "Obserwuj Tonn"),
 "tr": ("İletişim", "Bize yazın.", "Sorular, fikirler, iş birliği ya da uygulamalar hakkında görüşler: yazın.", "Tonn'u takip edin"),
 "it": ("Contatti", "Scrivici.", "Domande, idee, collaborazioni o pareri sulle app: scrivici.", "Segui Tonn"),
}

# прості контурні іконки 24x24
_YT = '<path fill="currentColor" d="M21.6 7.2a2.5 2.5 0 0 0-1.76-1.77C18.28 5 12 5 12 5s-6.28 0-7.84.43A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.76 1.77C5.72 19 12 19 12 19s6.28 0 7.84-.43a2.5 2.5 0 0 0 1.76-1.77A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8zM10 15.2V8.8l5.4 3.2z"/>'
_TT = '<path fill="currentColor" d="M13.2 3h3.1c.2 2.4 1.9 4.2 4.2 4.4v3.1a7.6 7.6 0 0 1-4.2-1.4v6.2a5.8 5.8 0 1 1-5.8-5.8c.3 0 .6 0 .9.1v3.200a2.700 2.700 0 1 0 1.8 2.500z"/>'
_IG = ('<g fill="none" stroke="currentColor" stroke-width="1.9"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/>'
       '<circle cx="12" cy="12" r="4"/></g><circle cx="17.2" cy="6.8" r="1.25" fill="currentColor"/>')

SOCIALS = (("YouTube", "https://www.youtube.com/@TonnYogApp", _YT),
           ("TikTok", "https://www.tiktok.com/@tonnprosport", _TT),
           ("Instagram", "https://www.instagram.com/tonnprosport/", _IG))

CSS = """
.contact{display:flex;flex-wrap:wrap;gap:28px;justify-content:space-between;align-items:flex-end;margin:56px 0 0;padding:36px clamp(20px,5vw,44px);border-radius:20px;background:#101a14;color:#f1f4ee}
.contact .eb{margin:0 0 6px;font-size:12px;letter-spacing:.28em;text-transform:uppercase;color:#a9d08f}
.contact h2{margin:0 0 10px;font-size:clamp(28px,5vw,40px);line-height:1.15;color:#f6f8f3}
.contact p.tx{margin:0 0 20px;max-width:430px;color:#b4c0b6}
.contact a.mail{font-size:clamp(17px,4.4vw,26px);color:#c4e3a9;text-decoration:none;border-bottom:2px solid #4d6b45;padding-bottom:3px;word-break:break-all}
.contact a.mail:hover{border-color:#c4e3a9}
.contact .fl{margin:0 0 14px;font-size:12px;letter-spacing:.28em;text-transform:uppercase;color:#93a196}
.contact .ic{display:flex;gap:12px}
.contact .ic a{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;border:1px solid #33463a;color:#cfd9d1;transition:.2s}
.contact .ic a:hover,.contact .ic a:focus-visible{background:#c4e3a9;border-color:#c4e3a9;color:#101a14;transform:translateY(-2px)}
footer{margin-top:24px}
"""


def contact(lang):
    eb, h, tx, fl = T[lang]
    icons = "".join(f'<a href="{u}" rel="noopener me" target="_blank" aria-label="{n}" title="{n}">'
                    f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">{p}</svg></a>' for n, u, p in SOCIALS)
    return (f'<section class="contact"><div><p class="eb">{eb}</p><h2>{h}</h2><p class="tx">{tx}</p>'
            f'<a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></div>'
            f'<div><p class="fl">{fl}</p><div class="ic">{icons}</div></div></section>')


# ── відеоогляд на сторінці застосунку ──
VT = {  # заголовок, «Дивитися на YouTube», «Відтворити відео»
 "en": ("Video overview", "Watch on YouTube", "Play video"),
 "uk": ("Відеоогляд", "Дивитися на YouTube", "Відтворити відео"),
 "es": ("Vídeo de presentación", "Ver en YouTube", "Reproducir el vídeo"),
 "de": ("Video-Überblick", "Auf YouTube ansehen", "Video abspielen"),
 "fr": ("Présentation en vidéo", "Voir sur YouTube", "Lire la vidéo"),
 "pt": ("Vídeo de apresentação", "Ver no YouTube", "Reproduzir o vídeo"),
 "pl": ("Przegląd wideo", "Obejrzyj na YouTube", "Odtwórz wideo"),
 "tr": ("Video tanıtım", "YouTube'da izle", "Videoyu oynat"),
 "it": ("Video di presentazione", "Guarda su YouTube", "Riproduci il video"),
}

VIDEO_CSS = """
.video{max-width:760px;margin:0 auto 8px}
.vid{position:relative;display:block;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#000;box-shadow:0 14px 40px rgba(0,0,0,.45)}
.vid img,.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0;object-fit:cover}
.vid .pl{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:rgba(0,0,0,.62);border:2px solid rgba(255,255,255,.85);display:grid;place-items:center;transition:.2s}
.vid .pl::after{content:"";margin-left:6px;border-left:24px solid #fff;border-top:14px solid transparent;border-bottom:14px solid transparent}
.vid:hover .pl,.vid:focus-visible .pl{background:var(--g);transform:scale(1.08)}
iframe.vid{width:100%;border:0}
.vlink{margin:12px 0 0;text-align:center}
"""

VIDEO_JS = (
    "<script>document.addEventListener('click',function(e){var a=e.target.closest('a.vid');if(!a)return;"
    "e.preventDefault();var f=document.createElement('iframe');"
    "f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.v+'?autoplay=1&rel=0';"
    "f.className='vid';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=a.dataset.t;"
    "a.replaceWith(f)});</script>"
)


def video_block(lang, slug, name, videos):
    v = videos.get(slug, {}).get(lang) or videos.get(slug, {}).get("en")
    if not v:
        return ""
    h, watch, play = VT[lang]
    url = f"https://www.youtube.com/watch?v={v['id']}"
    return (f'<h2>{h}</h2><div class="video"><a class="vid" href="{url}" data-v="{v["id"]}" data-t="{name}" rel="noopener" aria-label="{play}: {name}">'
            f'<img src="{SITE_URL}/img/vthumbs/{v["id"]}.webp" width="640" height="360" loading="lazy" alt="{v["title"]}"><span class="pl"></span></a>'
            f'<p class="vlink"><a href="{url}" rel="noopener" target="_blank">{watch} →</a></p></div>{VIDEO_JS}')


SITE_URL = "https://tonnapp.github.io"
