# Profile README 与 GitHub Pages 个人网站

2026-12-22：Profile 与 GitHub Pages 两个公开仓库已创建并推送。Pages 使用 main 分支根目录。下方首次创建命令保留作流程参考，不要在已有仓库重复执行；后续修改使用文末更新流程。现有四个项目源码仓库的可见性未修改。

| 内容 | 本机路径 | 目标仓库 |
| --- | --- | --- |
| GitHub Profile README | `/home/karthus_chen/nt/GIT/nnnn251111` | `nnnn251111/nnnn251111`，公开 |
| 个人网站 | `/home/karthus_chen/nt/GIT/nnnn251111.github.io` | `nnnn251111/nnnn251111.github.io` |

## 先看本机版本

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python3 -m http.server 8768 --bind 127.0.0.1
```

浏览器打开 http://127.0.0.1:8768/ 。`Ctrl+C` 停止服务。首页有五个项目，前三个为待补视频的位置，后两个媒体区域标注“未完待续 / To be continued”。每个项目有独立技术介绍页，首页也可展开关键技术说明。

在 Codex 中打开 `/home/karthus_chen/nt/GIT/nnnn251111/README.md` 即可审阅 Profile 文本与图。公开姓名为 Niu Tao，邮箱为 18896938258@163.com；身份、单位等其他个人信息按要求留空；没有编造论文、履历、机器人成功率或演示视频。

## 发布前检查

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python check_site.py
node tests_media.cjs
node --check assets/media.js

gh auth status --hostname github.com
gh api user --jq .login
git config --get user.name
git config --get user.email
```

应使用 `nnnn251111` 账号。尚未登录时使用 `gh auth login --hostname github.com --git-protocol https --web`。

2026-12-22 核对时，四个项目源码仓库仍为 **private**，因此普通访客无法访问这些 Code 链接。网站中的项目介绍可以独立阅读。是否公开源码由你另外决定，本轮没有自动修改；不要因为发布个人网站就批量公开项目或其历史。

## 发布 Profile README

以下命令会创建公开仓库并推送。若同名仓库已存在，先检查历史，再处理同步，不能直接 force push。

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111
git add .
git commit -m "Add robotics profile and technical project routes"
gh repo create nnnn251111/nnnn251111 --public --source=. --remote=origin --push \
  --description "Teleoperation, robot learning and manipulation in real and simulated environments."
```

Profile 显示规则见 [GitHub 官方说明](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)。

## 发布个人网站

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
git add .
git commit -m "Add robotics portfolio and detailed technical project pages"
gh repo create nnnn251111/nnnn251111.github.io --public --source=. --remote=origin --push \
  --description "Robotics portfolio: teleoperation, IL/VLA policies, perception and simulation."
```

创建成功后启用 Pages（只对尚未启用 Pages 的新仓库运行 POST）：

```bash
gh api --method POST repos/nnnn251111/nnnn251111.github.io/pages \
  -f 'source[branch]=main' -f 'source[path]=/'
```

若已启用，先读取 `gh api repos/nnnn251111/nnnn251111.github.io/pages`，核对现有配置。也可以到 GitHub 仓库 **Settings → Pages → Deploy from a branch → main / (root) → Save**。网站不需要 npm、构建流程或外部建站服务。

```bash
gh api repos/nnnn251111/nnnn251111.github.io/pages \
  --jq '{url:.html_url,status:.status,source:.source}'
```

发布后地址为 https://nnnn251111.github.io/ 。Pages 创建接口和权限要求见 [官方 API 文档](https://docs.github.com/en/rest/pages/pages#create-a-github-pages-site)，分支托管流程见 [Pages Quickstart](https://docs.github.com/en/pages/quickstart)。没有实际部署成功前，不把这个目标地址当作已上线页面。

## 后续加视频

编辑网站 `assets/media.json`，每条项目记录共享到首页和详情页：

```json
{
  "src": "assets/videos/r1arm-teleoperation.mp4",
  "poster": "assets/videos/r1arm-teleoperation.jpg",
  "caption": "R1Arm dual-arm teleoperation demonstration.",
  "captions": "assets/videos/r1arm-teleoperation.en.vtt"
}
```

在实际文件存在后填写。前三个项目对应 `teleoperation`、`policy-learning`、`qspi`；`lingbot` 和 `simulation` 继续留空。详见网站 `docs/MEDIA.md`。不要把占位路径填写到线上造成 404，也不要用离线推理可视化冒充真机视频。

## 后续更新

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python check_site.py
node tests_media.cjs
git add .
git commit -m "Update project content and demonstrations"
git push
```

Profile 图文有更新时，在另一个同名 Profile 仓库单独提交推送。修改技术路线 SVG 后同步对应 PNG（Profile 使用 PNG，网站使用 SVG），并保持两个仓库的项目状态一致。
