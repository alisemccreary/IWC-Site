"""Builds the IWC mockup pages from one shared layout.

Run:  python3 _build/build.py   (from mockups/home-mockup)

The header, footer and final CTA are shared here the same way they will be
synced patterns in WordPress. Each page body lives in _build/pages/<slug>.html.

Site architecture (v4, Nov 12 2026). Flat, one level, small-business pattern.
Every page of the current Wix site keeps its URL so no redirects are lost:

    Home                 /                    index.html
    Waste Management     /waste-management    waste-management.html   (Wix: /waste-management)
    Services (hub)       /services            services.html           (Wix: /services)
    Consulting           /consulting          consulting.html         (was a section of /services)
    Equipment Rentals    /equipment-rentals   equipment-rentals.html  (Wix: /equipment-rentals)
    Equipment Sales      /equipment-sales     equipment-sales.html    (was a section of /services)
    About                /about               about.html              (new)
    Contact              /contact-us          contact-us.html         (Wix: /contact-us)
"""
from pathlib import Path
import time

VER = time.strftime("%Y%m%d%H%M")  # cache-buster for css/js so pushes show up without a hard refresh

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = ROOT / "_build" / "pages"

PAGES = [
    {"slug": "index", "file": "index.html", "nav": None, "label": "Home",
     "title": "LTL Trucking Waste Management and Compactor Rentals | IWC",
     "desc": "Integrated Waste Consulting manages waste services, audits invoices and rents compactors for LTL trucking terminals coast to coast. Helping companies save since 2013."},
    {"slug": "waste-management", "file": "waste-management.html", "nav": "waste-management", "label": "Waste Management",
     "title": "Waste Management for LTL Terminals | IWC",
     "desc": "Family-owned waste management consulting for LTL carriers. We handle vendor agreements, waste audits and service at every terminal so you can focus on your business."},
    {"slug": "services", "file": "services.html", "nav": None, "label": "Services",
     "title": "Waste Services, Consulting and Equipment | IWC",
     "desc": "Waste management, consulting, equipment rentals and equipment sales for LTL terminals. Find the waste solutions that save you money."},
    {"slug": "consulting", "file": "consulting.html", "nav": "consulting", "label": "Consulting",
     "title": "Waste Consulting and Invoice Auditing | IWC",
     "desc": "Full-service waste consulting: invoice audit reporting, online reports, a client portal, property surveys and complete waste department management."},
    {"slug": "equipment-rentals", "file": "equipment-rentals.html", "nav": "equipment", "label": "Equipment Rentals",
     "title": "Compactor and Trash Equipment Rentals | IWC",
     "desc": "Rent stationary, self-contained, pre-crusher and auger compactors, roll-offs, hoppers, balers, carts and dumpsters. Delivered and maintained by IWC."},
    {"slug": "equipment-sales", "file": "equipment-sales.html", "nav": "equipment", "label": "Equipment Sales",
     "title": "Waste Equipment Sales | IWC",
     "desc": "Buy compactors, roll-offs, hoppers, balers, recycling carts and front load dumpsters from Integrated Waste Consulting. Contact us for a quote."},
    {"slug": "about", "file": "about.html", "nav": "about", "label": "About",
     "title": "About Integrated Waste Consulting | Family-Owned Since 2013",
     "desc": "Integrated Waste Consulting is a family-owned waste consulting company in Booneville, Mississippi, helping companies save on waste services since 2013."},
    {"slug": "contact-us", "file": "contact-us.html", "nav": "contact", "label": "Contact",
     "title": "Contact IWC | Get a Free Savings Review",
     "desc": "Call 662-416-4888 or send the form. IWC, 607A Highway 4 W, Booneville, MS 38829. Monday to Friday, 8am to 5pm."},
]

