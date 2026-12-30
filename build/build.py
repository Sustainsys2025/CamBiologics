#!/usr/bin/env python3
"""Assemble the CamBiologics site.

Every page shares one header, one footer and one script, so a change to the
navigation or the footer is made once here instead of in thirteen files.
Run:  python3 build/build.py
Output: plain static HTML in the site root, ready for GitHub Pages.

Site switch:
  python3 build/build.py off   every page shows "We'll be back soon"
  python3 build/build.py on    the full site returns
The setting is kept in build/switch.txt, so an ordinary build respects it.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import figures  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "build" / "pages"
SITE = "https://cambiologics.com/"

# ---------------------------------------------------------------- navigation
# key, label, href, children (label, href, note)
NAV = [
    ("home", "Home", "index.html", []),
    ("solutions", "Solutions", "cambiologics-services.html", [
        ("Cell &amp; Gene Therapy", "cambiologics-services.html#cell-gene", "CAR engineering and immune-cell research"),
        ("Antibody &amp; Protein Engineering", "cambiologics-services.html#antibody", "Molecular design and candidate assessment"),
        ("Genomics &amp; Precision Biology", "cambiologics-services.html#genomics", "Variant interpretation and rare disease"),
        ("Scientific &amp; Computational Consulting", "cambiologics-services.html#consulting", "Collaboration shaped around your research", "last"),
    ]),
    ("technology", "Technology", "cambiologics-platforms.html", [
        ("The ecosystem", "cambiologics-platforms.html", "How the six technologies connect"),
        ("CARchitect", "cambiologics-carchitect.html", "CAR construct engineering"),
        ("PREDICT-mAb", "cambiologics-predict-mab.html", "Antibody and protein engineering"),
        ("CellCipher", "cambiologics-cellcipher.html", "Cellular data interpretation"),
        ("GenSpy", "cambiologics-genspy.html", "Genomic intelligence"),
    ]),
    ("twins", "Digital Twins", "cambiologics-digital-twins.html", []),
    ("company", "Company", "cambiologics-about-us.html", [
        ("About CamBiologics", "cambiologics-about-us.html", "Mission, approach and values"),
        ("Team and advisers", "team.html", "Leadership and scientific advisory board"),
        ("Careers", "careers.html", "Internships and opportunities"),
    ]),
    ("updates", "Updates", "industry-updates.html", []),
    ("contact", "Contact", "contact.html", []),
]

TAGLINE = 'Engineering <i>Intelligence</i> into Cell &amp; Gene Therapy'


def nav_html(current: str) -> str:
    out = ['<nav class="nav" id="nav" aria-label="Main"><ul>']
    for key, label, href, kids in NAV:
        here = key == current
        if kids:
            out.append('<li><button class="sub-toggle" aria-expanded="false"%s>%s</button><ul class="sub">'
                       % (' data-current="true"' if here else '', label))
            for kid in kids:
                klabel, khref, knote = kid[0], kid[1], kid[2]
                cls = ' class="last"' if len(kid) > 3 else ''
                out.append('<li%s><a href="%s">%s<small>%s</small></a></li>' % (cls, khref, klabel, knote))
            out.append('</ul></li>')
        else:
            out.append('<li><a href="%s"%s>%s</a></li>' % (href, ' aria-current="page"' if here else '', label))
    out.append('<li class="cta"><a class="btn" href="contact.html#demo">Request a demo</a></li>')
    out.append('</ul></nav>')
    return "".join(out)


HEADER = """<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="assets/logo.png" alt="" width="69" height="69"><span><b>CamBiologics</b><span class="tagline">%s</span></span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
    %%s
  </div>
