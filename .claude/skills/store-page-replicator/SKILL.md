---
name: "store-page-replicator"
description: "Build or revamp a Shopify store/product page for the user: replicate a reference page, or design one from scratch from the product's niche, using their product, branding, copy and images."
---


> `CLAUDE.md` section 14 holds the store map and prices. It wins where anything here disagrees.

# Store Page Replicator

## Step 0: Right store, safe workspace (mandatory, before ANY Shopify read or write)
- Call store_info and check the domain is this product's store (CLAUDE.md section 14). The Shopify connector holds ONE store for the whole account: switch-shop changes it for every running session. Wrong store = STOP, tell the user which store is connected and which one is needed, and switch only when they say so. Do store work one session at a time.
- AutoDS needs no switching (one account, pass the right store id).
- Load the Shopify server's matching skill (use_skill) before using the GraphQL or theme tools.
- Build in a draft/unpublished theme or the product template; never publish the theme until the user says yes. Ask before anything hard to undo (publishing, deleting products, changing prices on live products, archiving).
- When a new store or product is set up, add it to the store map in CLAUDE.md (domain, myshopify domain, theme id, product id/handle, prices, discounts, supplier) and push to main.

## Modes (pick automatically)
- REPLICATE: the user gives a reference page/video. Follow Steps 1-4 below.
- CREATE: no reference, empty or new store. Run 'Autonomous build by niche' below, then Steps 2-4.
- REVAMP: store/page already exists and the user says redo, upgrade or revamp it. Audit it, keep the product, domain and real data, rebuild the design with 'Autonomous build by niche', then Steps 2-4.
If a reference is supplied, REPLICATE wins. Otherwise do not stall asking for one: decide, build, and flag assumptions in the summary.

Goal: take a reference product page and build an equivalent page on the user's own store that LOOKS the same (colors, fonts, shapes, spacing, photo style) and works the same (section order, bundles, upsells, cart flow), filled with THEIR product, THEIR brand, THEIR original copy and THEIR images. Aim for a near-exact structural match (section order, bundles, upsells, cart flow). The LOOK is designed for the product's niche : stores must NOT all look the same. Keep the proven structure, pick the palette, fonts and a few subtle accents from the niche so the buyer recognizes it as made for them.

## Inputs (ask only for what is missing; a reference is optional in CREATE/REVAMP)
- Reference: URL (strip tracking params like utm_* and fbclid; very long URLs get rejected) AND/OR a screen recording or screenshots. WebFetch and Chrome are often unavailable (the phone app cannot connect Chrome), so a recording is the best source: extract frames with ffmpeg (fps=0.5 contact sheet first, then several frames per section at 480-600px wide, hstacked) and read every section top to bottom including the cart drawer and checkout.
- Target store + domain, product (name, supplier/AutoDS link, photos), niche and buyer, product photos (upload_file picker, or stagedUploadsCreate + curl POST with --form-string params, then productSet files / fileCreate; Higgsfield images can go in by productUpdate media originalSource = the CloudFront URL), pricing, guarantee and shipping terms (often identical when the supplier is the same), and unit cost (COGS, landed) for any sale, discount or spin-wheel math.

## Autonomous build by niche (CREATE and REVAMP, no reference needed)
Goal: the user names the product and what they are selling; Claude designs and builds the whole page itself, to the same bar as a replicated page.

### A. Intake (only what cannot be inferred)
Need: product name or link, their product photos (or a supplier link to pull from), selling price, unit cost (COGS, landed). Everything else Claude decides: niche, audience, brand name if none, palette, fonts, copy, bundle tiers, upsells. Check memory/area files for the store or product first so nothing they already told us is asked again. If price or cost is missing, use a sensible placeholder, mark it clearly, and never launch the sale or spin math on a guess.