# Header nav. Equipment is a small dropdown so Rentals and Sales each keep a page.
NAV = [
    ("waste-management", "waste-management.html", "Waste Management", None),
    ("consulting", "consulting.html", "Consulting", None),
    ("equipment", "equipment-rentals.html", "Equipment", [
        ("equipment-rentals.html", "Equipment Rentals"),
        ("equipment-sales.html", "Equipment Sales"),
        ("equipment-rentals.html#training", "Compactor training video"),
    ]),
    ("about", "about.html", "About", None),
    ("contact", "contact-us.html", "Contact", None),
]

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Integrated Waste Consulting">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/hero-drone-poster.jpg">
<script>document.documentElement.classList.add('js-motion')</script>
<link rel="icon" type="image/png" sizes="32x32" href="assets/logo/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/logo/favicon-192.png">
<link rel="apple-touch-icon" href="assets/logo/apple-touch-icon.png">
<link rel="preload" href="fonts/Strata.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/motion.css?v={ver}">
<link rel="stylesheet" href="css/site.css?v={ver}">
<style>.brand .logo{{height:40px;width:auto;display:block}}footer .brand .logo{{height:48px}}</style>
<script type="module" src="js/motion.js?v={ver}"></script>
</head>
<body>

<div class="mock-bar"><b>STUDIO JAM DRAFT</b> · {label} · Footage from IWC's brand and training videos by Luke Price. Dashed boxes wait on IWC.</div>

<!-- Synced pattern: iwc/header -->
<header class="nav" id="nav">
  <nav class="nav-in" aria-label="Main">
    <a class="brand" href="index.html" aria-label="Integrated Waste Consulting home">
      <img class="logo" src="assets/logo/iwc-logo-on-dark.png" alt="IWC, Integrated Waste Consulting" width="127" height="40" decoding="async">
    </a>
    <ul class="links" id="links">
{links}
    </ul>
    <div class="nav-r">
      <a class="phone" href="tel:+16624164888">662-416-4888</a>
      <a class="btn btn-sm" href="contact-us.html">Get a savings review</a>
      <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="links">Menu</button>
    </div>
  </nav>
</header>

<main id="top">
"""

CTA = """
<!-- Synced pattern: iwc/cta -->
<section class="cta" data-pattern="iwc/cta" aria-labelledby="cta-h">
  <img src="assets/cta-bg.jpg" alt="" loading="lazy">
  <div class="wrap">
    <p class="eyebrow" data-anim="fade-up">Want more info?</p>
    <h2 class="h2" id="cta-h" data-anim="fade-up">Get started today.</h2>
    <p class="lede" data-anim="fade-up">If you would like Integrated Waste Consulting to evaluate your current waste costs, complete the form and a team member will be in touch soon.</p>
    <div class="ctas" data-anim="fade-up">
      <a class="btn" href="contact-us.html">Get a savings review</a>
      <a class="btn btn-line no-arrow" href="tel:+16624164888">Call 662-416-4888</a>
    </div>
  </div>
</section>
"""

FOOT = """
</main>

<!-- Synced pattern: iwc/footer -->
<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html" aria-label="Integrated Waste Consulting home">
          <img class="logo" src="assets/logo/iwc-logo-on-dark.png" alt="IWC, Integrated Waste Consulting" width="152" height="48" loading="lazy">
        </a>
        <p class="one">Waste management, consulting and trash equipment rentals for LTL terminals, coast to coast. Family-owned since 2013.</p>
        <p class="one tagline">The Good Kind of Trash Talk!</p>
      </div>
      <div>
        <h4>Corporate office</h4>
        <ul>
          <li>607A Highway 4 West<br>Booneville, MS 38829</li>
          <li><a href="tel:+16624164888">662-416-4888</a></li>
          <li><a href="mailto:info@iwcwaste.com">info@iwcwaste.com</a></li>
          <li>Monday to Friday, 8am to 5pm</li>
        </ul>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>
          <li><a href="services.html">All services</a></li>
          <li><a href="waste-management.html">Waste Management</a></li>
          <li><a href="consulting.html">Consulting</a></li>
          <li><a href="equipment-rentals.html">Equipment Rentals</a></li>
          <li><a href="equipment-sales.html">Equipment Sales</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="contact-us.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Socials</h4>
        <ul>
          <li><a href="https://www.facebook.com/profile.php?id=100095517035050" rel="noopener">Facebook</a></li>
          <li><a href="https://www.linkedin.com/company/integrated-waste-consulting" rel="noopener">LinkedIn</a></li>
        </ul>
      </div>
    </div>
    <div class="legal"><span>© 2026 Integrated Waste Consulting</span><span>Privacy</span></div>
  </div>
