# Alpna Fruit POS + online shop

A fruit shop in Gujarat. Two apps share this repo:

1. **POS (billing)**: `index.html` at the root. One big file, built into an Android APK by
   `.github/workflows/build-apk.yml` and used on 8 devices (1 admin, staff phones, an iMin terminal).
   It syncs bills through the billing Firebase project.
2. **Customer shop**: `shop/`. A React app built into one self-contained file, `shop/index.html`.
   Customers sign in with phone number + 6-digit PIN (no SMS), browse fruit, and order.
   It uses a SEPARATE Firebase project (the "shop" project), never the billing one.

## Rules

- **Pushing to `main` builds a new APK.** Work on a branch; merge to main only when the owner says so.
- **Never edit the original billing code in `index.html`.** All shop features in the POS live in one
  add-on block at the end of the file, between `ALPNA ONLINE SHOP CONTROL` and
  `END ONLINE SHOP CONTROL`, just before `</body>`. It is admin-only and reads POS internals through
  `window.__AE_POS.get(name)`. Check with `git diff main -- index.html`: only lines inside that block
  should change.
- The shop's Firebase config sits in `shop/src/template.html` as `var SHOP_FIREBASE_CONFIG = null;`
  (null = preview mode with sample data). The owner's UID goes in `firestore.rules` in place of
  `PASTE_OWNER_UID_HERE`. Do not commit passwords.
- Costs are private (`private/` collection, owner only). Old sales keep the cost they had.

## Layout

- `index.html`: POS with the shop add-on.
- `firestore.rules`: rules for the shop Firebase project.
- `shop/src/`: `app.jsx`, `store.js`, `style.css`, `names.js` (POS fruit code → customer name,
  Gujarati name, shelf, picture), `template.html` (page head + config).
- `shop/assets/`: fruit pictures (WebP), shelf sprites, crate.
- `shop/art/`: scripts that rendered the pictures (GLSL in headless Chromium). Not needed for builds.
- `shop/tests/`: `fake.js` (simulated Firebase), `e2e.js` (POS + shop together), `chk.js`
  (recomputes analytics totals), `link.js`, `mkprev.py`, `mklink.py` (previews in `shop/previews/`).

## Commands (run inside `shop/`)

```
npm install
npx playwright install chromium   # first time only
npm run build          # writes shop/index.html
npm test               # e2e: must end with "ALL OK"
npm run previews       # backend preview + linked demo
npm run check-totals   # "independent totals match"
npm run check-linked   # "LINKED OK"
```

Run `npm run build` and `npm test` after every change to the shop or the add-on block.
Do not add shop packages to the root `package.json`: the APK build installs it.
