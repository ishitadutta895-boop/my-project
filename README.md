# My Money — Android-ready offline finance tracker

## What is included
- `index.html`: working finance tracker
- `manifest.webmanifest` and `sw.js`: installable/offline PWA support
- App icons
- Seeded balances and transactions reported through 23 December 2026

## Install on Android
This is an installable web app (PWA), not a signed APK. Android Chrome requires the files to be served from HTTPS (or localhost) to offer full installation and offline caching.

1. Publish the contents of this folder to a private or public HTTPS static host you control (for example, a static site host).
2. Open the HTTPS address in Chrome on your Android phone.
3. Open Chrome menu (⋮) → **Install app** or **Add to Home screen**.
4. Open the installed app. It works offline after its first successful load.

You can also open `index.html` locally for a quick preview, but browser restrictions may prevent install/offline features.

## Privacy and backups
- No accounts, trackers, analytics, ads, or bank connection.
- Data is stored in browser localStorage on that device and browser profile.
- Use Settings → Download full backup regularly.
- Use Restore from backup when moving to another device.
- Clearing Chrome site data or uninstalling may remove the local records.

## Important seeded-data note
Opening bank balance: ₹66,914.17. Opening cash: ₹100. A ₹600 cash balance adjustment is included because cash was later updated to ₹700 and its source was not specified. Expenses seeded: ₹4,800 clothes (UPI), ₹130 butter paper (UPI), ₹250 waxing (UPI), ₹20 juice (cash), ₹1,016 WishCare + kajal (UPI), ₹180 miscellaneous (cash). Current balances calculate to bank ₹60,718.17 and cash ₹500.
Pocket money of ₹500/month is a setting/expected amount; it is not added automatically as income. Record it when received.
The Jan–Mar bank spending allowance is calculated dynamically from the current bank balance, future salary dates, salary amount, and investment target. It excludes cash spending.
