# Rodeo Cowhide Tumbler page (findcentral.live)

Preview: https://claude.ai/artifact/Hf5KhuoxawoAJ16dm68sfj
Layout reference: coachcups.shop product page. Our own brand, copy, photos and colours.

- `shopify/rodeo-cup.src.liquid`: edit this. `node build.js shopify/hide-texture.jpg` (needs `liquidjs`) builds `rodeo-cup.liquid`, `product.rodeo.json` and the preview from it.
- `photos/`: `1-` to `5-` are the gallery in order, `r-` are the five reason pictures, `unboxing.mp4` is the caption-free video. All are cut from the user's cup video.

## Install
1. Copy the live theme. Add `sections/rodeo-cup.liquid` and `templates/product.rodeo.json`.
2. Product "Rodeo Cowhide Tumbler", option Bundle: Buy 1, Buy 2, Buy 3 with price and compare-at price. Upload the gallery, choose the `rodeo` template.
3. Add-ons as real products, then pick them in the section. Pick the reason photos and video.
4. Test add to cart and checkout, publish, turn off the password page.

Not tested inside Shopify yet: rendered with a stand-in store and cart only.
Left out from the reference: "20 left" (shows only from real stock of 20 or fewer), its reviews (review blocks are ready for real ones), its inflated compare-at prices, free shipping claim (not confirmed).
