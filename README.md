# Liftbook: gym tracker app

An installable phone app (PWA) for logging gym sessions. Once installed it opens full-screen from your home screen like any other app and works offline. No account, no server: your data stays on your phone.

## What it does

- **Workout logger**: start empty or from a routine. Each set row shows what you did last time; tick a set and it fills from that if you left it blank. Supports warm-up sets, notes per exercise, reordering, and replacing exercises. Edit or repeat past workouts.
- **Rest timer**: starts on its own when you tick a set. ±15 s and skip buttons, a beep, and vibration on Android.
- **Personal records**: heaviest weight and best estimated 1RM, flagged when you finish a workout.
- **Progress**: est. 1RM, heaviest-weight and volume charts per exercise, rep-max table, sets per muscle group (last 30 days).
- **Body weight**: log entries and see a trend chart with 30-day change.
- **Routines**: Push/Pull/Legs starters included. Build your own, or save any finished workout as a routine.
- **History**: training-day heatmap, workouts grouped by month, shareable summaries.
- **Tools**: plate calculator (draws the loaded bar, knows your gym's plates), 1RM calculator with a % table, standalone rest timer, 73-exercise library plus custom exercises.
- **Exercise types**: weight × reps, reps only, timed holds (enter `1:30`), and cardio with distance and time.
- **Settings**: kg/lb, default rest time, weekly goal, keep screen on during workouts.
- **Your data**: JSON backup/restore, CSV export, sample data to try it out.

## Run it right now

- **Any computer:** double-click `dist/Liftbook.html`. It runs in your browser with no install or server, and your log is saved in that browser.
- **Claude link:** open the Liftbook artifact on claude.ai from any phone or computer. Your log is saved to your Claude account and syncs between devices. In the Claude desktop app, Tools → "Install as a desktop app" gives it its own window.

`dist/Liftbook.html` is built from the source files: after editing them, run `python3 build.py`.

## Put it on your phone as an installed app

A PWA has to be served over HTTPS once so your phone can install it. After that it runs offline. Free options:

**GitHub Pages**
1. Create a new GitHub repository and upload everything in this folder (keep the `icons/` folder).
2. Go to Settings → Pages → Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
3. After a minute, open `https://<your-username>.github.io/<repo-name>/` on your phone.

**Netlify Drop**: drag this folder onto https://app.netlify.com/drop and open the link it gives you.

Then install it:
- **iPhone**: open the link in **Safari** → Share → **Add to Home Screen**.
- **Android**: open it in Chrome → tap **Install** in the banner, or ⋮ → **Install app**.

To try it on a computer: `python3 -m http.server 8000` in this folder, then open http://localhost:8000.

## Good to know

- Data is stored in the app's local storage on that device. **Use Tools → Backup now and then**, and before switching phones (Restore on the new one).
- Deleting the home-screen app or clearing Safari/Chrome website data erases it.
- After changing any file, bump `VERSION` in `sw.js` so installed copies update. The update shows up the next time the app is opened.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | App shell |
| `styles.css` | Look and layout (light and dark) |
| `app.js` | All app logic |
| `data.js` | Built-in exercises and starter routines; edit to add your own defaults |
| `sw.js` | Offline caching |
| `build.py`, `dist/Liftbook.html` | Builds the one-file version that runs by double-clicking |
| `manifest.webmanifest`, `icons/` | Install name, icons and home-screen shortcuts |
