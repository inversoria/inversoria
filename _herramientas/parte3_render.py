
# ---------- Renderizado con mejoras SEO ----------
CF_SNIP = '<!-- Cloudflare Web Analytics --><script type=\'module\' src=\'https://static.cloudflareinsights.com/beacon.min.js\' data-cf-beacon=\'{"token": "257c05335ed449fc885e3c52dd6922bf"}\'></script><!-- End Cloudflare Web Analytics -->'
import re
OUT = os.path.abspath(OUT)
ROOT = os.path.dirname(OUT)
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
def fecha_h(s):
    y, m, d = s.split("-"); return f"{int(d)} de {MESES[int(m)-1]} de {y}"
def slugify(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%23121826' stroke='%2378A7E2' stroke-width='4'/%3E%3Ctext x='32' y='41' font-family='Georgia' font-size='24' font-weight='600' text-anchor='middle' fill='%23EDEDE8'%3EIA%3C/text%3E%3C/svg%3E"
ORG = {"@type": "Organization", "name": "InversorIA", "url": SITE, "logo": {"@type": "ImageObject", "url": SITE + "og/logo.png", "width": 512, "height": 512}}
FOOT = '<p class="foot"><a href="../sobre-nosotros.html">Sobre InversorIA</a> · <a href="../aviso-legal.html">Aviso legal</a> · <a href="../privacidad.html">Privacidad</a> · <a href="../cookies.html">Cookies</a></p>'

HEAD = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_tag}</title>
<meta name="description" content="{desc_e}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#050608">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="InversorIA">
<meta property="og:title" content="{title_e}">
<meta property="og:description" content="{desc_e}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{fav}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:wght@600&family=Inter:wght@400;600&display=swap">
<link rel="stylesheet" href="{css}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div class="wrap">
<header class="top">
  <a class="brand" href="{home}"><i>IA</i><b>Inversor<span>IA</span></b></a>
  <a class="back" href="{hub}">← Todos los análisis</a>
</header>
"""

def add_ids_and_toc(body):
    toc, seen = [], set()
    def rep(m):
        txt = re.sub(r"<[^>]+>", "", m.group(1)); i = slugify(txt)
        while i in seen: i += "-2"
        seen.add(i); toc.append((i, txt)); return f'<h2 id="{i}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", rep, body)
    items = "".join(f'<li><a href="#{i}">{html.escape(t, quote=False)}</a></li>' for i, t in toc)
    return body, f'<nav class="toc" aria-label="Índice del artículo"><div class="kicker">En este artículo</div><ol>{items}</ol></nav>'

def faq_ld(body):
    m = re.search(r'<h2[^>]*>Preguntas frecuentes</h2>(.*?)(?=<h2|$)', body, re.S)
    if not m: return None
    qa = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", m.group(1), re.S)
    strip = lambda s: re.sub(r"<[^>]+>", "", s).strip()
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qa]}

def card(a, prefix):
    return (f'<a class="card" href="{prefix}{a["slug"]}.html"><span class="cat">{html.escape(a["cat"])}</span>'
            f'<h3>{html.escape(a["title"])}</h3><p>{html.escape(a["desc"])}</p>'
            f'<span class="when">{fecha_h(a["date"])} · {a["minutes"]} min</span></a>')

for _i, _a in enumerate(ARTS): _a["_i"] = _i
ARTS.sort(key=lambda a: (a["date"], a["_i"]), reverse=True)
idx = []
for a in ARTS:
    url = SITE + "analisis/" + a["slug"] + ".html"
    img = SITE + "og/" + a["slug"] + ".jpg"
    body, toc = add_ids_and_toc(a["body"])
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    graph = [
        {"@type": "Article", "@id": url + "#articulo", "headline": a["title"], "description": a["desc"], "image": [img],
         "datePublished": a["date"], "dateModified": a.get("mod", a["date"]), "inLanguage": "es-ES", "wordCount": words,
         "articleSection": a["cat"], "mainEntityOfPage": url,
         "author": {"@type": "Organization", "name": "Equipo de InversorIA", "url": SITE + "sobre-nosotros.html"}, "publisher": ORG},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "InversorIA", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Análisis", "item": SITE + "analisis/"},
            {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}]
    f = faq_ld(body)
    if f: graph.append(f)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    same = [b for b in ARTS if b is not a and b["cat"] == a["cat"]]
    rest = [b for b in ARTS if b is not a and b["cat"] != a["cat"]]
    rel = (same + rest)[:3]
    title_tag = a["title"] if len(a["title"]) > 52 else a["title"] + " | InversorIA"
    out = HEAD.format(title_tag=html.escape(title_tag), title_e=html.escape(a["title"]), desc_e=html.escape(a["desc"]), url=url, img=img,
                      og_type="article", fav=FAVICON, css="estilo.css", ld=ld, home="../", hub="./")
    out += f"""<nav class="crumbs" aria-label="Ruta"><a href="../">Inicio</a> › <a href="./">Análisis</a> › <span>{html.escape(a["cat"])}</span></nav>
