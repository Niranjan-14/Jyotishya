# Jyotishya Panchanga (Kannada + English)

FastAPI + Swiss Ephemeris backend, installable mobile web app (PWA), Play Store via Trusted Web Activity.

## Features
- Daily panchanga: tithi, nakshatra (+pada), yoga, karana, vara, masa, samvatsara, ritu, ayana, end times with
  ghati, sunrise/sunset/moonrise/moonset, Rahu Kala, Yamaganda, Gulika, Abhijit, Brahma muhurta, Varjyam
- Month calendar with ekadashi/amavasya/purnima/pradosha/sankranti and major festivals
- Kundali milan: Guna table (36) with the 12 kootas (Dwadasha koota) + Manglik check
- Birth chart (rasi, South Indian layout), navamsa, Vimshottari dasha
- Indicative muhurta finder (marriage, griha pravesha, upanayana, vehicle)

## Run locally
    cd backend && pip install -r requirements.txt && uvicorn main:app --port 8000
    open http://localhost:8000

## Deploy (needed before Play Store)
Any container host (Render, Fly.io, Railway, Cloud Run): build the Dockerfile in this folder.
You need an HTTPS URL, e.g. https://panchanga.example.com

## Play Store (Trusted Web Activity with Bubblewrap)
Needs Node 18+, JDK 17 and Android SDK on your own machine.

    npm i -g @bubblewrap/cli
    bubblewrap init --manifest https://YOUR-DOMAIN/manifest.webmanifest
    bubblewrap build          # creates app-release-bundle.aab and prints the SHA-256 signing fingerprint

1. Put the fingerprint in https://YOUR-DOMAIN/.well-known/assetlinks.json (serve it from /web/.well-known/):
       [{"relation":["delegate_permission/common.handle_all_urls"],
         "target":{"namespace":"android_app","package_name":"com.yourname.panchanga",
                   "sha256_cert_fingerprints":["AA:BB:..."]}}]
2. Create a Google Play Developer account (one-time US$25), create the app, upload the .aab.
3. Needed for the listing: 512px icon (web/icon-512.png), 1024x500 feature graphic, 2+ phone screenshots,
   privacy policy URL: https://YOUR-DOMAIN/privacy (bilingual; matches the in-app consent. Chart and Prashna calculations run for the request and are not stored. Only with the user's consent, birth details and tab usage are stored on our private server. Family details, feedback taps and settings stay on the phone).
4. New personal developer accounts must run a closed test with 12+ testers for 14 days before production.

## Tests
    pip install -r requirements.txt pytest
    python -m pytest -q tests
See ACCURACY.md for what is checked.

## Verification status
- Tithi/nakshatra/yoga/karana end times, sunrise, Rahu Kala checked against Drik-based sources for 18 Dec 2026.
- Graha Maitri, Nadi, Gana tables cross-checked against PyJHora on all 11,664 nakshatra-pada pairs.
- Dashakoota and the Vashya/Tara/Yoni variants are baseline rules; confirm against the reference you follow.

## Horoscope extras
- **Yogini dasha** (36-year cycle, nested like Vimshottari), **Ashtakavarga** (BPHS tables, Sarva total 337) and **Shadbala** (six-fold strength, virupas/rupas/ratio).
- Shadbala follows the classical definitions; small differences from other software are normal (Abda/Masa lord convention, Yuddha bala, ayana bala rounding).