### B. Niche analysis (do this before any design)
1. Classify the niche (e.g. seasonal/Christmas gift, kids/toys, beauty, pet, car accessory, home/decor, fitness, tech gadget, fashion/apparel, digital product) plus buyer (who, age, gift vs self, impulse vs considered), price tier, and emotional hook.
2. Research with WebSearch/WebFetch and, if connected, AutoDS winning-products / TikTok tools: 3-5 top stores or pages in the same niche. Note their section order, tone, photo style, bundle structure, and upsells. Learn from them; never copy text, images, logos or characters.
3. Write a one-paragraph design brief: mood, palette (hex), heading and body Google fonts, corner radius, photo style, hero angle, brand voice.

### C. Niche playbook (defaults, adjust to the research)
- Seasonal/gift (Christmas, Valentine, etc.): warm festive palette, script accent font for stamps, gift-giving copy, 'arrives in time' shipping note ONLY if the supplier can honor it, themed decor in banner and photos.
- Kids/toys/character-adjacent: bright rounded shapes, playful display font, parent-trust icons (safe materials only if true), original characters only, never licensed IP.
- Beauty/personal care: clean cream/blush palette, serif or light display headings, before/after ONLY with real images, ingredient or how-to-use accordions.
- Pet: friendly rounded type, owner-benefit bullets, size/fit guide.
- Car/gadget/tech: dark or high-contrast palette, spec grid, compatibility accordion, demo-video slot.
- Home/decor/sports fan: lifestyle-room hero, material and dimension accordions, theme colors of the sport or style.
- Digital product/ebook: clean minimal layout, what's-inside list, instant-delivery note, preview pages, FAQ.
Every niche still gets: brand banner (Step 2a), Bundle & Save cards with Most Popular stamp (Step 2c, niche colours), upsell add-ons (Step 2b), a real sale countdown (Step 2d), spin-wheel preview only when the user asks (Step 2e), professional photo set (Step 1c), trust icon row, accordions, guarantee banner, FAQ, footer, cart drawer.

