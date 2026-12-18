#!/usr/bin/env python3
"""Builds the preview pages: index.html and forms/<slug>.html.

Run it after changing the list of forms or the layout; it writes static files
that GitHub Pages serves from the repository root.
"""
import html
import os

SERVER = "https://aemarket.workshop.aenix.io"

GROUPS = [
    ("Contact", "/contact/", [
        ("discovery", "Send a message", "The general contact form on /contact/."),
        ("demo", "Request an architecture review", "The architecture review request on the solution pages."),
    ]),
    ("Partners", "/partners/", [
        ("partner", "Become a partner", "The partner application on /partners/#apply."),
    ]),
    ("Kubernetes Deep Dive course", "/products/kubernetes-deep-dive/", [
        ("course", "Register for the course", "The course registration on /products/kubernetes-deep-dive/."),
    ]),
    ("Resources", "/resources/", [
        ("dora-compliance-checklist", "DORA Compliance Cloud Architecture Checklist", "The download card on /resources/dora-compliance-checklist/."),
        ("nis2-compliance-checklist", "NIS2 Compliance Cloud Architecture Checklist", "The download card on /resources/nis2-compliance-checklist/."),
        ("vmware-migration-checklist", "VMware Migration Assessment Checklist", "The download card on /resources/vmware-migration-checklist/."),
        ("cloud-repatriation-tco-worksheet", "Cloud Repatriation TCO Worksheet", "The download card on /resources/cloud-repatriation-tco-worksheet/ (PDF and CSV)."),
        ("platform-engineering-maturity-assessment", "Platform Engineering Maturity Assessment", "The download card on /resources/platform-engineering-maturity-assessment/."),
        ("sovereign-ai-decision-guide", "Sovereign AI Decision Guide", "The download card on /resources/sovereign-ai-decision-guide/."),
    ]),
]

LOGO = (
    '<svg class="logo" width="86" height="28" role="img" aria-label="Ænix" viewBox="22 108 260 84" fill="none"><path d="'
    "M213.445 188.426h-15.03v-45.36h15.03v45.36zM135.87 112V112.182L142.146 118.693 135.87 125.207V125.389H93.0537L96.8252 142.786H135.763v13.496H99.7754"
    "L103.824 174.864H135.87v13.389H91.5195L91.4893 188.109l-3.5205-16.326H54.7891l-9.6885 16.38L45.0479 188.253H27L27.1748 187.974l47.6895-75.889L74.918 112"
    "H135.87zm99.537 30.736L245 154.886 254.519 142.736 254.573 142.667h16.888L271.216 142.965l-18.01 21.792 19.315 23.197L272.768 188.252H255.787L255.732 188.184"
    "l-10.806-13.509-10.732 13.509L234.14 188.252H217.252L217.499 187.954l19.228-23.19-18.015-21.799L218.465 142.667h16.888L235.407 142.736zM173.044 141.833C176.852 141.833 "
    "179.999 142.541 182.474 143.971 184.951 145.34 186.805 147.456 188.039 150.307 189.272 153.095 189.884 156.646 189.884 160.951v27.3H174.98V161.595C174.98 159.525 "
    "174.693 157.868 174.13 156.613L174.126 156.604C173.626 155.29 172.85 154.379 171.807 153.852L171.801 153.849 171.796 153.845C170.805 153.254 169.523 152.952 167.94 "
    "152.952 165.912 152.952 164.146 153.375 162.637 154.216L162.635 154.217C161.191 154.996 160.06 156.134 159.241 157.637 158.423 159.138 158.012 160.885 158.012 162.882"
    "v25.369H143.108V142.752h14.616V148.953C159.089 147.042 160.829 145.503 162.941 144.338 165.924 142.667 169.293 141.833 173.044 141.833zM62.6602 158.395H85.0879"
    'l-6.0176-27.688-16.4101 27.688zM214.025 134.724h-16.19V121.438h16.19v13.286z" fill="currentColor"/></svg>'
)

THEME_BOOT = """<script>
(function () {
  var q = new URLSearchParams(location.search).get("theme");
  var t = q === "light" || q === "dark" ? q : (localStorage.getItem("preview-theme") || "dark");
  document.documentElement.setAttribute("data-theme", t);
})();
</script>"""


def head(title, prefix):
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%230971eb%27/%3E%3C/svg%3E">
<title>{html.escape(title)} · aemarket forms preview</title>
{THEME_BOOT}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,400..900&display=swap">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
<header class="site-header">
  <div class="container site-header__inner">
    <a class="site-header__brand" href="{prefix}index.html">{LOGO}<span class="site-header__tag">forms preview</span></a>
    <nav class="site-nav" aria-label="aenix.io sections">
      <a href="https://aenix.io/solutions/">Solutions</a>
      <a href="https://aenix.io/cases/">Cases</a>
      <a href="https://aenix.io/pricing/">Pricing</a>
      <a href="https://aenix.io/resources/">Resources</a>
      <a href="https://aenix.io/about/">Company</a>
      <a href="https://aenix.io/contact/">Contact</a>
    </nav>
    <div class="site-header__actions">
      <button class="theme-toggle" type="button" aria-label="Switch between light and dark theme">
        <span class="theme-toggle__label"></span>
      </button>
      <a class="btn btn--primary btn--sm" href="{prefix}index.html">All forms</a>
    </div>
  </div>
