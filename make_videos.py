# Збирає відео оглядів із YouTube для сторінок застосунків: videos.py + локальні прев'ю img/vthumbs/<id>.webp.
# Запускати вручну, коли на каналі зʼявляються нові відео (додайте їх ID в IDS). Лише публічні сторінки YouTube.
import io, json, pathlib, re, urllib.request
import concurrent.futures as cf
from PIL import Image

ROOT = pathlib.Path(__file__).parent
LANGS = ["en", "uk", "es", "de", "fr", "pt", "pl", "tr", "it"]
# slug -> ID відео за мовами (порядок LANGS)
IDS = {
 # докладний огляд з планшета (4–5 хв); для німецької докладного немає, тому коротке відео (0:34)
 "tonnyog":     ["3hv022Hgt-g", "Ii5jCEidpg0", "TkNFwNKLGWo", "zBpRwwb08lI", "2vSimui90Ps", "Flhw5jzm2k0", "Q2qKArT9oBE", "FETLrKR3XNQ", "pK0odYdBL5A"],
 "tonnaim":     ["xLsWu85NKSU", "PNCTlyxG354", "Ash4Vhp0JTE", "k0ttHWVzInE", "3bhDWMbuS0w", "Ez3Ks6BDTo4", "yi2_Kvvzf_Q", "-S5yNPLCIw4", "Uf-QW8HicQQ"],
 "tonnpower":   ["zSoojB7p_Z8", "Zz9rB6tDBEE", "oK-3snf4M1A", "ijd0nyYxuqk", "40TLw4kQDqg", "XRD9FFHONXU", "YhMziuM5o1k", "wAh2-FRnr9I", "GUHvWYjeVrs"],
 "tonnworkout": ["8zhCQN2Jbi8", "iguTUVdnPu4", "FSEAZJhSO-A", "WWrLvIMLr7o", "IxcHURMSnEQ", "e4GeXcMJg0s", "SVbxORi4dY8", "x0XyOhhqeGA", "yb00upHlpZI"],
}
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36", "Accept-Language": "en"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()


def info(vid):
    page = get(f"https://www.youtube.com/watch?v={vid}&hl=en").decode("utf-8", "replace")
    pick = lambda p: (re.search(p, page) or [None, ""])[1]
    title = json.load(io.BytesIO(get(f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json")))["title"]
    date = pick(r'itemprop="uploadDate" content="([^"]+)"') or pick(r'"uploadDate":"([^"]+)"')
    dur = pick(r'itemprop="duration" content="([^"]+)"')
    if not dur:
        ms = pick(r'"lengthSeconds":"(\d+)"')
        dur = f"PT{int(ms) // 60}M{int(ms) % 60}S" if ms else ""
    thumb = None
    for name in ("maxresdefault", "hqdefault"):
        try:
            raw = get(f"https://i.ytimg.com/vi/{vid}/{name}.jpg")
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            if im.width >= 640 or name == "hqdefault":
                w, h = im.size
                if name == "hqdefault":                       # прибрати чорні поля 4:3 -> 16:9
                    top = round(h * 0.125); im = im.crop((0, top, w, h - top))
                thumb = im.resize((640, 360), Image.LANCZOS); break
        except Exception:
            continue
    (ROOT / "img" / "vthumbs").mkdir(exist_ok=True)
    thumb.save(ROOT / "img" / "vthumbs" / f"{vid}.webp", "WEBP", quality=78, method=6)
    return vid, dict(title=title, date=date[:10], dur=dur)


allids = sorted({v for l in IDS.values() for v in l})
with cf.ThreadPoolExecutor(6) as p:
    meta = dict(p.map(info, allids))
bad = [k for k, v in meta.items() if not v["date"] or not v["dur"]]
print("videos", len(meta), "without date/duration:", bad)
out = {slug: {lang: {"id": vid, **meta[vid]} for lang, vid in zip(LANGS, ids)} for slug, ids in IDS.items()}
(ROOT / "videos.py").write_text("# Згенеровано make_videos.py — руками не правити.\nVIDEOS = " + json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
