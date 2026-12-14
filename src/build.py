"""Builds the Upaio website.
   site/      -> the deployable static site (upload this folder to any host)
   preview/   -> one self-contained page for the Claude preview
Run: python3 build.py"""
import base64, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SRC = ROOT / "src"
DOMAIN = "https://upaio.in"  # change here if the domain changes

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700'
         '&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">'
         # Indian scripts appear in only a few words, so load just those letters (much smaller download)
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Devanagari:wght@400;500'
         '&family=Noto+Sans+Kannada:wght@400;500&text=%E0%A4%89%E0%A4%AA%E0%A4%BE%E0%A4%AF%E0%A4%B9%E0%A4%BF%E0%A4%A8%E0%A5%8D%E0%A4%A6%E0%A5%80'
         '%E0%B2%89%E0%B2%AA%E0%B2%BE%E0%B2%AF%E0%B2%95%E0%B2%A8%E0%B3%8D%E0%B2%A1&display=swap">')

TITLE = "AI Consultant in Bengaluru for Business Automation | Upaio"
DESC = ("AI consultancy in Bengaluru (Bangalore). Upaio finds where your business loses time, then sets up "
        "AI automation for sales, WhatsApp, AI calls and customer service.")
OG_TITLE = "Upaio | AI that multiplies people"
OG_DESC = ("The world says AI is taking jobs. We say AI multiplies people. An AI consultancy in Bengaluru that "
           "diagnoses your business first, then sets up AI workflows your team actually uses.")
LASTMOD = "2026-12-14"

SERVICES = ["Sales automation and CRM", "AI voice calls", "WhatsApp Business automation",
            "Instagram reels and carousels", "Ads and digital marketing", "SEO and Google visibility",
            "AI customer service", "Data, reports and insights", "AI team training",
            "AI readiness diagnostic", "Workflow automation", "AI assistants and chatbots",
            "AI launch kit for new ventures", "Custom AI agents"]


def faq_items(html):
    """Read the FAQ from body.html so the FAQ schema always matches the page."""
    import html as h
    out = []
    for q, a in re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", html, re.S):
        a = re.sub(r"<[^>]+>", "", a)
        out.append({"@type": "Question", "name": h.unescape(q),
                    "acceptedAnswer": {"@type": "Answer", "text": h.unescape(a)}})
    return out


def jsonld(body_html):
    import json
    biz = {
        "@type": ["ProfessionalService", "LocalBusiness"],
        "@id": DOMAIN + "/#business",
        "name": "Upaio",
        "alternateName": "Upaio AI Consultancy",
        "slogan": "AI that multiplies people.",
        "description": ("AI consultancy in Bengaluru that diagnoses business problems and solves them with AI "
                        "tools and workflows for sales, WhatsApp, AI calls, marketing and customer service."),
        "url": DOMAIN + "/",
        "logo": DOMAIN + "/assets/img/upaio-app-icon.png",
        "image": DOMAIN + "/assets/img/og-image.jpg",
        "telephone": "+91-70191-37388",
        "address": {"@type": "PostalAddress", "addressLocality": "Bengaluru",
                    "addressRegion": "Karnataka", "addressCountry": "IN"},
        "areaServed": [{"@type": "City", "name": "Bengaluru", "sameAs": "https://en.wikipedia.org/wiki/Bengaluru"},
                       {"@type": "Country", "name": "India"}],
        "contactPoint": {"@type": "ContactPoint", "telephone": "+91-70191-37388", "contactType": "sales",
                         "availableLanguage": ["English", "Hindi", "Kannada"]},
        "founder": {"@type": "Person", "name": "Biju M K", "jobTitle": "Founder"},
        "knowsAbout": ["Artificial intelligence consulting", "AI automation for small business",
                       "Business process automation", "WhatsApp automation", "AI voice agents",
                       "AI chatbots", "Generative AI", "Digital marketing"],
        "knowsLanguage": ["en", "hi", "kn"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "AI consulting and automation services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}}
                                                for n in SERVICES]},
        # Add profile links here as they go live (Google Business Profile, LinkedIn, Instagram):
        "sameAs": ["https://www.linkedin.com/company/upaio"],
    }
    if not biz["sameAs"]:
        del biz["sameAs"]
    graph = [
        {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "Upaio",
         "inLanguage": "en-IN", "publisher": {"@id": DOMAIN + "/#business"}},
        biz,
        {"@type": "FAQPage", "@id": DOMAIN + "/#faq", "mainEntity": faq_items(body_html)},
    ]
    return ('<script type="application/ld+json">'
            + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
            + '</script>')


