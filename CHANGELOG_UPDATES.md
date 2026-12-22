# Changelog — Updates

Rolling log of everything added, fixed, or changed, oldest first. Read top to bottom for the full
history. Also doubles as a living checklist: check items off as they're completed, add new ones as
they're discovered -- don't delete completed items, mark them done.

## What this repo is (50,000ft)
roadcodez.com's static marketing site -- no frameworks, plain HTML/CSS/JS, built with `python3
build.py` from `src/` into `site/` (the deployable output). Three lanes: Trucking, Training, AI.
Dark/chrome/gold futuristic truck-and-globe look. Not deployed live yet as of this bootstrap.

## Checklist
- [x] Site structure + build pipeline (src/ -> site/, header/footer shared across pages)
- [x] Core pages: index, trucking, training, ai, 404
- [x] Dragon Forge Digital partnership content
- [x] Smith System & 5 Keys training content
- [ ] Go live / deploy site/ to production hosting
- [ ] Confirm Prime Inc. branding/trailer-lettering policy before launch (see PLAN-site-update.md)
- [ ] Run `tools/verify.py` site checks before every deploy (standing project rule)

## Log

- 2026-12-03 -- bootstrap: added CHANGELOG_VERSION.md, CHANGELOG_UPDATES.md, PLATFORM_CHECKIN_LOG.md.
  (Earlier build history not reconstructed here -- see `git log` for the real commit history.)
- 2026-12-22 -- About page, career step 3 ("Contracting, into software-defined radios"): added that
  the work included developing courseware for multi-vendor systems-of-systems, then delivering
  platform training, over-the-shoulder coaching and forward-deployed support.
- 2026-12-22 -- fix: `.steps` lists (About, Training) showed each number twice on the live site --
  the browser's own "3." marker plus the round badge. Removed the default list marker and indent
  in `site/css/styles.css`; cards now use the full column width.
- 2026-12-22 -- fix: after v0.4 deployed, the step-number fix did not show on a phone that had the
  old `styles.css` cached (the new About copy did show, so the HTML was current). `build.py` now
  adds `?v=<content hash>` to the `css/styles.css` and `js/site.js` links, so any change to those
  files changes the URL and browsers fetch the new file. `tools/verify.py` link check accepts the tag.
