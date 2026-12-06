#!/usr/bin/env python3
"""Rebuild iic-verify/index.html (the independent GitHub Pages mirror) from the
latest Firebase-destined verify-anchor.html, re-applying the same mirror-specific
transform used when the mirror was first created: absolute links back to
internetidentitycard.com, the independent-mirror disclosure, and the mirror's own
cookie-notice copy. No service worker is registered on the mirror.
"""
import re
import sys

SRC = "/home/claude/out/verify-anchor.html"
DST = "/home/claude/iic-verify/index.html"

with open(SRC, "r", encoding="utf-8") as f:
    html = f.read()

BASE = "https://www.internetidentitycard.com/"

# Relative page/asset hrefs & srcs that must become absolute on the mirror.
REL_PATHS = [
    "iic-logo-nav.png",
    "company-history.html",
    "statements-participation.html",
    "legal-notice.html",
    "terms-conditions.html",
    "privacy-policy.html",
    "cookie-policy.html",
    "disclaimer.html",
    "prior-art.html",
    "integrity-public.html",
    "why-offline-first.html",
    "docs.html",
    "contact.html",
]

for p in REL_PATHS:
    html = html.replace(f'href="{p}"', f'href="{BASE}{p}"')
    html = html.replace(f'src="{p}"', f'src="{BASE}{p}"')

# index.html -> root
html = html.replace('href="index.html"', f'href="{BASE}"')

# verify.html appears twice as a plain nav/footer link + once as the "Verify a
# download" button; all three should point back to the official site.
html = html.replace('href="verify.html"', f'href="{BASE}verify.html"')

# "Verify a card" nav link: on the mirror this IS the current page, pointed at
# the official site instead, labelled accordingly, and not marked active.
html = html.replace(
    '<a href="verify-anchor.html" class="nav-link active">Verify a card</a>',
    f'<a href="{BASE}verify-anchor.html" class="nav-link">Verify a card (official site)</a>',
)

# Footer "Product" column: drop the self-referential "Verify a card" row (the
# mirror IS that page) -- the original mirror omitted this line entirely. This
# runs before the nav-link-active replace above only changes the *nav* link
# (which carries class="nav-link active"), so the plain footer link is still
# relative at this point.
assert '                <a href="verify-anchor.html">Verify a card</a>\n' in html, \
    "footer 'Verify a card' row not found where expected"
html = html.replace(
    '                <a href="verify-anchor.html">Verify a card</a>\n',
    "",
)

# Eyebrow: flag this copy as the mirror.
html = html.replace(
    '<div class="eyebrow">Cryptographic verification</div>',
    '<div class="eyebrow">Cryptographic verification &middot; independent mirror</div>',
)

# Insert the independent-mirror disclosure right after the (new) subtitle and
# before the existing "generator v10.3 or later" hero-note.
mirror_note = (
    '    <p class="hero-note">\n'
    '        This page is hosted on GitHub Pages as an <strong>independent mirror</strong> of\n'
    f'        <a href="{BASE}verify-anchor.html">internetidentitycard.com/verify-anchor.html</a>,\n'
    "        so that card verification does not depend solely on the main site's own infrastructure.\n"
    "        The verification logic below is self-contained and identical either way.\n"
    "    </p>\n"
)
marker = '    <p class="hero-note">\n        Works with cards exported from'
assert marker in html, "could not find the v10.3 hero-note to anchor the mirror disclosure before"
html = html.replace(marker, mirror_note + marker, 1)

# Footer description: add the mirror sentence.
html = html.replace(
    "<p class=\"footer-desc\">Designed as a self-contained identity file using cryptographic "
    "verification without centralized infrastructure.</p>",
    "<p class=\"footer-desc\">Designed as a self-contained identity file using cryptographic "
    "verification without centralized infrastructure. This page is an independent GitHub Pages "
    "mirror; the canonical site is internetidentitycard.com.</p>",
)

# Cookie notice: the mirror sets no cookies of its own and runs no analytics.
html = html.replace(
    '<strong>We respect your privacy.</strong> This site uses only strictly necessary cookies '
    'for basic functionality &mdash; no advertising. '
    '<a href="https://www.internetidentitycard.com/cookie-policy.html" '
    'aria-label="Learn more about our cookie policy">Learn more</a>',
    '<strong>We respect your privacy.</strong> This page uses no cookies and no analytics. '
    'It is a static mirror on GitHub Pages.',
)

# No service worker on the static mirror (site-sw.js is the main domain's own
# offline-first mechanism, scoped there).
sw_block = (
    '<script>\n'
    '/* IIC-SW-REGISTER — keeps a copy of this site on the device. See /integrity-public */\n'
    'if ("serviceWorker" in navigator) window.addEventListener("load", function () {\n'
    '  navigator.serviceWorker.register("/site-sw.js", { scope: "/" })\n'
    '    .catch(function (e) { console.warn("[IIC] service worker:", e); });\n'
    '});\n'
    '</script>\n'
)
assert sw_block in html, "service worker block not found where expected"
html = html.replace(sw_block, "")

with open(DST, "w", encoding="utf-8") as f:
    f.write(html)

print("wrote", DST, len(html), "bytes")