### D. Brand and copy
If the store has no brand yet, propose a name and wordmark style that fits the niche (check it is not an obvious trademark) and use it consistently: banner, announcement bar, footer, page title. Write all copy fresh: a benefit-led headline, 4-5 benefit bullets, short scannable description, FAQ answering real objections (shipping, returns, how it works, what's in the box). No fake reviews, ratings, sold counters or scarcity (see Honesty rules); build the reviews block empty and ready.

### E. Page structure (default section order)
Announcement bar with countdown, header, brand banner, gallery + title/price/bullets, Bundle & Save with add-ons, Add to cart + trust icons, accordions, lifestyle block, stat/benefit circles (only true claims), guarantee banner, reviews (real only), FAQ, Why Choose Us, footer. Reorder by niche research when the top stores in the niche do better with another order.

### F. Revamp-specific steps
1. Audit first: pull store info, current theme and product page via the Shopify tools (and a browser screenshot if available). List what is weak: blank banner, bad photos, no bundles, no upsells, no sale timer, slow or cluttered layout.
2. Never touch the live theme directly: work in a duplicate or unpublished theme copy (version-numbered), and keep the old one as a rollback.
3. Keep what works and is real: product IDs, handles, URLs (avoid breaking links/ads), domain, genuine reviews, policies. Replace the design, photos, copy and structure.
4. Before publishing, give the user a before/after summary and let them approve; do not publish the theme without their yes.

### G. Autonomy rules
- Make the design decisions yourself and do not ask them to choose colors/fonts/layout; state what you chose.
- Self-check every image and section against the design brief before showing him; fix flagged issues (spelling, missing elements, proportions, product design) yourself without asking.
- Show photo stills for approval before attaching them; ask first if credits would exceed their cap.
- If a tool needed for a step is unavailable (theme write, image model, Chrome), do everything else, say exactly what is blocked, and give the shortest path to unblock.
- After building, run Step 4 verification and deliver the Output summary.

## Step 1: Section map
List every section in order: announcement bar (rotating messages), header, gallery (thumbnail count and what each photo shows), title, rating line, price + compare-at + savings badge, benefit bullets, bundle cards (names, prices, compare-at, Save $ pill, You-save-% text, Most Popular tag, pre-selected card), add-on rows, add-to-cart button, sticky mobile bar, trust icon row, accordions, notices, lifestyle block, stat circles, guarantee banner, reviews, FAQ, Why Choose Us, footer, cart drawer (free-shipping progress bar, checkout button, payment icons). Record exact prices and discount math (Save $ = compare-at minus price; % = saved / compare-at).

## Step 1b: Visual analysis (be a master page analyzer)
Study frames at full size and write down, per section:
- Palette: page background, ink color, accent/CTA, tints for unselected cards and add-on strips, sticky-bar button, borders. Estimate hex values.
- Typography: heading feel (weight, width, tracking), body size, italic accents, script font for stamps. Pick the closest Google font (Lexend and Pacifico worked well).
- Shapes and spacing: corner radii, border widths, selected vs unselected card states, pill shapes, rotated stamps, button height and radius, section padding, dividers, icon style.
- Behavior: marquee announcement bar, swipe gallery, accordions, sticky bar, cart drawer.
Match the structure, shapes, spacing and behaviour closely. Colours and fonts come from the niche design brief (keep the reference's palette only when the user asks for it). Change brand name, logo, copy and images. Drop only elements that break the honesty rules. Mobile rule: on a phone the product must be visible on the first screen (product media first on mobile, compact headline).

## Step 1c: Photo analysis (compare THEIR photos to OURS)
List what each reference gallery photo is, in order. Typical set: (1) hero composite with the scene plus a feature strip, (2) the product alone on a pure white background, (3) a feature graphic such as 'N festive slides/videos included' grid, (4) the packaging box with a lifestyle window, then lifestyle photos. Build the same set from the user's photos, in the same order, all 1:1 (about 1200x1200) with no dead space: subject fills about 80-85% of the frame, centered, consistent white or matching background, no phone UI, no black bars, no letterboxing. Never publish an image with another store's watermark, and never leave a non-square image in the gallery (it leaves empty bands).

### Photo pipeline: professional studio shots, never visible edits
Quality bar: every photo must look like a studio photo. Crude edits (rembg cutouts, inpainting, fading parts of the product, re-laying tiles cropped from low-res screenshots) produced halos, smears and cut-off parts and were rejected by the user. Do NOT ship those.
Preferred pipeline (Higgsfield Money Machine, about 2.75 credits per 2k image):
1. Check balance. Use the product's public Shopify CDN image URLs with media_import_url to get media_ids; use their best, cleanest photos as references.
2. generate_image with model gpt_image_2_6, aspect_ratio 1:1, quality high, resolution 2k, output_format jpeg, image_references = those media_ids. One prompt per shot that LOCKS the product: describe its exact design details, say 'keep design, colors and proportions identical to the reference', quote every text line on a box, and ask for pure white seamless background, soft realistic shadow, centered, 80% fill, no text/logos/watermark/props (except the headline on feature graphics).
3. jobs_wait until done, then show_generation_by_ids so the user can see them. The sandbox usually cannot download the CloudFront result URLs, so you cannot inspect pixels yourself: say so, ask the user to approve or name defects (wrong stripes, garbled box text, wrong slide count) before anything is attached, and regenerate rejected shots.
4. After approval attach with update-product images (public result URLs), set the order with productReorderMedia (use mediaUserErrors), hero composite first.
If the image model is unavailable, say so and ask the user for clean originals instead of faking it. Never use an image carrying another store's watermark.





- Files the user supplies himself go through upload_file (picker), get_uploaded_files and fileUpdate referencesToAdd. Theme writes cannot carry binary images.

## Step 2: Map every section to the user's product
Same structure, same discount mechanics, same number of bundle tiers and prices as the reference unless the user sets their own. Write ALL copy fresh in their brand voice. Match the reference's palette, fonts, shapes and spacing. Use only their images. Never copy the reference's text, images, logo, brand name, characters or licensed IP.

## Step 2a: Brand banner (required on every store)
Every page carries the store's own branding at the top: a branded banner under the header with the BRAND NAME as a styled wordmark (script or bold display font, a theme-appropriate icon such as a Santa hat or basketball), a short product tagline, brand colors and a thin accent border. A plain store-name text logo or a bare announcement bar reads as blank and is not enough. Build it as its own section (sections/<brand>-brand-banner.liquid with brand and tagline as schema settings) and add it before the main product section in templates/product.json. Also put the brand name into the announcement bar messages.

## Step 2b: Upsells (every page)
Build the reference's upsell mechanics and add more: look for add-ons that fit TTHEIR product (extra accessory or refill packs, warranty, shipping protection, gift extras, a mystery box when the user defines the contents). Create each add-on as a real Shopify product (ACTIVE, tag addon, product type Add-on) so cart/add.js can add it, and hide add-ons from collection grids (filter the addon tag). Typical: shipping protection, 30-day warranty, extended battery, matching accessory. Show them as checkbox rows inside each bundle card. Do not invent strike-through prices for add-ons. Tell the user each add-on's price and promise and flag anything the supplier must fulfill.

## Step 2c: Bundle & Save standard (same STRUCTURE on every store, colours from the niche)
Reuse this layout; take every colour and font from the niche design brief (for example golf: deep green, sand, flag yellow, a serif heading; basketball: cream, maple, court orange, a bold condensed heading). Apply it to the announcement bar, header, banner, bundle cards, add-on rows, buttons, sticky bar, cart drawer and footer, with one or two subtle niche details (mowing stripes, court arcs, dimple texture), never clutter.
- Section label 'BUNDLE & SAVE' centered, letterspaced, with thin lines on both sides.
- One card per tier (Buy 1 / Buy 2 / Buy 3): rounded cards, unselected tint vs selected light background with an accent outline.
- Header row: big round radio, bold name, grey sub text ('Standard price' / 'You save 15%'), bold price right with strike-through compare-at under it. Buy 2 and Buy 3 show a 'SAVE $x' pill.
- 'Most Popular' stamp on the middle tier: slightly rotated badge in the accent colour, overlapping the card's top-right edge.
- Add-on rows inside the card: square checkbox, small photo tile, '+ Add <product>' text, price on the right. Ticking a box selects the card. The selected card's checked add-ons go into the cart with the bundle in one cart/add.js call.
- Bundle pricing (default): automatic, product-scoped Buy 2 / Buy 3 discounts (amount-off or % off, min quantity), so the cart charges what the card shows. Alternatives when needed: bundle variants (Bundle option) or Sale/Regular variants for a per-visitor timer test (Step 2d). Check the bundle math in the cart, not only on the page.
- Big rounded Add to cart button, 3-icon trust row, then accordions with left icons and chevrons.
- Sticky mobile bar: appears after the main button scrolls away; title, price, strike price, Save % pill, Add to cart.
- Cart drawer after add: 'Your cart', free-shipping message and progress bar (only if the store really ships free at that threshold), line items with image, quantity stepper and remove, 'Estimated total', Check out button, real payment icons via shop.enabled_payment_types | payment_type_svg_tag. If the theme's own drawer events are hard to hook (Horizon), build the drawer inside the product section.
- Pre-order variants (when a variant is not in stock yet): variant metafield custom.preorder=true drives a pre-order note, a 'PRE-ORDER NOW' button and a line-item property; in-stock variants keep the normal button.

## Step 2d: Sale countdown that is REAL (every store)
- The countdown ends at a real time and the price really changes when it ends. Two proven patterns:
  1. Fixed date: a countdown to a real end date set as a section setting (e.g. Dec 25 23:59 local time).
  2. Per-visitor A/B timer test: each visitor gets 15 min, 30 min or 1 hour at random, saved in localStorage so a reload does not reset it. Sale prices only while it runs. Built with a hidden product option Price: Sale / Regular (Sale variants carry compare-at = regular); on expiry the page shows regular prices, Sale cart lines are swapped to Regular (on expiry, page load, cart open and before checkout) and only Regular variants can be added. Cart attribute "Timer test" = 15 min / 30 min / 1 hour shows each order's group. Test URLs: ?offer_timer=15|30|60|end|reset. Winner: after the first 10 sales, count orders per group and set the section setting (timer_mode) to that time for everyone.
- Tell the user the limits: clearing browser data gives a new timer; a buyer already on Shopify checkout when it ends keeps the sale price. A server-side discount (code or Shopify Function) is the strict version once the store allows it.
- Placement: announcement bar, near the price, sticky bar and cart drawer (checkout itself is Plus-only). Keep the sale price above the user's profit floor (unit cost, shipping, fees).

## Step 2e: Spin-the-wheel (only when the user asks; preview first, then pre-checkout)
the user wants a spin-the-wheel where a shopper wins an extra discount if they add an upsell item. Checkout cannot host it on Basic, so place it in the cart drawer/cart page right before Check out. Rules: one spin per visitor (persisted); prizes only from tiers that keep margin above the user's floor (use COGS, shipping, fees and add-on margin); the prize unlocks only when an upsell add-on is in the cart and is applied as a real discount code; odds are shown honestly and never rigged. Build a standalone HTML preview artifact first and get approval before wiring it into the theme.

## Step 3: Build (do not guess theme markup)
- Product: create or update it with the GraphQL tools (variants, price, compare-at, media). No invented product facts: everything must match the supplier listing or the user's own product video. Supplier via AutoDS: check the in-stock variant photo before importing; import as a DRAFT and never publish an AutoDS draft that would create a second Shopify product (link the supplier to the existing variant in the AutoDS web app instead).
- Theme: duplicate the live theme (or use the draft) and edit it with theme_bash (read/edit files) and theme_commit; screenshot with theme_screenshot; theme_publish only after the user's yes. Name copies with a version number and keep the old theme as rollback.
- Prefer self-contained custom sections (sections/<brand>-product.liquid, <brand>-announce, -cards, -steps, -faq, -guarantee) plus one assets/<brand>.css, and point a product template suffix (and the homepage, if the store is single-product) at them.
- Gallery: drop images that are not roughly square so no dead space appears.
- Shipping: confirm the real checkout rates. Some stores use MARKET-DRIVEN shipping: deliveryProfileUpdate saves but does not change checkout; change rates with marketUpdate delivery.shipping. Check every delivery profile has a location in its location group, or products show sold out .
- Domain on Namecheap: A record @ -> 23.227.38.65 and CNAME www -> shops.myshopify.com, delete parking records; connect the domain in Shopify. An nginx 404 means the domain still points at another server.

## Step 4: Verify
- theme_screenshot (or a browser) at mobile width first, then desktop; compare section by section with the reference.
- Check: product visible on the first mobile screen, bundle math in the cart (automatic discounts apply), add-ons reach the cart drawer, sticky bar, timer behaviour (does not reset on reload, price really reverts, ?offer_timer test URLs), links, spelling, no leftover reference names or images, add-ons hidden from collections.
- Check the product is Active on the Online Store channel, payments and shipping rates configured, and no delivery-profile location gap.
- Report plainly what is done, what is not, and what is still unverified.

## Honesty rules
- Do not fabricate customer reviews, star ratings or review counts, '% said...' stats, fake scarcity ('went viral, stock is limited'), sold counters, or countdowns whose price does not really change, even when the user says to copy everything. They create refund, chargeback and ad-account/platform-policy risk. Build the structure ready and fill it only with real data; otherwise leave it out and say so.
- Only guarantee and shipping claims the supplier and store can honor.
- Paid add-ons (shipping insurance, warranty, extra packs, mystery box) only as real Shopify products with terms the user can honor. Never build add-on rows for products that do not exist.
- Never use another store's watermarked photos or copy their brand, logo or characters.

## Output
Short summary (phone screen): what is built and where to preview/publish, what matches the reference, what was intentionally left out and why, what the user must confirm (prices, promises, supplier fulfillment), and anything needed from them (photos to upload).