</header>""" % TAGLINE

FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div class="fcols">
      <div>
        <p class="motto">Engineering <em>intelligence</em> into discovery.</p>
        <p>Creating intelligent computational solutions for complex biology — connecting molecular engineering, cellular intelligence, genomic discovery and predictive modelling.</p>
      </div>
      <div class="fnav">
        <div>
          <h4>Solutions</h4>
          <ul>
            <li><a href="cambiologics-services.html#cell-gene">Cell &amp; Gene Therapy</a></li>
            <li><a href="cambiologics-services.html#antibody">Antibody &amp; Protein Engineering</a></li>
            <li><a href="cambiologics-services.html#genomics">Genomics &amp; Precision Biology</a></li>
            <li><a href="cambiologics-services.html#consulting">Consulting</a></li>
          </ul>
        </div>
        <div>
          <h4>Technology</h4>
          <ul>
            <li><a href="cambiologics-carchitect.html">CARchitect</a></li>
            <li><a href="cambiologics-predict-mab.html">PREDICT-mAb</a></li>
            <li><a href="cambiologics-cellcipher.html">CellCipher</a></li>
            <li><a href="cambiologics-genspy.html">GenSpy</a></li>
            <li><a href="cambiologics-digital-twins.html">Digital Twins</a></li>
          </ul>
        </div>
        <div>
          <h4>Company</h4>
          <ul>
            <li><a href="cambiologics-about-us.html">About</a></li>
            <li><a href="team.html">Team</a></li>
            <li><a href="careers.html">Careers</a></li>
            <li><a href="industry-updates.html">Updates</a></li>
            <li><a href="contact.html">Contact</a></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="ftop">
      <a class="brand" href="index.html"><img src="assets/logo.png" alt="" width="52" height="52"><span><b>CamBiologics</b><span class="place">Cambridge, UK</span></span></a>
      <ul class="social">
        <li><a href="https://www.linkedin.com/in/vikash-singh-cambiologics/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg></a></li>
        <li><a href="https://x.com/vickybiotech144" target="_blank" rel="noopener" aria-label="X, @vickybiotech144"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg></a></li>
      </ul>
    </div>
    <p class="disclaimer" id="research-use"><b style="color:#b9c9c8;font-weight:500">Research use disclaimer.</b> Our computational technologies are intended to support scientific research and informed experimental decisions. Predictive outputs should be interpreted within their defined model scope and validation status. </p>
    <div class="legal"><span>&copy; 2026 Cambiologics Limited. All rights reserved. Registered in England and Wales, company number 16924434.</span><a href="mailto:info@cambiologics.com">info@cambiologics.com</a></div>
  </div>
</footer>"""

SHELL = """<!DOCTYPE html>
<html lang="en-GB" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#10262b">
<link rel="icon" href="assets/logo.png">
<link rel="preload" href="assets/fonts/spectral-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/ibm-plex-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script>document.documentElement.className='js';</script>
</head>
<body{bodyclass}>
{header}
<main id="main">
{body}
</main>
{footer}
<script src="assets/site.js" defer></script>
{extra}
</body>
</html>
"""

SWITCH = ROOT / "build" / "switch.txt"