def head(title, desc, path="/", extra="", og_title=None, og_desc=None):
    og_title = og_title or title
    og_desc = og_desc or desc
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{DOMAIN}{path}">
<meta name="theme-color" content="#007A8A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Upaio">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Upaio, AI that multiplies people. AI consultancy in Bengaluru.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{og_desc}">
<meta name="twitter:image" content="{DOMAIN}/assets/img/og-image.jpg">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/upaio-app-icon.png">
{FONTS}
<link rel="stylesheet" href="/assets/css/site.css">
{extra}
</head>
<body>
"""


body = (SRC / "body.html").read_text()
TAIL = '\n<script src="/assets/js/site.js" defer></script>\n</body>\n</html>\n'

(SITE / "index.html").write_text(
    head(TITLE, DESC, "/", jsonld(body), OG_TITLE, OG_DESC) + body + TAIL)

simple_header = """<header class="site-header"><div class="wrap">
<a class="logo" href="/" aria-label="Upaio home"><img src="/assets/img/upaio-horizontal-color.svg" alt="Upaio" width="101" height="38"></a>
<a class="btn btn-teal" href="/#contact" style="padding:9px 18px;font-size:.9rem">Book a discovery call</a>
</div></header>"""
simple_footer = """<footer class="site-footer"><div class="wrap">
<img src="/assets/img/upaio-horizontal-reverse.svg" alt="Upaio" width="85" height="32">
<p>Upaio · Bengaluru, India · AI that multiplies people.</p></div></footer>"""

privacy = """<main class="page"><div class="wrap prose">
<p class="label ai">Privacy note</p>
<h1>How we use your details</h1>
<p class="muted">Last updated: 10 December 2026</p>
<p>When you use the contact form, it opens WhatsApp with your message filled in, and we receive it only if you press send. The message holds your name, business name, phone number, email, team size and the problem you describe, as you entered them. We use these only to reply to your enquiry and to prepare for a discovery call.</p>
<h2>What we do not do</h2>
<p>This website does not use tracking cookies or analytics. We do not sell your details, and we do not add you to marketing lists without your permission.</p>
<h2>Where it is kept</h2>
<p>Your enquiry is kept in our WhatsApp Business account (provided by Meta) and in our customer records. We keep it for as long as we are in touch, and delete it when you ask.</p>
<h2>Your rights</h2>
<p>Under India's Digital Personal Data Protection Act, 2023, you can ask us to see, correct or delete your details at any time. Message us on WhatsApp at <a href="https://wa.me/917019137388">+91 70191 37388</a>.</p>
<p><a href="/">Back to the home page</a></p>
</div></main>"""
(SITE / "privacy.html").write_text(
    head("Privacy note | Upaio", "How Upaio uses the details you send through its website.", "/privacy")
    + simple_header + privacy + simple_footer + "\n</body>\n</html>\n")

notfound = """<main class="page"><div class="wrap prose">
<p class="label ai">Page not found</p>
<h1>This page is not here.</h1>
<p class="muted">The link may be old, or the address may have a typo.</p>
<p><a class="btn btn-teal" href="/">Go to the home page</a></p>
</div></main>"""
(SITE / "404.html").write_text(
    head("Page not found | Upaio", "This page could not be found.", "/404.html")
    .replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    + simple_header + notfound + simple_footer + "\n</body>\n</html>\n")


# ---- Service and content pages: src/pages/<slug>.html, served at /<slug> ----
def page_jsonld(slug, m, html):
    import json
    url = f"{DOMAIN}/{slug}"
    graph = [
        {"@type": "Service", "@id": url + "#service", "name": m["service"], "url": url,
         "description": m["desc"], "provider": {"@id": DOMAIN + "/#business"},
         "areaServed": {"@type": "City", "name": "Bengaluru"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": m["h1"], "item": url}]},
    ]
    faqs = faq_items(html)
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faqs})
    return ('<script type="application/ld+json">'
            + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
            + '</script>')

PAGES = []
for p in sorted((SRC / "pages").glob("*.html")):
    import json
    raw = p.read_text()
    meta = json.loads(re.match(r"<!--meta\s*(.*?)-->", raw, re.S).group(1))
    content = raw.split("-->", 1)[1]
    PAGES.append((p.stem, meta))
    (SITE / p.name).write_text(
        head(meta["title"], meta["desc"], "/" + p.stem, page_jsonld(p.stem, meta, content))
        + simple_header + content + simple_footer + "\n</body>\n</html>\n")

(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
(SITE / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{DOMAIN}/</loc><lastmod>{LASTMOD}</lastmod></url>
  <url><loc>{DOMAIN}/privacy</loc><lastmod>{LASTMOD}</lastmod></url>
""" + "".join(f"  <url><loc>{DOMAIN}/{slug}</loc><lastmod>{m['lastmod']}</lastmod></url>\n" for slug, m in PAGES) + """</urlset>
""")

