# 演示视频：剪辑来源、网页顺序与重新导出

本轮使用用户提供的 20 个 MP4：`/home/karthus_chen/nt/ys视频/1` 至 `4` 中的 15 个素材，以及 QSπ `v3_complete` 中的 5 个 episode，原始素材未修改。网站交付 13 条项目视频与 1 条首页背景视频，音轨移除以用于网页展示，没有生成音乐、语音或机器人动作。

## 两套技能各自承担的工作

- [Hyperframes](https://github.com/heygen-com/hyperframes)：按其技能合同建立可编辑 HTML 时间线，制作 1920×1080、30 fps、32 秒的首页多画面背景。已运行 doctor、check、snapshot、preview 和实际 render，CLI 为 0.10.68。之后压缩成 1280×720 网页版。编辑工程位于 `production/hero/`。
- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) 的 `video-edit`／`ffmpeg` 技能：本机转码、保持比例、顺序拼接、边界淡入淡出、H.264/yuv420p 与 faststart 导出。对应可重跑脚本为 `tools/render_project_media.py`。

完整渲染与解码检查不代表对机器人算法成功率的评估。QSπ 五例本身是已记录观测上的感知／策略推理可视化；LingBot 深度展示保留“深度未进入 VLA”的原始语义。

## 项目播放器顺序

| 部分 | 网页中的播放顺序 |
| --- | --- |
| 遥操作 | 单臂遥操 → 双臂遥操 |
| IL／VLA | 叠毛巾 → 插试管尝试 → 长时序倒茶任务尝试 → 基础策略 → π0.5 + RTC → base 失败 1+2 → RTC 失败 |
| QSπ | 终态锚定教师与逆向 episode 标签方案 → episode_099 → 100 → 114 → 125 → 160 合集 |
| LingBot | 真机执行、同步深度展示两个独立选项；已移除深度初探视频 |
| SIM-VLA-RUA | 保持未完待续 |

每个项目默认显示第一条的封面，点击标题或原生播放控件后播放；播放完自动进入下一条，到最后一条停止。首页和详情页共享 `assets/media.json`。竖屏素材使用 contain 保留完整视野；不同尺寸合并时加留边，不裁掉任务对象。

多段合并在片段边界使用约 0.15 秒淡入／淡出，保留原始速度和有效帧。两处纯黑尾已通过 blackdetect 核对并去掉：`PI05_RTC_2.mp4` 在约 26.8667 秒后，`PI05_RTC_失败情况1.mp4` 在约 11.2667 秒后。没有剪掉有效失败过程。逐段来源、拼接起点和时长见 `production/edit_manifest.json`。

## 核心技术的直观命名

首页卡片和详情页用“核心技术”标签直接呈现具体方法，Profile README 同步这些名称。QSπ 的路线图新增显式离线支路：终态锚定教师 → 逆向 episode 标签 → 离线 LoRA 微调候选 ID 选择器，再进入因果部署路线。不要把离线教师的未来信息当成在线输入。

## 首页背景

首页背景为一个 32 秒 MP4，四个章节分别从 0、8、16、24 秒开始。章节内为并排／分区短片组合，在同一播放时间线上呈现；这些是展示片段，不是同次实验的同步传感器记录。

默认静音自动循环，支持章节选择与暂停。浏览器禁止自动播放时保留封面和播放按钮；系统启用“减少动态效果”时不自动播放。后台标签页会暂停背景。各章节标题与项目视频标题随中文／English 选择切换。

## 修改播放顺序、标题或视频

编辑 `assets/media.json`，每个项目的 `clips` 数组顺序就是网页顺序。例如：

```json
"qspi": {
  "clips": [
    {
      "src": "assets/videos/qspi-method.mp4",
      "poster": "assets/posters/qspi-method.jpg",
      "title": {"zh": "终态锚定教师与逆向 episode 标签", "en": "Terminal-state anchored teachers & reverse-episode labels"}
    },
    {
      "src": "assets/videos/qspi-examples.mp4",
      "poster": "assets/posters/qspi-examples.jpg",
      "title": {"zh": "五个示例合集", "en": "Five-example montage"}
    }
  ]
}
```

`note` 可使用同样的 `{ "zh": "...", "en": "..." }` 格式。字幕可放 `captions` WebVTT 路径及 `captionsLanguage`。`hero.chapters` 的开始时间与背景视频剪辑保持一致；增删章节时同步 `index.html` 的 `data-hero-chapter` 按钮。项目间的引导链接在 `bridge` 中。

替换已存在的 MP4 后还要更新对应封面。原始长视频、数据集与模型权重不应直接加入主页仓库；这里只提交网页压缩导出。

## 重新导出项目视频

在原始素材文件名不变时运行：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python3 tools/render_project_media.py /home/karthus_chen/nt/ys视频
```

脚本的 `JOBS` 列出分组和顺序，`TRIMS` 仅列出已核对的黑尾裁切。中间文件位于被 Git 忽略的 `production/normalized/`，已有文件会复用；换源素材或改转码参数时，应先移走对应中间文件再重跑。重新核对后再将新的清单与压缩视频提交。

## 重新渲染背景

`production/hero/` 包含四个 HTML 场景、10 个短片资产、时间窗记录和可编辑源文件。修改各场景视频的 `data-start`／`data-duration`、位置及尺寸即可调整组合。不要裁掉记录中的身份／证据标签。

人工终端可使用锁定版本：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io/production/hero
npx hyperframes@0.10.68 preview
# 另一个终端渲染
npx hyperframes@0.10.68 render --quality delivery --workers 4 -o /tmp/hero-master.mp4
```

AI agent 继续工作时应读取上游技能，使用其 `plugin-cli.mjs` 入口。网页背景需要再压缩：

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
ffmpeg -y -i /tmp/hero-master.mp4 -vf scale=1280:720 -an \
  -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -movflags +faststart \
  assets/videos/hero-loop.mp4
```

## 检查和上传

```bash
cd /home/karthus_chen/nt/GIT/nnnn251111.github.io
python3 check_site.py
node tests_media.cjs
node tests_language.cjs
python3 tools/verify_media.py
git diff --check
git status --short
# 确认文件列表后
git add assets index.html projects production tools docs check_site.py tests_media.cjs README.md .gitignore
git commit -m "Update robotics demos"
git push origin main
```

完整的通用维护流程仍见 `docs/EDITING_GUIDE_ZH.md`。当前 `verify_media.py` 会检查 14 条交付视频；将来增删最终视频时相应调整数量检查。

QSπ 五例默认源目录为 `/home/karthus_chen/nt/QSpi/outputs/showcase_20261221/v3_complete`，可通过重导出脚本的第二个位置参数覆盖。清单中的 `qspi-showcase/` 对应该目录。
