# iic-verify

Independent mirror of the Internet Identity Card™ card-verification page.

This repository hosts a static, self-contained copy of
[verify-anchor.html](https://www.internetidentitycard.com/verify-anchor.html)
from the main site (internetidentitycard.com), served here via GitHub Pages so
that checking a card's integrity and blockchain anchor does not depend solely
on the main site's own infrastructure.

- Canonical page: https://www.internetidentitycard.com/verify-anchor.html
- This mirror: https://httpscard.github.io/iic-verify/

Everything runs client-side, in a sandboxed `<iframe>` with no network access.
Nothing you drop onto the page is uploaded anywhere — the check happens
entirely in your own browser.

To update this mirror after a change to the canonical page, copy the new
`verify-anchor.html` content into `index.html` here and push.
