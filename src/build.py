#!/usr/bin/env python3
"""Build the static privacy-policy site for m.nibrascode.com."""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT  # write HTML next to css/, icons/, fonts/

CONTACT_EMAIL = "nibrascode@gmail.com"
DEVELOPER = "NibrasCode (Mahir Aliyev)"

from i18n_ui import LANGS, LANG_META, UI  # noqa: E402
from apps import APPS as RAW_APPS  # noqa: E402
from i18n_expand import expand_apps  # noqa: E402

APPS = expand_apps(RAW_APPS)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def prefix_for(lang: str, page: str) -> str:
    """Relative prefix from a page to the site root."""
    if lang == "en":
        return "" if page == "home" else "../"
    return "../" if page == "home" else "../../"


def href(lang: str, slug: str | None, from_lang: str, from_page: str) -> str:
    root = prefix_for(from_lang, from_page)
    if lang == "en":
        return f"{root}{slug}/" if slug else root or "./"
    return f"{root}{lang}/{slug}/" if slug else f"{root}{lang}/"


def asset(path: str, lang: str, page: str) -> str:
    return prefix_for(lang, page) + path


THEME_BOOT = """<script>(function(){var k="nibras-theme",t=null;try{t=localStorage.getItem(k)}catch(e){}if(t!=="light"&&t!=="dark"){t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}document.documentElement.setAttribute("data-theme",t)})();</script>"""

SUN = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 3v1.5M12 19.5V21M4.9 4.9l1.1 1.1M18 18l1.1 1.1M3 12h1.5M19.5 12H21M4.9 19.1 6 18M18 6l1.1-1.1"/></svg>'''
MOON = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M17.5 13.2A6.8 6.8 0 1 1 10.8 6.5 5.3 5.3 0 0 0 17.5 13.2z"/></svg>'''
CHEVRON = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'''
CHEVRON_DOWN = '''<svg class="lang-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'''


def page_title(lang: str, app=None) -> str:
    if app:
        return f"{app['name'][lang]} — {UI['brand_sub'][lang]}"
    return f"{UI['title_home'][lang]} — NibrasCode"


def head(lang: str, page: str, title: str, desc: str, canonical_path: str, hreflangs: dict[str, str]) -> str:
    pre = prefix_for(lang, page)
    alt = "\n".join(
        f'  <link rel="alternate" hreflang="{LANG_META[l]["locale"]}" href="{esc(u)}">'
        for l, u in hreflangs.items()
    )
    alt += f'\n  <link rel="alternate" hreflang="x-default" href="{esc(hreflangs["en"])}">'
    return f"""<!DOCTYPE html>
<html lang="{LANG_META[lang]['locale']}" dir="{LANG_META[lang]['dir']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="theme-color" content="#1d4a3c" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#10120e" media="(prefers-color-scheme: dark)">
  <meta name="color-scheme" content="light dark">
  <link rel="canonical" href="{esc(canonical_path)}">
{alt}
  <link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
  <link rel="preload" href="{pre}fonts/InstrumentSans.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{pre}css/site.css">
  {THEME_BOOT}
</head>"""


def header(lang: str, page: str, slug: str | None = None) -> str:
    home = href(lang, None, lang, page)
    items = []
    for l in LANGS:
        current = "true" if l == lang else "false"
        items.append(
            f'<a href="{href(l, slug, lang, page)}" hreflang="{LANG_META[l]["locale"]}" lang="{LANG_META[l]["locale"]}" role="option" aria-selected="{current}" aria-current="{current}">{esc(LANG_META[l]["name"])}</a>'
        )
    label = esc(UI["language"][lang])
    current_name = esc(LANG_META[lang]["name"])
    return f"""<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{home}">
      <span class="brand-mark">m</span>
      <span class="brand-text">
        <span class="brand-name">NibrasCode</span>
        <span class="brand-sub">{esc(UI['brand_sub'][lang])}</span>
      </span>
    </a>
    <div class="header-tools">
      <details class="lang-drop">
        <summary class="lang-summary" aria-label="{label}">
          <span class="lang-current" lang="{LANG_META[lang]['locale']}">{current_name}</span>
          {CHEVRON_DOWN}
        </summary>
        <div class="lang-menu" role="listbox" aria-label="{label}">
          {''.join(items)}
        </div>
      </details>
      <button type="button" class="theme-btn" id="theme-toggle" data-label-light="{esc(UI['theme_light'][lang])}" data-label-dark="{esc(UI['theme_dark'][lang])}" aria-label="{esc(UI['theme_dark'][lang])}">
        <span class="sun">{SUN}</span>
        <span class="moon">{MOON}</span>
      </button>
    </div>
  </div>
</header>"""


def footer(lang: str, page: str) -> str:
    pre = prefix_for(lang, page)
    return f"""<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <div><strong>{esc(UI['footer_dev'][lang])}:</strong> {esc(DEVELOPER)}</div>
      <div><strong>{esc(UI['footer_contact'][lang])}:</strong> <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></div>
    </div>
    <div>m.nibrascode.com</div>
  </div>
  <div class="wrap"><p class="fine">{esc(UI['footer_fine'][lang])}</p></div>
</footer>
<script src="{pre}js/site.js" defer></script>
</body>
</html>
"""


def abs_url(lang: str, slug: str | None) -> str:
    if lang == "en":
        return f"https://m.nibrascode.com/{slug}/" if slug else "https://m.nibrascode.com/"
    return f"https://m.nibrascode.com/{lang}/{slug}/" if slug else f"https://m.nibrascode.com/{lang}/"


def hreflang_map(slug: str | None) -> dict[str, str]:
    return {l: abs_url(l, slug) for l in LANGS}


def icon_src(slug: str, lang: str, page: str) -> str:
    return asset(f"icons/{slug}.png", lang, page)


