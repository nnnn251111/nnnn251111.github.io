# nnnn251111.github.io

支持中文／English 切换的机器人项目主页，展示遥操作、IL／VLA、感知增强与仿真工作。

A language-switchable static robotics portfolio for teleoperation, robot learning and manipulation in real and simulated environments. Default Chinese content remains readable without JavaScript. Small scripts switch the visible language and load optional videos. No package manager, framework, analytics, external fonts or build process is required.

中文维护教程见 [源码修改、预览与上传](docs/EDITING_GUIDE_ZH.md)。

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
- `assets/media.json`: hero montage and ordered project-video playlists.
- `docs/MEDIA.md`: adding videos, posters and captions.
- `docs/CONTENT_NOTES.md`: content boundaries and reference choices.

Publication commands for Profile and GitHub Pages are in [`docs/PUBLISH.md`](docs/PUBLISH.md). This repository should be named **nnnn251111.github.io**, with Pages serving the root of main. `.nojekyll` prevents unnecessary Jekyll processing.

The confirmed public identity is Niu Tao with email 18896938258@163.com. Other personal details remain omitted. Keep Chinese and English content, header, intro, metadata and Profile README in sync. Supplied footage is bundled as compressed web exports. Editable hero compositions are in `production/hero/`. New speculative results must stay in the Further experiments sections.

视频的剪辑来源、顺序与重导出见 [视频维护说明](docs/VIDEO_PRODUCTION_ZH.md)。

## Checks

```bash
python check_site.py
node tests_language.cjs
node tests_media.cjs
```

Static links, media contracts and video-mounting logic are tested; these checks do not substitute for real browser layout or actual video playback.
