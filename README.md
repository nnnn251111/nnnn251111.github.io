# nnnn251111.github.io

A static robotics portfolio for teleoperation, robot learning and manipulation in real and simulated environments. Main pages are readable without JavaScript. A small script only loads optional video configuration. No package manager, framework, analytics, external fonts or build process is required.

## Preview

```bash
python3 -m http.server 8768 --bind 127.0.0.1
```

Open http://127.0.0.1:8768/ . Use an HTTP server for the optional media configuration; opening HTML through file:// may block fetch.

## Structure

- `index.html`: profile introduction and five selected projects.
- `projects/*.html`: technical solutions, evidence and further experiments.
- `assets/style.css`: responsive light academic design.
- `assets/diagrams/`: editable SVG routes and PNG versions for GitHub compatibility.
- `assets/media.json`: video slots; empty until real footage is supplied.
- `docs/MEDIA.md`: adding videos, posters and captions.
- `docs/CONTENT_NOTES.md`: content boundaries and reference choices.

Publication commands for Profile and GitHub Pages are in [`docs/PUBLISH.md`](docs/PUBLISH.md). This repository should be named **nnnn251111.github.io**, with Pages serving the root of main. `.nojekyll` prevents unnecessary Jekyll processing.

The public identity is currently the GitHub username. Update confirmed name/contact information in the header, intro, metadata and Profile README together. Video assets are not bundled. New speculative results must stay in the Further experiments sections.

## Checks

```bash
python check_site.py
node tests_media.cjs
```

Static links, media contracts and video-mounting logic are tested; these checks do not substitute for real browser layout or actual video playback.
