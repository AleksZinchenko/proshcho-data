# Про Що? — open data

Open data from **[«Про Що?» (Proshcho)](https://proshcho.com)**, a Ukrainian online publication about science, technology and the world. Original short formats, long reads and space statistics in Ukrainian, English and Spanish, free to reuse under **CC BY 4.0**.

Українською — [нижче](#українською). Page on the site: [proshcho.com/vidkryti-dani](https://proshcho.com/vidkryti-dani).

## What's inside

| Path | What | Languages |
|---|---|---|
| `data/numbers.json`, `data/numbers.csv` | **Number of the day**: one figure and the story behind it (scales, records, proportions) | uk, en, es |
| `data/knowledge.json`, `data/knowledge.csv` | **Knowledge of the day**: a short, self-contained fact from science, nature, history or technology | uk, en, es |
| `essays/uk/`, `essays/en/`, `essays/es/` | **Long reads** written by the editors (incl. the series «Ours» about Ukrainian scientists and engineers), Markdown with YAML front matter; `essays/index.json` links the language versions | uk, en, es |
| `data/space/launches_<year>_<lang>.json` | Orbital launches this year: total, failures, by country, by launch site | uk, en |
| `data/space/people_in_space_<lang>.json` | Who is in space right now, by station | uk, en |
| `data/space/objects_in_orbit.json` | Objects in Earth orbit by country, incl. Ukraine | country names uk, es |

Every record links back to its page on proshcho.com. A Ukrainian original is always present; `en`/`es` appear once the translation is published.

**Not included:** photos and illustrations (many belong to third parties) and news articles retold from other media.

The data is refreshed automatically **once a day** (GitHub Actions, `scripts/export.py`) from the public API the website itself uses.

## License and attribution

Texts and data: **[Creative Commons Attribution 4.0 International](LICENSE)**. You may copy, translate, adapt and use them commercially — just credit the source with a link, for example:

> Source: «Про Що?» (proshcho.com), CC BY 4.0 — https://proshcho.com/tsyfry/…

Please link to the specific page from the `url` field when you can.

Space statistics are aggregated by us from [Launch Library 2](https://thespacedevs.com/llapi) (The Space Devs) and [CelesTrak SATCAT](https://celestrak.org/satcat/boxscore.php); please credit those sources too.

Ukrainian originals are written by the editors; English and Spanish versions are prepared with the help of AI. Found a mistake? Open an issue or write via [proshcho.com/contacts](https://proshcho.com/contacts).

## Format

`numbers.json` (the same shape for `knowledge.json`, without `value`):

```json
{
  "slug": "…",
  "posted_at": "2026-08-01T00:00:00+00:00",
  "source_url": null,
  "uk": { "title": "…", "value": "1,2 млн", "text": "…", "url": "https://proshcho.com/tsyfry/…" },
  "en": { "title": "…", "value": "1.2 million", "text": "…", "url": "https://proshcho.com/en/numbers/…" },
  "es": { "title": "…", "value": "1,2 millones", "text": "…", "url": "https://proshcho.com/es/cifras/…" }
}
```

CSV files have the same fields flattened: `title_uk`, `text_uk`, `url_uk`, `title_en`, …

## Citation

See [`CITATION.cff`](CITATION.cff) — GitHub shows a “Cite this repository” button.

---

## Українською

Відкриті дані видання **[«Про Що?»](https://proshcho.com)**: «Цифра дня», «Нове знання дня», «Авторське» (зокрема серія «Наші») і статистика розділу [«Космос зараз»](https://proshcho.com/kosmos) — українською, англійською та іспанською.

Ліцензія **CC BY 4.0**: можна копіювати, перекладати, переробляти й використовувати комерційно — з посиланням на джерело, наприклад: «Джерело: „Про Що?“ (proshcho.com), CC BY 4.0» і посилання на конкретну сторінку з поля `url`.

Фото й ілюстрації не входять (частина належить іншим авторам), як і перекази новин з інших медіа. Дані оновлюються автоматично раз на добу. Знайшли помилку — відкрийте issue або напишіть через [proshcho.com/contacts](https://proshcho.com/contacts).
