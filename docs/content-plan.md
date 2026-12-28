# Weekly evergreen guides – plan

Three guide drafts every week for gujarathavaman.in, written in Gujarati for Gujarat's farmers.
Drafts only: the editor (Dipak) checks and publishes them in Pages CMS.

## The weekly mix

1. **Crop and weather for the season**: what farmers need in the coming 2–6 weeks (sowing, protection, harvest, storage).
2. **Animal husbandry or farm machinery**, alternating each week (cattle, buffalo, goats, fodder, milk; tractor, implements, pumps, drip).
3. **Government scheme how-to**: how to apply, documents, deadlines, official portal. Not news of new decisions.

Write each guide for the season it will be read in: aim 2–6 weeks ahead of when farmers need it.

## Open schemes box (/government-schemes/, every run)

- Search the web for farmer schemes, relief packages, MSP registration or purchase windows and i-Khedut application windows that are open now or announced for Gujarat. Prefer official sources (gujarat.gov.in sites, i-Khedut, PIB, Akashvani); a news report is fine to find it, but give the official portal as the link.
- For each new item, add a file in content/schemes/ (see the existing ones for the fields) with **published: false**, so the editor approves it in Pages CMS ("હાલ ચાલુ યોજનાઓ"). Plain Gujarati, 2-3 lines, no amounts or dates you could not confirm; badge with the last date; expires_on one day after the last date; districts: the district slugs it applies to (comma-separated, as in the site's addresses), empty if it is for all of Gujarat.
- For existing items: if a last date was extended or an item ended, do not edit the live file; write the suggested change in the run summary.
- Never add a phone number or amount you could not confirm from an official or two independent sources.

## Livestock pages: keeping them current

- **One livestock guide a month at least:** in the first run of each month, slot 2 is an animal husbandry guide (not machinery), chosen from the season calendar below. Titles with પશુ/ગાય/ભેંસ/દૂધ/ચારો/બકર/વાછર are listed on /pashupalan/ automatically.
- **Every 3 months (first run of Jan, Apr, Jul, Oct):** check the /pashupalan/animal-husbandry-schemes-gujarat/ page text (scripts/pashu_topics.py, slug "animal-husbandry-schemes-gujarat") against ikhedut.gujarat.gov.in. Do not edit the live page: write what is outdated (and the fix you suggest) in a draft note at content/articles/review-yojana-<date>.md with published: false, so the editor sees it in Pages CMS. Mention it in the run summary.
- The topic pages change on their own each month ("📌 …માં ધ્યાન રાખો", MONTHLY in scripts/pashu_topics.py) and their sitemap date changes only when their text changes (scripts/page_dates.json). Never bump dates without a real change.

## Season calendar (Gujarat)

- **Dec–Jan:** cumin/wheat care in cold, frost, cold care for cattle, winter milk yield, Kisan Credit Card, soil health card.
- **Feb–Mar:** rabi harvest and storage, mango flowering, summer groundnut/bajri/mag sowing, green fodder for summer, harvester/thresher readiness.
- **Apr–May:** summer ploughing, soil testing, tractor service before monsoon, heat care for animals, spotting fake seed, cyclone readiness.
- **Jun–Jul:** cotton and groundnut sowing, seed treatment, lightning safety, pre-monsoon animal vaccination, crop insurance enrolment.
- **Aug–Sep:** pink bollworm, waterlogging, lumpy skin and monsoon animal diseases, weeding.
- **Oct–Nov:** groundnut drying and storage, rabi sowing, MSP procurement registration, unseasonal rain.
- **Any time:** Gir and Kankrej cows, mineral mixture, drip irrigation and subsidy, tractor safety, PM-Kisan eKYC, 7/12 and 8-A online.

## Rules

- Gujarati, natural news style, short paragraphs, `##` subheadings, lists where useful. English digits only.
- Facts only from official or university sources (IMD, Gujarat agriculture/animal husbandry department, i-Khedut, AAU, JAU, NAU, SDAU, ICAR, KVK). Search before writing; never invent figures.
- No pesticide, medicine or vaccine product names or doses; say "KVK / ખેતીવાડી અધિકારી / પશુચિકિત્સકની સલાહ લો".
- No tractor or company brand names (site is non-commercial).
- Scheme guides: amounts and dates checked on the official site at writing time, with a line "છેલ્લે તપાસ્યું: <date>" and the official portal link.
- Wording: ઝાકળ for dew, ધુમ્મસ for fog, પવનના આંચકા for wind gusts (ઝાપટાં only for rain showers). No "સાવધાન/ગંભીર" level words.
- Do not repeat a topic already in content/articles (check titles of guide-*.md) or in the log below.

## Draft format

Pictures: after pushing, the "Build pages after an edit" workflow draws each new guide's picture
(scripts/guide_image.py) into news/img and sets the image field. If rsvg-convert and the Hind Vadodara
font are available, you may run `python3 scripts/guide_image.py` yourself before committing.

File: `content/articles/guide-<latin-slug>.md`. Never overwrite an existing file. Front matter:

```
---
published: false
title: "<curiosity-style Gujarati headline>"
description: "<1–2 sentence summary>"
kind: special
editor: "Bhini ‘Farmer’"
image: "/news/img/guide-<latin-slug>.png"
image_alt: "<short Gujarati alt>"
drafted_at: "<UTC ISO time>"
published_at: ""
---
```

End every guide with:

*આ માર્ગદર્શિકા સામાન્ય જાણકારી માટે છે. તાજી આગાહી અને સત્તાવાર ચેતવણી માટે હવામાન વિભાગ (IMD) અને કૃષિ સલાહ માટે નજીકના કૃષિ વિજ્ઞાન કેન્દ્ર (KVK) કે ખેતીવાડી અધિકારીનો સંપર્ક કરો. જિલ્લાવાર તાજી આગાહી: [gujarathavaman.in](https://gujarathavaman.in/)*

## Log (append one line per draft: date · type · slug)

- 2026-12-12 · crop/weather · guide-gujarat-monsoon-kyare-bese-chhe
- 2026-12-12 · crop/weather · guide-mavthu-pak-bachav
- 2026-12-12 · crop/weather · guide-gujarat-thandi-garmi-kya
- 2026-12-12 · weather · guide-imd-alert-rang-arth
- 2026-12-12 · weather · guide-varsad-shakyata-mm-arth
- 2026-12-12 · crop · guide-ravi-vavni-kyare
- 2026-12-12 · weather · guide-western-disturbance
- 2026-12-12 · crop · guide-zakal-him-pak-raksha
- 2026-12-12 · crop/animal · guide-heatwave-pak-pashu
- 2026-12-12 · weather · guide-vavazodu-khedut-taiyari
- 2026-12-12 · weather · guide-aagahi-kevi-rite-vanchvi
- 2026-12-14 · crop · guide-ghau-piyat-kyare
- 2026-12-14 · machinery · guide-drip-fuvara-jalvani
- 2026-12-14 · scheme · guide-kisan-credit-card-kevi-rite
- 2026-12-21 · crop · guide-aamba-mor-sambhal
- 2026-12-21 · animal · guide-thandi-gay-bhens-doodh
- 2026-12-21 · scheme · guide-soil-health-card-kevi-rite
- 2026-12-28 · crop · guide-jiru-charmi-bhuki-chharo
- 2026-12-28 · machinery · guide-thresher-salamati-taiyari
- 2026-12-28 · scheme · guide-pm-kisan-ekyc-kevi-rite
