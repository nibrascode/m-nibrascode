#!/usr/bin/env python3
"""Build the static privacy-policy site for m.nibrascode.com."""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT  # write HTML next to css/, icons/, fonts/

CONTACT_EMAIL = "nibrascode@gmail.com"
DEVELOPER = "NibrasCode (Mahir Aliyev)"

LANGS = ["en", "az", "ar", "tr"]
LANG_META = {
    "en": {"dir": "ltr", "name": "English", "locale": "en"},
    "az": {"dir": "ltr", "name": "Azərbaycan", "locale": "az"},
    "ar": {"dir": "rtl", "name": "العربية", "locale": "ar"},
    "tr": {"dir": "ltr", "name": "Türkçe", "locale": "tr"},
}

UI = {
    "brand_sub": {"en": "Privacy", "az": "Məxfilik", "ar": "الخصوصية", "tr": "Gizlilik"},
    "title_home": {
        "en": "Privacy policies",
        "az": "Məxfilik siyasətləri",
        "ar": "سياسات الخصوصية",
        "tr": "Gizlilik politikaları",
    },
    "kicker": {
        "en": "NibrasCode · Mahir Aliyev",
        "az": "NibrasCode · Mahir Aliyev",
        "ar": "نبراس كود · ماهر علييف",
        "tr": "NibrasCode · Mahir Aliyev",
    },
    "lede": {
        "en": "A quiet home for the privacy policy of every NibrasCode app. Written to be accurate. This site has no analytics, ads or trackers.",
        "az": "NibrasCode tətbiqlərinin məxfilik siyasətləri — bir yerdə, izləməsiz. Mətnlər tətbiqlərin real davranışına uyğun yazılıb.",
        "ar": "موطن هادئ لسياسة الخصوصية الخاصة بكل تطبيق من تطبيقات نبراس كود. كُتبت بدقة، وهذا الموقع بلا تحليلات أو إعلانات أو أدوات تتبّع.",
        "tr": "Her NibrasCode uygulamasının gizlilik politikası için sakin bir yer. Metinler doğru olsun diye yazıldı. Bu sitede analitik, reklam veya izleyici yoktur.",
    },
    "apps_heading": {"en": "Apps", "az": "Tətbiqlər", "ar": "التطبيقات", "tr": "Uygulamalar"},
    "read_policy": {
        "en": "Read the policy",
        "az": "Siyasətə bax",
        "ar": "اقرأ السياسة",
        "tr": "Politikayı oku",
    },
    "back": {
        "en": "All apps",
        "az": "Bütün tətbiqlər",
        "ar": "كل التطبيقات",
        "tr": "Tüm uygulamalar",
    },
    "package": {"en": "Package", "az": "Paket adı", "ar": "اسم الحزمة", "tr": "Paket adı"},
    "updated": {"en": "Last updated", "az": "Son yenilənmə", "ar": "آخر تحديث", "tr": "Son güncelleme"},
    "play": {"en": "Google Play", "az": "Google Play", "ar": "جوجل بلاي", "tr": "Google Play"},
    "web": {"en": "Website", "az": "Sayt", "ar": "الموقع", "tr": "Web sitesi"},
    "github": {"en": "Source on GitHub", "az": "GitHub-da mənbə", "ar": "المصدر على GitHub", "tr": "GitHub’da kaynak"},
    "theme_light": {"en": "Light mode", "az": "İşıqlı rejim", "ar": "الوضع الفاتح", "tr": "Açık tema"},
    "theme_dark": {"en": "Dark mode", "az": "Qaranlıq rejim", "ar": "الوضع الداكن", "tr": "Koyu tema"},
    "footer_dev": {
        "en": "Developer",
        "az": "Tərtibatçı",
        "ar": "المطوّر",
        "tr": "Geliştirici",
    },
    "footer_contact": {"en": "Contact", "az": "Əlaqə", "ar": "التواصل", "tr": "İletişim"},
    "footer_fine": {
        "en": "This website stores only your language and theme choice on your device. It does not set tracking cookies and does not load third-party scripts.",
        "az": "Bu sayt yalnız dil və tema seçiminizi cihazınızda saxlayır. İzləmə çərəzləri yoxdur, üçüncü tərəf skriptləri yüklənmir.",
        "ar": "يحفظ هذا الموقع على جهازك اختيار اللغة والمظهر فقط. لا يضع ملفات تعريف ارتباط للتتبّع ولا يحمّل سكربتات من أطراف ثالثة.",
        "tr": "Bu site yalnızca dil ve tema seçiminizi cihazınızda saklar. İzleme çerezleri koymaz ve üçüncü taraf betikleri yüklemez.",
    },
    "not_found": {"en": "Page not found", "az": "Səhifə tapılmadı", "ar": "الصفحة غير موجودة", "tr": "Sayfa bulunamadı"},
    "not_found_le": {
        "en": "That address is not on this site. You can return to the list of privacy policies.",
        "az": "Bu ünvan saytda yoxdur. Məxfilik siyasətlərinin siyahısına qayıda bilərsiniz.",
        "ar": "هذا العنوان غير موجود في الموقع. يمكنك العودة إلى قائمة سياسات الخصوصية.",
        "tr": "Bu adres sitede yok. Gizlilik politikaları listesine dönebilirsiniz.",
    },
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def prefix_for(lang: str, page: str) -> str:
    """Relative prefix from a page to the site root."""
    # page: "home" or "app"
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

from apps import APPS  # noqa: E402

THEME_BOOT = """<script>(function(){var k="nibras-theme",t=null;try{t=localStorage.getItem(k)}catch(e){}if(t!=="light"&&t!=="dark"){t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}document.documentElement.setAttribute("data-theme",t)})();</script>"""

SUN = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 3v1.5M12 19.5V21M4.9 4.9l1.1 1.1M18 18l1.1 1.1M3 12h1.5M19.5 12H21M4.9 19.1 6 18M18 6l1.1-1.1"/></svg>'''
MOON = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M17.5 13.2A6.8 6.8 0 1 1 10.8 6.5 5.3 5.3 0 0 0 17.5 13.2z"/></svg>'''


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
    tools_langs = []
    for l in LANGS:
        current = "true" if l == lang else "false"
        tools_langs.append(
            f'<a href="{href(l, slug, lang, page)}" hreflang="{LANG_META[l]["locale"]}" lang="{LANG_META[l]["locale"]}" aria-current="{current}">{esc(LANG_META[l]["name"])}</a>'
        )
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
      <nav class="lang-switch" aria-label="Language">{''.join(tools_langs)}</nav>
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
  <div class="card-top">
    <img class="app-icon" src="{icon_src(app['slug'], lang, 'home')}" alt="" width="64" height="64">
    <div>
      <h2>{esc(app['name'][lang])}</h2>
      <p class="pkg">{esc(app['package'])}</p>
    </div>
  </div>
  <p>{esc(app['tagline'][lang])}</p>
  <span class="more">{esc(UI['read_policy'][lang])} →</span>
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
        sections_html.append(f"<h2>{esc(s['title'][lang])}</h2>\n{body}")
    updated = f"{UI['updated'][lang]}: {app['updated'][lang]}"
    return f"""{head(lang, "app", title, desc, abs_url(lang, app['slug']), hreflang_map(app['slug']))}
<body>
{header(lang, "app", app['slug'])}
<main>
  <section class="app-hero">
    <div class="wrap-narrow">
      <a class="back" href="{href(lang, None, lang, 'app')}">← {esc(UI['back'][lang])}</a>
      <div class="app-head">
        <img class="app-icon" src="{icon_src(app['slug'], lang, 'app')}" alt="" width="88" height="88">
        <div>
          <h1 class="display">{esc(app['name'][lang])}</h1>
          <p class="tagline">{esc(app['tagline'][lang])}</p>
          <p class="pkg-line">{esc(UI['package'][lang])}: {esc(app['package'])}</p>
          {app_links(app, lang)}
        </div>
      </div>
    </div>
  </section>
  <section class="policy">
    <div class="wrap-narrow">
      <article class="policy-card">
        <p class="updated">{esc(updated)}</p>
        {''.join(sections_html)}
      </article>
    </div>
  </section>
</main>
{footer(lang, "app")}"""


def render_404() -> str:
    # English 404 with links to all language homes
    links = " · ".join(f'<a href="{href(l, None, "en", "home")}">{esc(LANG_META[l]["name"])}</a>' for l in LANGS)
    return f"""{head("en", "home", "Page not found — NibrasCode", UI["not_found_le"]["en"], "https://m.nibrascode.com/", hreflang_map(None))}
<body>
{header("en", "home")}
<main class="hero">
  <div class="wrap">
    <h1 class="display">{esc(UI["not_found"]["en"])}</h1>
    <p class="lede">{esc(UI["not_found_le"]["en"])}</p>
    <p class="meta-row">{links}</p>
  </div>
</main>
{footer("en", "home")}"""


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    # CSS already has theme toggle sun/moon; add a little CSS for icon swap
    css = (OUT / "css" / "site.css")
    extra = """
.theme-btn .moon{display:none}
html[data-theme="dark"] .theme-btn .sun{display:none}
html[data-theme="dark"] .theme-btn .moon{display:block}
.theme-btn:focus-visible,.lang-switch a:focus-visible,.card:focus-visible,.pill:focus-visible,.brand:focus-visible{
  outline:2px solid var(--accent);outline-offset:3px}
"""
    css.write_text(css.read_text(encoding="utf-8") + extra, encoding="utf-8")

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

    # robots + sitemap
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