BACK_SOON = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>We&#8217;ll be back soon | CamBiologics</title>
<meta name="description" content="The CamBiologics website will be back soon. Contact info@cambiologics.com.">
<meta name="theme-color" content="#10262b">
<link rel="icon" href="assets/logo.png">
<link rel="stylesheet" href="assets/site.css">
<style>
.soon { min-height: 100vh; display: flex; flex-direction: column; }
.soon .wrap { flex: 1; width: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding-top: 64px; padding-bottom: 64px; }
.soon img { width: 120px; height: 120px; }
.soon .name { font: 600 1.7rem/1 var(--sans); color: #fff; margin: 20px 0 48px; }
.soon h1 { color: #fff; }
.soon .lead { margin: 20px auto 0; color: #c3d6d4; }
.soon .mail { margin: 36px 0 0; font-size: 1.1rem; }
.soon footer { position: relative; z-index: 1; padding: 20px 24px; text-align: center; font-size: .85rem; color: #9fb3b1; }
</style>
</head>
<body>
<main class="soon band">
  <div class="wrap">
    <img src="assets/logo.png" alt="" width="120" height="120">
    <p class="name">CamBiologics</p>
    <h1>We&#8217;ll be back soon</h1>
    <p class="lead">Our website is taking a short break. You can still reach us by email.</p>
    <p class="mail"><a href="mailto:info@cambiologics.com">info@cambiologics.com</a></p>
  </div>
  <footer>&copy; 2026 Cambiologics Limited. Registered in England and Wales, company number 16924434.</footer>
</main>
</body>
</html>
"""

FRONT = re.compile(r"^---\n(.*?)\n---\n", re.S)


# ------------------------------------------------------- partners strip (home)
# To add a partner: put its logo in assets/partners/ and add one line here.
# Add "wordmark" as a fourth item (wide logo) or "initials" (compact logo)
# when the logo already contains the name.
# List only organisations that have agreed to be named.
PARTNERS = [
    ("Quantori", "https://quantori.com/", "quantori.webp", "wordmark"),
    ("Sevanta Health", "https://sevanta.uk/", "sevanta.svg"),
    ("AWS", "https://aws.amazon.com/", "aws.svg", "initials"),
    ("Cell and Gene Therapy Catapult", "https://ct.catapult.org.uk/", "ct-catapult.webp", "initials"),
    ("Sustainsys AI", "https://sustainsys.co.uk/", "sustainsys.webp"),
    ("Novartis", "https://www.novartis.com/", "novartis.svg", "wordmark"),
    ("East Ocyon Bio", "https://eastocyonbio.com/", "east-ocyon-bio.webp"),
    ("Google Cloud", "https://cloud.google.com/", "google-cloud.svg"),
    ("British Society for Gene and Cell Therapy", "https://bsgct.org/", "bsgct.webp", "initials"),
    ("IntelliQuest Tech", "https://intelliquest.uk/", "intelliquest.webp"),
    ("Microsoft Azure", "https://azure.microsoft.com/", "azure.svg"),
]


def partners_html() -> str:
    def items(copy: bool) -> str:
        attrs = ' class="copy" aria-hidden="true"' if copy else ""
        tab = ' tabindex="-1"' if copy else ""
        out = []
        for name, url, logo, *kind in PARTNERS:
            if kind:
                inner = '<img class="%s" src="assets/partners/%s" alt="%s">' % (kind[0], logo, name)
            else:
                inner = '<img src="assets/partners/%s" alt=""><span>%s</span>' % (logo, name)
            out.append('<li%s><a href="%s" target="_blank" rel="noopener"%s>%s</a></li>' % (attrs, url, tab, inner))
        return "".join(out)
    # each half must be wider than the widest screen, so short lists are repeated
    reps = max(1, -(-16 // len(PARTNERS)))
    track = items(False) + items(True) * (2 * reps - 1)
    return ('<section class="partners" aria-label="Partners and collaborators">'
            '<p class="plabel">Partners &amp; collaborators</p>'
            '<div class="pview"><ul class="ptrack">%s</ul></div></section>' % track)


FIG = re.compile(r"\{\{fig:([a-z]+)\}\}")


def build() -> int:
    offline = SWITCH.exists() and SWITCH.read_text(encoding="utf-8").strip() == "off"
    drawings = figures.render()
    pages = sorted(SRC.glob("*.html"))
    if not pages:
        print("no page fragments found in %s" % SRC, file=sys.stderr)
        return 1
    for path in pages:
        raw = path.read_text(encoding="utf-8")
        m = FRONT.match(raw)
        if not m:
            print("%s: missing front matter" % path.name, file=sys.stderr)
            return 1
        meta = {}
        for line in m.group(1).splitlines():
            if not line.strip():
                continue
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        body = raw[m.end():].rstrip() + "\n"

        def figure(match):
            name = match.group(1)
            if name not in drawings:
                raise SystemExit("%s: no figure called %r" % (path.name, name))
            return '<div class="scroller" tabindex="0" role="group" aria-label="Figure">%s</div>' % drawings[name]

        body = FIG.sub(figure, body).replace("{{partners}}", partners_html())
        out = meta.get("out", path.name)
        html = SHELL.format(
            title=meta["title"],
            desc=meta["desc"],
            canon=SITE if out == "index.html" else SITE + out,
            bodyclass=(' class="%s"' % meta["class"]) if meta.get("class") else "",
            header=HEADER % nav_html(meta.get("nav", "")),
            body=body,
            footer=FOOTER,
            extra=meta.get("extra", ""),
        )
        if offline:
            html = BACK_SOON
        (ROOT / out).write_text(html, encoding="utf-8")
        print("built %-38s %6d bytes" % (out, len(html)))
    print("SITE IS OFF: every page shows 'We'll be back soon'" if offline else "SITE IS ON")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] not in ("on", "off"):
            raise SystemExit("usage: python3 build/build.py [on|off]")
        SWITCH.write_text(sys.argv[1] + "\n", encoding="utf-8")
    raise SystemExit(build())
