# Rigid Box Manufacturer Website — Deployment Guide

## Project structure

```
rigidluxe-website/                     # GitHub repo root
  functions/api/quote.js               # Cloudflare Pages Function (Brevo)
  Rigid-Box-Project/09-Development/site/
    index.html                         # Homepage
    quote.html                         # RFQ form
    robots.txt                         # Disallow all until launch
    sitemap.xml                        # XML sitemap
    assets/
      css/site.css                     # Shared design system
      js/site.js                       # Menu, form, tracking events
      images/                          # Hero, QR codes, concept images
```

> Cloudflare Pages reads `/functions` from the **repository root**, not from the static output folder. The static build output directory is `Rigid-Box-Project/09-Development/site`.

## 2. Cloudflare Pages deployment

1. Log in to Cloudflare dashboard → **Pages**.
2. Click **Create a project** → **Connect to Git**.
3. Select the GitHub repository `rigidluxe-website` and branch `main`.
4. Build settings:
   - **Framework preset:** None
   - **Build command:** leave empty (static site, no build step)
   - **Build output directory:** `Rigid-Box-Project/09-Development/site`
5. Click **Save and Deploy**.
6. After deployment, Cloudflare gives you a `*.pages.dev` preview URL and lets you add a custom domain.

## 3. Brevo API configuration

1. Sign in to [Brevo](https://app.brevo.com/) and create an SMTP/API key at **Settings → SMTP & API → API keys**.
2. In Cloudflare Pages project → **Settings → Environment variables**, add:
   - `BREVO_API_KEY` = your Brevo API key
   - `BREVO_SENDER_EMAIL` = a verified sender address (e.g. `noreply@yourdomain.com`)
   - `ALLOW_ORIGIN` = your live domain or `*` for testing
   - `QUOTE_TO_EMAIL` = optional override for the inbox address (defaults to `bpf2000@foxmail.com`)
3. Redeploy the project so the function reads the new variables.

## 4. Form behavior

- The RFQ form posts to `/api/quote` (Cloudflare Pages Function).
- The function forwards the inquiry to `bpf2000@foxmail.com` via Brevo SMTP API.
- Attachments are base64-encoded and sent as Brevo attachments.
- The customer sees a success message on the page after submission.

## 5. Before public launch

1. Replace `example.com` in `sitemap.xml`, canonical URLs and Open Graph tags with the real domain.
2. Change `<meta name="robots" content="noindex,nofollow">` to `index,follow` on every page.
3. Update `robots.txt` to `Disallow:` (empty) and uncomment the Sitemap line.
4. Replace the concept hero image `hero-rigid-box-collection-concept.png` with approved factory photography.
5. Verify QR code images are still valid and scannable.
6. Test the form on the live URL with a real attachment.
7. Connect Google Search Console and submit `sitemap.xml`.
8. Replace the GA4 placeholder (`G-XXXXXXXXXX`) if you add real Google Tag Manager code.

## 6. Security notes

- The Brevo API key never appears in front-end code; it lives only in Cloudflare environment variables.
- File uploads are limited by Cloudflare worker memory/time; keep attachment guidance reasonable.
- Add rate limiting or a Cloudflare Turnstile widget if spam becomes a problem.
