# Rodeo Cowhide Tumbler page (findcentral.live)

Preview: https://claude.ai/artifact/Hf5KhuoxawoAJ16dm68sfj
Layout reference: coachcups.shop product page. Our own brand, copy, photos and colours.

- `shopify/rodeo-cup.src.liquid`: edit this. `node build.js` (needs `liquidjs`) builds `rodeo-cup.liquid`, `product.rodeo.json` and the preview from it.
- `photos/`: `1-` to `5-` are the gallery in order, `r-` are the five reason pictures, `unboxing.mp4` is the caption-free video. All are cut from the user's cup video.

## In Shopify (Dec 30, 2026)
- Product `gid://shopify/Product/15782898008300`, handle `rodeo-cowhide-tumbler`. Files are uploaded as `rodeo-<name>`.
- Section and template are published on theme 192372670700 (Dec 30, 2026, user said yes).
- Checked: phone and desktop screenshots inside Shopify; Shopify's own order calculation gives $59.99, $99.99, $139.99; the live cart gives the same three prices on phone and desktop sizes.
- Still to do: one checkout test on a phone. To change the page, edit the source, build, then write both files to the theme and compare md5.
- The last FAQ answer links to the contact page now. Shipping and return policy links appear by themselves once those policies exist.
- `shopify/index.json` is the same page as a home page. Not installed: the home page is still Shopify's default.
- `shopify/rodeo-product.csv` and the hand-made theme zip are replaced by this install. Do not import or upload them: the product already exists.
- Add-ons are off. If confirmed: create them as products, pick them in the section, add an FAQ question.

Left out from the reference: "20 left" (shows only from real stock of 20 or fewer), its reviews (review blocks are ready for real ones), its inflated compare-at prices, free shipping claim (not confirmed).

## Whole-store setup (published Dec 30, 2026)
Homepage (`index`), every collection including the catalog (`collection`) and the default `product` template all show this page. Rodeo logo, icon, colours and fonts (Zilla Slab, Assistant) are theme settings, so cart, contact, search and policy pages match. Placeholder social icons were removed from the footer.
When a second product is added: put the normal `main-collection` section back in `templates/collection.json` and the normal `product-information` section in `templates/product.json` (both in Horizon 4.5.1).

## Photo edits (Dec 30, 2026, user request, live)
- Gallery photo 3: fringe purse taken off the straw, plain see-through brown straw with an open top. File name still says "topper".
- Gallery photo 4: the solid rod in the bag opening is now a hollow straw.
- Both are edits of the originals (`gpt_image_2_6`, 8 credits for 4 options), swapped in place with Shopify `fileUpdate`. Originals: commit 88ae4fa.
- The purse is still in the unboxing video, the box art, the "Fringe bag topper" reason and the "what comes in the box" text.
- From the cloud session the Higgsfield and Shopify image hosts are blocked. What works: `media_import_url` with the public store photo address, then the Higgsfield sandbox for sizing and for the upload to Shopify (staged upload, PUT, only the Content-Type header).
