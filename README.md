# Sellers Mint landing page

Single-page landing page built from the Sellers Mint Figma design, for hosting on GoHighLevel.

- `index.html`: the full page, open it in a browser to preview
- `images/`: all page images (WebP)
- `build_ghl.py`: builds `ghl-code.html`, the block to paste into a GHL Custom JS/HTML element
- `ghl-code.html`: built output

## Deploy to GoHighLevel
1. Upload everything in `images/` to the GHL Media library.
2. `python3 build_ghl.py <image-folder-url>` to point image links at the hosted files.
3. Paste `ghl-code.html` into a Custom JS/HTML element on a full-width funnel/website page.
4. In the script's `SM_CONFIG`, set `webhookUrl` (Inbound Webhook workflow trigger) and `calendarId` (GHL booking calendar).
