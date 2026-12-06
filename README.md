# Streaks

A simple habit streak tracker. Check in each day and watch the grid fill up. It works offline, and your data stays on your device (saved in the browser's localStorage). Use the Backup button in the app now and then to keep a copy.

**Live:** https://malachiaflynn.github.io/streaks/

## Install on iPhone

1. Open https://malachiaflynn.github.io/streaks/ in **Safari**.
2. Tap the **Share** button.
3. Tap **Add to Home Screen**, then **Add**.

It opens full screen from the Home Screen icon, like a normal app.

## Shipping an update

Edit the files, change the cache name in `sw.js` (for example `streaks-v1` to `streaks-v2`), then commit and push. GitHub Pages redeploys on its own.

## Editing locally

Run `python3 dev.py` and open http://localhost:4545. The page reloads itself every time you save a file, and the offline cache is turned off there so you always see the latest version.
