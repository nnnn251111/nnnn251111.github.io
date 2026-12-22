# 个人主页源码：修改、预览与上传

这两个仓库都是完整源码。网站是 HTML、CSS、少量 JavaScript，不需要 npm、框架或构建服务。使用 VS Code 等编辑器直接修改即可。

| 内容 | 当前本机目录 | GitHub 仓库 |
| --- | --- | --- |
| GitHub Profile | `/home/karthus_chen/nt/GIT/nnnn251111` | https://github.com/nnnn251111/nnnn251111 |
| GitHub Pages 网站 | `/home/karthus_chen/nt/GIT/nnnn251111.github.io` | https://github.com/nnnn251111/nnnn251111.github.io |

线上地址：https://nnnn251111.github.io/ 。Profile 与网站独立，需要分别提交、推送。

## 1. 改什么，打开哪个文件

以下文件位置均相对于网站源码目录。

| 想修改的内容 | 文件 |
| --- | --- |
| 首页简介、五个项目卡片、项目顺序、整体路线 | `index.html` |
| MotionBridge 遥操作详情 | `projects/teleoperation.html` |
| PolicyFoundry IL／VLA 详情 | `projects/policy-learning.html` |
| QSπ 详情 | `projects/qspi.html` |
| GeoBridge／LingBot 详情 | `projects/lingbot.html` |
| SimFoundry／SIM-VLA-RUA 详情 | `projects/simulation.html` |
| 字体、颜色、间距、手机布局 | `assets/style.css` |
| 视频、封面、字幕路径 | `assets/media.json` |
| 视频加载逻辑 | `assets/media.js` |
| 语言选择、记住语言、页面标题切换 | `assets/language.js` |
| 六张框图的双语原稿 | `assets/diagrams/overview.svg` 等不带 `.zh`／`.en` 的 SVG |
| 导出单语框图、同步 Profile 图片 | `tools/export_diagrams.py` |
| GitHub Profile 的全部文字 | 另一仓库 `nnnn251111/README.md` |

同一项目在首页卡片、详情页、Profile README 各有一份介绍。修改项目名称、进展或结果时，检查这三处是否都需要同步。顶部导航和页脚是静态 HTML，每个页面各有一份。

## 2. 修改中英文文字

每个翻译各放在带 `lang` 的元素中，例如：

```html
<p>
  <span lang="zh-CN" class="zh">这里写中文介绍。</span>
  <span lang="en" class="en">Write the English description here.</span>
</p>
```

只改标签之间的文字即可，保留 `lang`、`id`、`href`、`data-media` 等属性。中文、英文按钮决定当前显示哪一份；默认中文，浏览器会记住选择并在进入详情页时沿用。关闭浏览器本地存储时仍可以切换，刷新后恢复默认语言。JavaScript 关闭时仍能阅读默认中文。

项目标题的翻译使用 `project-title-zh`／`project-title-en` 类，保留原类名。页面 `<title>` 中的 `data-title-zh` 与 `data-title-en` 决定浏览器标签页标题；`meta[name="description"]` 的 `data-description-zh`／`data-description-en` 是对应简介。`og:title`／`og:description`／`og:image` 用于链接分享预览，可按需要一起修改。

HTML 文字中的 `&` 写成 `&amp;`，`<` 写成 `&lt;`。不要直接删除闭合标签。Profile README 是 Markdown，按现有中英文段落编辑，不使用网站的语言切换脚本。

## 3. 修改技术框图

编辑 `assets/diagrams/overview.svg` 等六个原稿。每个节点原有四行：中文标题、英文标题、中文补充、英文补充。保留 `data-lang` 和 `data-single-y` 属性，前者标明语言，后者控制单语导出时的纵坐标。

例如只替换 `<text ...>这里的文字</text>` 的内容。`x`／`y` 调整位置，`font-size` 调整字号，`width` 调整框宽，`stroke-dasharray` 控制虚线。长文本需要留意是否超出方框。