def app_links(app: dict, lang: str) -> str:
    pills = []
    if app.get("play"):
        url = f"https://play.google.com/store/apps/details?id={app['package']}"
        pills.append(f'<a class="pill" href="{esc(url)}" rel="noopener noreferrer">{esc(UI["play"][lang])}</a>')
    if app.get("web"):
        pills.append(f'<a class="pill" href="{esc(app["web"])}" rel="noopener noreferrer">{esc(UI["web"][lang])}</a>')
    if app.get("github"):
        pills.append(f'<a class="pill" href="{esc(app["github"])}" rel="noopener noreferrer">{esc(UI["github"][lang])}</a>')
    return f'<div class="links">{"".join(pills)}</div>' if pills else ""


def render_home(lang: str) -> str:
    title = page_title(lang)
    desc = UI["lede"][lang]
    cards = []
    for i, app in enumerate(APPS):
        url = href(lang, app["slug"], lang, "home")
        cards.append(f"""<a class="card" href="{url}" style="--i:{i}">
  <img class="app-icon" src="{icon_src(app['slug'], lang, 'home')}" alt="" width="48" height="48">
  <div class="card-body">
    <h2>{esc(app['name'][lang])}</h2>
    <p class="pkg" dir="ltr">{esc(app['package'])}</p>
    <p class="tagline">{esc(app['tagline'][lang])}</p>
  </div>
  <span class="more">{CHEVRON}<span class="sr-only">{esc(UI['read_policy'][lang])}</span></span>
</a>""")
    return f"""{head(lang, "home", title, desc, abs_url(lang, None), hreflang_map(None))}
<body>
{header(lang, "home")}
<main>
  <section class="hero">
    <div class="wrap">
      <p class="kicker">{esc(UI['kicker'][lang])}</p>
      <h1 class="display">{esc(UI['title_home'][lang])}</h1>
      <p class="lede">{esc(UI['lede'][lang])}</p>
    </div>
  </section>
  <section class="wrap" aria-label="{esc(UI['apps_heading'][lang])}">
    <div class="grid">
      {''.join(cards)}
    </div>
  </section>
</main>
{footer(lang, "home")}"""


def render_app(lang: str, app: dict) -> str:
    title = page_title(lang, app)
    desc = app["tagline"][lang]
    sections_html = []
    for s in app["sections"]:
        paras = s["paras"][lang]
        body = "".join(f"<p>{esc(p)}</p>" for p in paras)
        sections_html.append(
            f"""<details class="acc">
        <summary>
          <span class="acc-title">{esc(s['title'][lang])}</span>
          <span class="acc-icon" aria-hidden="true"></span>
        </summary>
        <div class="acc-panel"><div class="acc-inner">{body}</div></div>
      </details>"""
        )
    updated = f"{UI['updated'][lang]}: {app['updated'][lang]}"
    return f"""{head(lang, "app", title, desc, abs_url(lang, app['slug']), hreflang_map(app['slug']))}
<body>
{header(lang, "app", app['slug'])}
<main>
  <section class="app-hero">
    <div class="wrap-narrow">
      <a class="back" href="{href(lang, None, lang, 'app')}"><span class="back-chevron" aria-hidden="true"></span> {esc(UI['back'][lang])}</a>
      <div class="app-head">
        <img class="app-icon" src="{icon_src(app['slug'], lang, 'app')}" alt="" width="88" height="88">
        <div>
          <h1 class="display">{esc(app['name'][lang])}</h1>
          <p class="tagline">{esc(app['tagline'][lang])}</p>
          <p class="pkg-line">{esc(UI['package'][lang])}: <span dir="ltr">{esc(app['package'])}</span></p>
          {app_links(app, lang)}
        </div>
      </div>
    </div>
  </section>
  <section class="policy">
    <div class="wrap-narrow">
      <article class="policy-card">
        <p class="updated">{esc(updated)}</p>
        <div class="accordion">
        {''.join(sections_html)}
        </div>
      </article>
    </div>
  </section>
</main>
{footer(lang, "app")}"""


def render_404() -> str:
    links = "".join(
        f'<a class="pill" href="{href(l, None, "en", "home")}">{esc(LANG_META[l]["name"])}</a>'
        for l in LANGS
    )
    return f"""{head("en", "home", "Page not found — NibrasCode", UI["not_found_le"]["en"], "https://m.nibrascode.com/", hreflang_map(None))}
<body>
{header("en", "home")}
<main class="hero">
  <div class="wrap">
    <h1 class="display">{esc(UI["not_found"]["en"])}</h1>
    <p class="lede">{esc(UI["not_found_le"]["en"])}</p>
    <p class="lang-404">{links}</p>
  </div>
</main>
{footer("en", "home")}"""


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write(OUT / "index.html", render_home("en"))
    write(OUT / "404.html", render_404())
    for lang in LANGS:
        if lang != "en":
            write(OUT / lang / "index.html", render_home(lang))
        for app in APPS:
            if lang == "en":
                write(OUT / app["slug"] / "index.html", render_app(lang, app))
            else:
                write(OUT / lang / app["slug"] / "index.html", render_app(lang, app))

    urls = []
    for lang in LANGS:
        urls.append(abs_url(lang, None))
        for app in APPS:
            urls.append(abs_url(lang, app["slug"]))
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "\n".join(f"  <url><loc>{esc(u)}</loc></url>" for u in urls) + "\n</urlset>\n"
    write(OUT / "sitemap.xml", sitemap)
    write(OUT / "robots.txt", "User-agent: *\nAllow: /\nSitemap: https://m.nibrascode.com/sitemap.xml\n")
    print(f"Wrote {len(urls)} pages + 404, robots, sitemap")


if __name__ == "__main__":
    main()