</header>
<main>
"""


FOOT = """</main>
<footer class="site-footer">
  <div class="container">Staging preview of the aemarket forms for aenix.io. Submissions go to the staging CRM at aemarket.workshop.aenix.io.</div>
</footer>
<script>
(function () {
  var btn = document.querySelector(".theme-toggle");
  var label = btn.querySelector(".theme-toggle__label");
  function apply(t) {
    document.documentElement.setAttribute("data-theme", t);
    // The embed reads data-theme from its container once, when it mounts;
    // switching the page theme sets it on the container and the mounted form.
    document.querySelectorAll("[data-aemarket-form], .aemarket-form").forEach(function (el) { el.setAttribute("data-theme", t); });
    document.querySelectorAll("iframe[data-form-frame]").forEach(function (f) {
      var u = new URL(f.getAttribute("data-src"));
      u.searchParams.set("theme", t);
      f.setAttribute("data-src", u.toString());
      if (f.getAttribute("src")) f.setAttribute("src", u.toString());
    });
    document.querySelectorAll("a[data-hosted]").forEach(function (a) {
      var u = new URL(a.href); u.searchParams.set("theme", t); a.href = u.toString();
    });
    label.textContent = t === "dark" ? "Light theme" : "Dark theme";
    localStorage.setItem("preview-theme", t);
  }
  btn.addEventListener("click", function () {
    apply(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
  });
  apply(document.documentElement.getAttribute("data-theme"));
  var frame = document.querySelector("details.frame");
  if (frame) {
    frame.addEventListener("toggle", function () {
      var f = frame.querySelector("iframe");
      if (frame.open && !f.getAttribute("src")) f.setAttribute("src", f.getAttribute("data-src"));
    });
    window.addEventListener("message", function (e) {
      if (e.origin !== "%SERVER%" || !e.data || e.data.type !== "aemarket-form-height") return;
      frame.querySelector("iframe").style.height = e.data.height + "px";
    });
  }
})();
</script>
</body>
</html>
""".replace("%SERVER%", SERVER)


def index():
    parts = [head("All forms", ""), """<section class="hero">
  <div class="container">
    <p class="eyebrow">aemarket × aenix.io</p>
    <h1>Website forms preview</h1>
    <p class="lead">The ten English forms that will replace the current forms on aenix.io, each embedded the way the site will embed it.</p>
    <p class="note" lang="ru">Заявки с этой страницы попадают в CRM на стенде; для проверки пишите имя с пометкой test.</p>
  </div>
</section>
<section class="container groups">
"""]
    for name, page, forms in GROUPS:
        parts.append(f'<div class="group">\n<h2>{html.escape(name)} <a class="group__page" href="https://aenix.io{page}">aenix.io{page}</a></h2>\n<ul class="cards">\n')
        for slug, title, where in forms:
            parts.append(
                f'<li class="card"><a href="forms/{slug}.html"><span class="card__title">{html.escape(title)}</span>'
                f'<code class="card__slug">{slug}</code><span class="card__where">{html.escape(where)}</span></a></li>\n')
        parts.append("</ul>\n</div>\n")
    parts.append("</section>\n")
    parts.append(FOOT)
    return "".join(parts)


def form_page(group, slug, title, where):
    hosted = f"{SERVER}/f/{slug}"
    return head(title, "../") + f"""<section class="hero hero--small">
  <div class="container">
    <p class="eyebrow"><a href="../index.html">All forms</a> · {html.escape(group)}</p>
    <h1>{html.escape(title)}</h1>
    <p class="lead">{html.escape(where)} Slug <code>{slug}</code>.</p>
    <p class="links"><a data-hosted href="{hosted}?theme=dark" target="_blank" rel="noopener">Open the hosted page /f/{slug}</a></p>
  </div>
</section>
<section class="container">
  <div class="form-card">
    <div class="aemarket-site-form" data-aemarket-form="{slug}" data-theme="dark" data-title="hide">
      <noscript><a href="{hosted}">Open the form</a></noscript>
    </div>
  </div>
  <details class="frame">
    <summary>The same form in a frame (<code>?embed=1</code>)</summary>
    <iframe data-form-frame title="{html.escape(title)}" data-src="{hosted}?embed=1&amp;theme=dark&amp;title=0"></iframe>
  </details>
</section>
<script src="{SERVER}/f/{slug}.js" async></script>
""" + FOOT


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(root, "index.html"), "w") as f:
        f.write(index())
    os.makedirs(os.path.join(root, "forms"), exist_ok=True)
    n = 0
    for group, _, forms in GROUPS:
        for slug, title, where in forms:
            with open(os.path.join(root, "forms", f"{slug}.html"), "w") as f:
                f.write(form_page(group, slug, title, where))
            n += 1
    print(n, "form pages")


if __name__ == "__main__":
    main()