改好原稿后执行：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python3 tools/export_diagrams.py
```

脚本生成网站用的 `.zh.svg`、`.en.svg` 和双语 PNG；当旁边存在 `nnnn251111/assets/diagrams` 目录时，还会同步 Profile 的双语 SVG、PNG。不要只改 `.zh.svg`／`.en.svg`，否则下次导出会覆盖。

导出使用本机已安装的 ImageMagick `convert` 与 Noto CJK 字体；这两个工具仅用于编辑时导图，网站访问者不需要安装。换电脑后若缺少工具，可在 Ubuntu 安装 `imagemagick` 与 `fonts-noto-cjk`。当前脚本使用字体路径 `/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`，其他系统需调整。

## 4. 加视频

先将真实视频放入网站 `assets/videos/`，再修改 `assets/media.json` 对应项目，例如：

```json
"teleoperation": {
  "src": "assets/videos/teleoperation.mp4",
  "poster": "assets/videos/teleoperation.jpg",
  "caption": "R1Arm teleoperation demonstration",
  "captions": ""
}
```

只替换现有同名条目，整个文件必须保持合法 JSON，条目之间保留逗号。`poster` 和 `captions` 可留空；`captions` 如填写应指向 WebVTT 字幕。相同配置同时用于首页和详情页，不需要改 HTML。较大的视频可使用可靠的 HTTPS 视频直链；普通 YouTube／Bilibili 页面链接不是 MP4 直链，不能直接填进 `src`。

`lingbot`、`simulation` 的 `src` 留空时显示“未完待续”或“To be continued”；填入可用视频后会替换为播放器。不要填写尚不存在的文件。视频较大时不要直接反复提交到 Git，先压缩或使用外部视频托管；数据集、权重和训练日志不放在主页仓库。

## 5. 在本机预览

终端 A 启动：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python3 -m http.server 8768 --bind 127.0.0.1
```

浏览器打开 http://127.0.0.1:8768/ 。修改后刷新；需要时强制刷新以避开缓存。检查中文、English、手机窄屏、所有详情页及真实视频。结束后在终端 A 按 `Ctrl+C`。不要仅双击 HTML 文件预览，视频配置使用 fetch，需要 HTTP 服务。

## 6. 检查并推送修改

开始新一轮编辑之前，先在对应仓库执行 `git status`；工作区干净时可运行 `git pull --ff-only` 获取线上更新。不要在已有未保存修改时盲目覆盖或 reset。

修改完成后，在终端 B 检查网站：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python3 check_site.py
node tests_language.cjs
node tests_media.cjs
git diff --check
git status --short
git diff
```

当前检查要求未提供视频时五条 `src` 为空。正式加入真实视频时，需同时调整 `check_site.py` 的 `test_honest_media_slots`，让已提供视频的项目检查真实路径，其余项目继续检查空占位。不要为了通过测试把视频配置删掉；真实视频播放仍须在浏览器确认。

确认改动无误后推送网站：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
git add index.html projects assets docs tools README.md check_site.py tests_language.cjs tests_media.cjs
git diff --cached --stat
git commit -m "Update portfolio content"
git push origin main
```

如果 Profile 文字或图也改了，另行推送：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111
git diff --check
git add README.md assets docs
git diff --cached --stat
git commit -m "Update profile projects"
git push origin main
```

没有改动时出现 `nothing to commit` 属正常情况。上传遇到远端更新冲突时先保存本地工作并查看差异，不要使用 `git push --force`。已创建远端仓库，不再运行 `gh repo create` 或重新 `git init`。

## 7. 确认上线

网站推送后 GitHub Pages 自动构建，不需要手动上传 HTML 到服务器：

```bash
gh api repos/nnnn251111/nnnn251111.github.io/pages/builds/latest \
  --jq '{status:.status,commit:.commit,error:.error}'
```

`built` 表示构建完成，然后打开 https://nnnn251111.github.io/ 检查。构建过程中旧页面可能仍显示，必要时稍后刷新。Profile 则打开 https://github.com/nnnn251111 检查 README。

## 8. 换电脑时取回源码

使用新目录克隆，不能在已存在的源码目录里重复克隆：

```bash
mkdir -p ~/robotics-portfolio
cd ~/robotics-portfolio
git clone https://github.com/nnnn251111/nnnn251111.git
git clone https://github.com/nnnn251111/nnnn251111.github.io.git
```

两目录并列保留，框图同步脚本即可找到 Profile。只阅读或本机预览无需 GitHub 登录；推送需要自己账号的写权限。已安装 GitHub CLI 时可以用 `gh auth login` 登录并按提示配置 Git 身份。