(SITE / "_headers").write_text("/assets/*\n  Cache-Control: public, max-age=86400, stale-while-revalidate=604800\n")
(SITE / "llms.txt").write_text(f"""# Upaio

> Upaio is an AI consultancy in Bengaluru (Bangalore), Karnataka, India. It diagnoses where a business loses time, money and customers, then sets up AI tools and workflows so each person on the team does more. Core message: "The world says AI is taking jobs. We say AI multiplies people." Results are measured against each client's own starting point (their "n"), not promised up front.

## Services
""" + "".join(f"- {n}\n" for n in SERVICES) + f"""
## Who it serves
Small and mid-size businesses, family businesses and startups in Bengaluru and across India: retail and D2C, manufacturing, clinics, real estate, education, professional services, hospitality.

## How to engage
Free 30-minute discovery call, then a fixed-price diagnostic (about 2 weeks), then 4 to 8 week build sprints, then ongoing support.

## Service pages
""" + "".join(f"- {m['h1']}: {DOMAIN}/{slug}\n" for slug, m in PAGES) + f"""
## Contact
- Website: {DOMAIN}/
- WhatsApp: +91 70191 37388 (https://wa.me/917019137388)
- LinkedIn: https://www.linkedin.com/company/upaio
- Founder: Biju M K
""")

# ---- Preview: one self-contained page (the Artifact host adds its own <head>) ----
def data_uri(rel):
    p = SITE / rel
    mime = "image/svg+xml" if p.suffix == ".svg" else "image/png"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

pv = re.sub(r'src="(assets/img/[^"]+)"', lambda m: f'src="{data_uri(m.group(1))}"', body)
pv = pv.replace('href="/privacy"', 'href="#contact"')
css = (SITE / "assets/css/site.css").read_text()
js = (SITE / "assets/js/site.js").read_text()
preview = (
    '<title>Upaio Website</title>\n'
    '<meta name="claude:search" content="Preview of the Upaio company website, a one-page site for a Bengaluru AI consultancy. Visitors read about its approach, services and founder, and send an enquiry that opens in WhatsApp. Teal and gold brand landing page.">\n'
    '<meta name="claude:viewport-fit-sides" content="cover">\n'
    + FONTS + "\n<style>\n" + css + "\n</style>\n" + pv + "\n<script>\n" + js + "\n</script>\n")
(ROOT / "preview").mkdir(exist_ok=True)
(ROOT / "preview" / "upaio-website.html").write_text(preview)
print("built", [p.name for p in SITE.iterdir()])
