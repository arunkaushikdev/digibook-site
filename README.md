# Digibook website

Static marketing site for the Digibook Android app (Home, Features, About, Contact, Privacy, Terms). No build step needed to serve it.

- Edit copy in `tools/build.py`, then run `python3 tools/build.py` to regenerate the HTML pages, `sitemap.xml` and `robots.txt`.
- Styles: `assets/style.css`. Behaviour and the contact form: `assets/site.js`.
- Form submissions are emailed to `arun.idevs@gmail.com` through FormSubmit.
- Deployed with GitHub Pages from the `main` branch root at https://arunkaushikdev.github.io/digibook-site/
- The privacy policy URL for Play Console is https://arunkaushikdev.github.io/digibook-site/privacy.html

- App updates page (`status.html`): edit the lists at the top of `tools/status.py` (fixed, pending, roadmap, last-updated time) and run `python3 tools/status.py`. Do not run `tools/build.py`: it would overwrite the hand-edited `index.html` hero.
