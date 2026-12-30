# Rodeo Cowhide Tumbler page (findcentral.live)

Preview: https://claude.ai/artifact/Hf5KhuoxawoAJ16dm68sfj
Layout reference: coachcups.shop product page. Our own brand, copy, photos and colours.

- `shopify/rodeo-cup.src.liquid`: edit this. `node build.js shopify/hide-texture.jpg` (needs `liquidjs`) builds `rodeo-cup.liquid`, `product.rodeo.json` and the preview from it.
- `photos/`: `1-` to `5-` are the gallery in order, `r-` are the five reason pictures, `unboxing.mp4` is the caption-free video. All are cut from the user's cup video.

## Install by hand (used when the Shopify connector cannot sign in)
1. Products > Import: `shopify/rodeo-product.csv`. Photos load from this public repo at commit 11f4d74.
2. Online Store > Themes > Upload zip: Horizon 4.5.1 plus `sections/rodeo-cup.liquid`, `templates/product.json` and `product.rodeo.json` (same content), `templates/index.json`, and `photos/r-*.jpg` + `4-unboxing.jpg` as `assets/rodeo-*.jpg`. The zip is not kept here: Horizon's licence does not allow passing it on publicly.
3. Preview, test the cart, publish, turn off the password page. Pick the unboxing video in the section later.
Add-ons are off. Theme check: 0 errors.

Not tested inside Shopify yet: rendered with a stand-in store and cart only.
Left out from the reference: "20 left" (shows only from real stock of 20 or fewer), its reviews (review blocks are ready for real ones), its inflated compare-at prices, free shipping claim (not confirmed).