</footer>

<script src="js/site.js?v={ver}"></script>
</body>
</html>
"""

OLD_FILES = ["ltl-waste-management.html", "equipment.html", "contact.html"]

# A second copy of the site for comparing trucks: alisemccreary.github.io/IWC-Site/rope-truck/
# Same pages, css and js as the main site. The hero truck is the <roll-off-truck> web component
# (js/roll-off-truck.js, built in STUDIO JAM/x-launch/roll-off-truck) with the rope to the hook and
# click to haul. Every page is copied so links stay inside this version.
ROPE_DIR = ROOT / "rope-truck"
OLD_RIG = '<div class="hero-rig" id="heroRig"><iframe src="rolloff-card.html?tour=loop&amp;v=9" title="" aria-hidden="true" tabindex="-1" loading="eager"></iframe><span class="rig-hint" aria-hidden="true">Drag the truck</span></div>'
NEW_RIG = '<div class="hero-rig" id="heroRig"><roll-off-truck style="--truck-bg: transparent"></roll-off-truck></div>'


def rope_version(html):
    import re
    if OLD_RIG in html:
        html = html.replace(OLD_RIG, NEW_RIG)
        html = re.sub(r'\n *<p class="sr-only">Animation: a hook-lift truck[^<]*</p>', "", html)
        # deferred so site.js can set the truck's attributes first
        html = html.replace("</body>", f'<script src="js/roll-off-truck.js?v={VER}" defer></script>\n</body>')
    html = html.replace('<b>STUDIO JAM DRAFT</b> · ', '<b>STUDIO JAM DRAFT</b> · Rope truck version (<a href="../index.html">see the original</a>) · ', 1)
    # shared files live one folder up
    html = re.sub(r'((?:src|href|poster|content)=")((?:assets|css|js|fonts)/)', r"\1../\2", html)
    return html


def nav_html(active):
    out = []
    for key, href, text, subs in NAV:
        cur = ' aria-current="page"' if key == active else ""
        if not subs:
            out.append(f'      <li><a href="{href}"{cur}>{text}</a></li>')
            continue
        sub = "\n".join(f'          <li><a href="{h}">{t}</a></li>' for h, t in subs)
        out.append(
            f'      <li class="has-sub"><a href="{href}"{cur}>{text}</a>'
            f'<button class="sub-btn" type="button" aria-expanded="false" aria-label="Open the Equipment menu">'
            f'<span aria-hidden="true">&#9662;</span></button>\n'
            f'        <ul class="sub" aria-label="Equipment pages">\n{sub}\n        </ul></li>')
    return "\n".join(out)


def build():
    ROPE_DIR.mkdir(exist_ok=True)
    for old in OLD_FILES:
        f = ROOT / old
        if f.exists():
            f.unlink()
            print("removed", old)
    partials = {part.stem: part.read_text() for part in (ROOT / "_build" / "partials").glob("*.html")}
    for p in PAGES:
        body = (PAGES_DIR / f'{p["slug"]}.html').read_text()
        for name, text in partials.items():
            body = body.replace("{{" + name + "}}", text)
        assert "{{" not in body, f'unfilled partial in {p["slug"]}'
        html = HEAD.format(title=p["title"], desc=p["desc"], links=nav_html(p["nav"]), ver=VER,
                           label=f'IWC website v4 · {p["label"]} page') + body
        if p["slug"] != "contact-us":
            html += CTA
        html += FOOT.replace("{ver}", VER)
        assert "—" not in html, f'em dash in {p["file"]}'
        (ROOT / p["file"]).write_text(html)
        print("built", p["file"])
        (ROPE_DIR / p["file"]).write_text(rope_version(html))
        print("built", "rope-truck/" + p["file"])


if __name__ == "__main__":
    build()
