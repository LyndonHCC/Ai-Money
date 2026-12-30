# Rodeo Cowhide Tumbler page (findcentral.live)

Preview: https://claude.ai/artifact/Hf5KhuoxawoAJ16dm68sfj
Layout reference: coachcups.shop product page. Our own brand, copy, photos and colours.

- `shopify/rodeo-cup.src.liquid`: edit this. `node build.js` (needs `liquidjs`) builds `rodeo-cup.liquid`, `product.rodeo.json` and the preview from it.
- `photos/`: `1-` to `5-` are the gallery in order, `r-` are the five reason pictures, `unboxing.mp4` is the caption-free video. All are cut from the user's cup video.

## In Shopify (Dec 30, 2026)
- Product `gid://shopify/Product/15782898008300`, handle `rodeo-cowhide-tumbler`. Files are uploaded as `rodeo-<name>`.
- Section and template are saved on theme 192372670700, waiting for `theme_publish`.
- Checked: phone and desktop screenshots inside Shopify; Shopify's own order calculation gives $59.99, $99.99, $139.99; cart buttons only against the stand-in cart.
- Still to do: test the real cart once the password is off or known, publish. To change the page, edit the source, build, then write both files to the theme and compare md5.
- FAQ links only to the contact page. Add shipping and return policy links after those policies exist.
- Add-ons are off. If confirmed: create them as products, pick them in the section, add an FAQ question.

Left out from the reference: "20 left" (shows only from real stock of 20 or fewer), its reviews (review blocks are ready for real ones), its inflated compare-at prices, free shipping claim (not confirmed).
