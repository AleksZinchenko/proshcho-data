"""Вивантаження відкритих даних «Про Що?» (proshcho.com) у теки data/ і essays/.

Читає лише публічні дані сайту через REST Supabase з публічним (anon) ключем — тим самим,
що й браузер читача. Лише стандартна бібліотека Python.

    SUPABASE_URL=… SUPABASE_ANON_KEY=… python scripts/export.py
"""
import csv
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://proshcho.com"
URL = os.environ["SUPABASE_URL"].rstrip("/")
KEY = os.environ["SUPABASE_ANON_KEY"]
LANGS = ("en", "es")
NOTE_PATH = {
    "uk": {"knowledge": "/znannya", "number": "/tsyfry"},
    "en": {"knowledge": "/en/knowledge", "number": "/en/numbers"},
    "es": {"knowledge": "/es/saber", "number": "/es/cifras"},
}
ARTICLE_PATH = {"uk": "/article", "en": "/en/article", "es": "/es/articulo"}


def get(table, query):
    rows, start = [], 0
    while True:
        req = urllib.request.Request(
            f"{URL}/rest/v1/{table}?{query}",
            headers={"apikey": KEY, "Authorization": f"Bearer {KEY}", "Range": f"{start}-{start + 999}"},
        )
        with urllib.request.urlopen(req, timeout=60) as r:
            page = json.load(r)
        rows += page
        if len(page) < 1000:
            return rows
        start += 1000


def note_body(text, title):
    """Текст нотатки без першого рядка-заголовка (як на сайті)."""
    t = (text or "").strip()
    first, _, rest = t.partition("\n")
    return rest.strip() if title and first.strip() == title.strip() and rest.strip() else t


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def notes():
    tr = {}
    for t in get("published_note_translations", "select=kind,lang,slug,title,value,body,uk_slug"):
        tr.setdefault((t["kind"], t["uk_slug"]), {})[t["lang"]] = t
    for kind, table in (("number", "number_notes"), ("knowledge", "knowledge_notes")):
        cols = "slug,title,text,source_url,posted_at" + (",value" if kind == "number" else "")
        items, flat = [], []
        for n in get(table, f"select={cols}&is_active=eq.true&slug=not.is.null&order=posted_at.asc"):
            item = {
                "slug": n["slug"],
                "posted_at": n["posted_at"],
                "source_url": n.get("source_url"),
                "uk": {"title": n["title"], **({"value": n["value"]} if kind == "number" else {}),
                       "text": note_body(n["text"], n["title"]),
                       "url": f"{SITE}{NOTE_PATH['uk'][kind]}/{n['slug']}"},
            }
            row = {"slug": n["slug"], "posted_at": n["posted_at"], "source_url": n.get("source_url") or ""}
            for lang in ("uk", *LANGS):
                if lang != "uk":
                    t = tr.get((kind, n["slug"]), {}).get(lang)
                    if not t:
                        continue
                    item[lang] = {"title": t["title"], **({"value": t["value"]} if kind == "number" else {}),
                                  "text": t["body"], "url": f"{SITE}{NOTE_PATH[lang][kind]}/{t['slug']}"}
                for k, v in item[lang].items():
                    row[f"{k}_{lang}"] = v
            items.append(item)
            flat.append(row)
        name = "numbers" if kind == "number" else "knowledge"
        write_json(ROOT / "data" / f"{name}.json", items)
        fields = ["slug", "posted_at", "source_url"] + [
            f"{k}_{l}" for l in ("uk", *LANGS) for k in (("title", "value", "text", "url") if kind == "number" else ("title", "text", "url"))]
        write_csv(ROOT / "data" / f"{name}.csv", flat, fields)
        print(name, len(items))


def space():
    rows = {r["id"]: r for r in get("space_data", "select=id,data,updated_at&id=in.(now,now_en,orbits)")}
    out = ROOT / "data" / "space"
    for lang, key in (("uk", "now"), ("en", "now_en")):
        d = rows[key]["data"]
        write_json(out / f"launches_{d['year']}_{lang}.json", {
            "updated": rows[key]["updated_at"],
            "source": "Launch Library 2 (The Space Devs), aggregated by proshcho.com",
            "year": d["year"], "launches_total": d.get("yearTotal"), "failures": d.get("yearFailures"),
            "planned_rest_of_year": d.get("plannedRestOfYear"),
            "by_country": d.get("byCountry"),
            "launch_sites": [{k: s[k] for k in ("name", "n", "lat", "lon") if k in s} for s in d.get("sites", [])],
        })
        write_json(out / f"people_in_space_{lang}.json", {
            "updated": rows[key]["updated_at"],
            "source": "Launch Library 2 (The Space Devs), compiled by proshcho.com",
            "people": d.get("people"), "stations": d.get("stations"),
        })
    st = rows["orbits"]["data"].get("stats", {})
    write_json(out / "objects_in_orbit.json", {
        "updated": st.get("updated") or rows["orbits"]["updated_at"],
        "source": "CelesTrak SATCAT boxscore, compiled by proshcho.com",
        **{k: v for k, v in st.items() if k != "updated"},
    })
    print("space ok")


IMG = re.compile(r"^\s*!\[")  # рядок-картинка (у підписі бувають дужки) — прибираємо цілком
VIDEO = re.compile(r"^\s*\[[^\]]*\]\([^)]*\.(?:mp4|webm)[^)]*\)\s*$", re.I)


def clean_md(md):
    lines = [l for l in (md or "").splitlines() if not IMG.match(l) and not VIDEO.match(l)]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"


def front(**kv):
    return "---\n" + "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in kv.items() if v) + "---\n\n"


def essays():
    arts = get("published_articles", "select=id,slug,title,summary_short,content_markdown,published_at,metadata&format=eq.essay&order=published_at.asc")
    trs = {}
    if arts:
        ids = ",".join(a["id"] for a in arts)
        for t in get("published_translations", f"select=lang,slug,title,summary_short,content_markdown,article_id&article_id=in.({ids})"):
            trs.setdefault(t["article_id"], []).append(t)
    index = []
    for a in arts:
        author = (a.get("metadata") or {}).get("author")
        url = f"{SITE}{ARTICLE_PATH['uk']}/{a['slug']}"
        (ROOT / "essays" / "uk").mkdir(parents=True, exist_ok=True)
        (ROOT / "essays" / "uk" / f"{a['slug']}.md").write_text(
            front(title=a["title"], author=author, date=a["published_at"][:10], lang="uk", url=url, license="CC BY 4.0")
            + f"# {a['title']}\n\n{a['summary_short'] or ''}\n\n" + clean_md(a["content_markdown"]), encoding="utf-8")
        entry = {"slug": a["slug"], "date": a["published_at"][:10], "author": author, "uk": {"title": a["title"], "url": url}}
        for t in trs.get(a["id"], []):
            turl = f"{SITE}{ARTICLE_PATH[t['lang']]}/{t['slug']}"
            (ROOT / "essays" / t["lang"]).mkdir(parents=True, exist_ok=True)
            (ROOT / "essays" / t["lang"] / f"{t['slug']}.md").write_text(
                front(title=t["title"], author=author, date=a["published_at"][:10], lang=t["lang"], url=turl,
                      original=url, license="CC BY 4.0")
                + f"# {t['title']}\n\n{t['summary_short'] or ''}\n\n" + clean_md(t["content_markdown"]), encoding="utf-8")
            entry[t["lang"]] = {"title": t["title"], "url": turl}
        index.append(entry)
    write_json(ROOT / "essays" / "index.json", index)
    print("essays", len(index))


if __name__ == "__main__":
    notes()
    space()
    essays()