<article>
  <div class="kicker">Análisis · {html.escape(a["cat"])}</div>
  <h1>{html.escape(a["title"])}</h1>
  <p class="lede">{html.escape(a["desc"])}</p>
  <div class="meta"><span>Por el <a href="../sobre-nosotros.html">equipo de InversorIA</a></span><time datetime="{a["date"]}">{fecha_h(a["date"])}</time><span>{a["minutes"]} min de lectura</span></div>
{toc}
{body}
  <p class="legal"><strong>Contenido educativo · No es una recomendación de inversión.</strong> Este artículo explica conceptos generales y no tiene en cuenta tu situación personal. Antes de tomar decisiones financieras, consulta a un profesional autorizado.</p>
</article>
<section class="related"><h2>Sigue aprendiendo</h2><div class="cards">{"".join(card(b, "") for b in rel)}</div></section>
<div class="more"><a href="./">Ver todos los análisis →</a></div>
{FOOT}
</div>
{CF_SNIP}
</body>
</html>
"""
    open(os.path.join(OUT, a["slug"] + ".html"), "w", encoding="utf-8").write(out)
    idx.append({k: a[k] for k in ("slug", "cat", "title", "desc", "date", "minutes")})
json.dump({"articulos": idx}, open(os.path.join(OUT, "articulos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------- Página índice de Análisis (enlaces rastreables sin JavaScript) ----------
hub_url = SITE + "analisis/"
cats = []
for a in ARTS:
    if a["cat"] not in cats: cats.append(a["cat"])
hub_ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "name": "Análisis y explicaciones de inversión", "url": hub_url, "inLanguage": "es-ES", "publisher": ORG,
     "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + "analisis/" + a["slug"] + ".html", "name": a["title"]} for i, a in enumerate(ARTS)]}},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "InversorIA", "item": SITE},
                                                    {"@type": "ListItem", "position": 2, "name": "Análisis", "item": hub_url}]}]}, ensure_ascii=False)
hub_desc = "Guías y análisis de inversión y economía explicados sin tecnicismos: ETF, interés compuesto, inflación, Ibex 35, tipos de interés, Euríbor y más."
out = HEAD.format(title_tag="Análisis de inversión y economía explicados fácil | InversorIA", title_e="Análisis de inversión y economía | InversorIA",
                  desc_e=html.escape(hub_desc), url=hub_url, img=SITE + "og/inversoria.jpg", og_type="website", fav=FAVICON, css="estilo.css", ld=hub_ld, home="../", hub="./")
out = out.replace('<a class="back" href="./">← Todos los análisis</a>', '<a class="back" href="../">← Volver a la portada</a>')
secs = f'<section class="related"><h2>Todos los análisis</h2><div class="cards">{"".join(card(a, "") for a in ARTS)}</div></section>'
out += f"""<nav class="crumbs" aria-label="Ruta"><a href="../">Inicio</a> › <span>Análisis</span></nav>
<article class="hub">
  <div class="kicker">Para entenderlo</div>
  <h1>Análisis y explicaciones de inversión</h1>
  <p class="lede">Lo que hay detrás de las noticias, explicado sin tecnicismos. Guías para entender la economía, la bolsa y tu dinero.</p>
</article>
{secs}
<div class="more"><a href="../">Ir a las noticias de hoy →</a></div>
{FOOT}
</div>
{CF_SNIP}
</body>
</html>
"""
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(out)

# ---------- Tarjetas estáticas en la portada (Google las ve sin ejecutar JavaScript) ----------
home = os.path.join(ROOT, "index.html")
h = open(home, encoding="utf-8").read()
static = "".join(
    f'<a class="art glass" href="analisis/{a["slug"]}.html"><span class="cat">{html.escape(a["cat"])}</span><h3>{html.escape(a["title"])}</h3>'
    f'<p>{html.escape(a["desc"])}</p><div class="foot"><span>{fecha_h(a["date"])} · {a["minutes"]} min</span><b>Leer →</b></div></a>' for a in ARTS)
h = re.sub(r'<div class="articles" id="articles">.*?</div><!--/articles-->|<div class="articles" id="articles">.*?</p></div>',
           lambda m: f'<div class="articles" id="articles">{static}</div><!--/articles-->', h, count=1, flags=re.S)
open(home, "w", encoding="utf-8").write(h)

# ---------- Sitemap ----------
today = max(a.get("mod", a["date"]) for a in ARTS)
urls = [(SITE, today, "daily", "1.0"), (hub_url, today, "weekly", "0.9")]
urls += [(SITE + "analisis/" + a["slug"] + ".html", a.get("mod", a["date"]), "monthly", "0.8") for a in ARTS]
urls += [(SITE + p, "2026-12-12", "yearly", "0.3") for p in ("sobre-nosotros.html", "aviso-legal.html", "privacidad.html", "cookies.html")]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sm += "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n    <changefreq>{c}</changefreq>\n    <priority>{p}</priority>\n  </url>\n" for u, d, c, p in urls)
sm += "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)

# ---------- Lista para imágenes de redes ----------
json.dump([{"slug": a["slug"], "cat": a["cat"], "title": a["title"]} for a in ARTS], open(os.path.join(ROOT, "_herramientas", "og-list.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok", len(idx), "artículos")
