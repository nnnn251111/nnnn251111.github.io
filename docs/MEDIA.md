# Adding project videos

Edit `assets/media.json`; the same entry updates both the homepage and its project page. No HTML change or build is required. Empty `src` entries generate no player/request. GeoBridge/LingBot and SimFoundry/SIM-VLA-RUA show 未完待续 / To be continued until a source is provided.

Project keys:

| Key | Project | Planned media |
| --- | --- | --- |
| teleoperation | MotionBridge / R1Arm | Single/dual-arm teleoperation and data capture |
| policy-learning | PolicyFoundry (IL / VLA) | Pick-place, towels, visually confusing objects |
| qspi | QSπ | Target selection/tracking and robot execution; distinguish offline visualizations |
| lingbot | GeoBridge / LingBot | To be continued |
| simulation | SimFoundry / SIM-VLA-RUA | To be continued |

Example, once the actual files exist:

```json
{
  "src": "assets/videos/r1arm-teleoperation.mp4",
  "poster": "assets/videos/r1arm-teleoperation.jpg",
  "caption": "R1Arm dual-arm teleoperation demonstration.",
  "captions": "assets/videos/r1arm-teleoperation.en.vtt"
}
```

Use H.264/AAC MP4 with a browser-compatible pixel format and fast-start metadata, or WebM supported by the target browsers. Keep normal speed and any editing/acceleration disclosed in the caption. Add WebVTT captions if the video contains meaningful speech/audio. Playback is user-controlled with native controls, no forced autoplay.

Use local paths relative to the site root or an HTTPS URL serving an actual video file with byte-range access. A YouTube watch-page URL is not an MP4 source. Large videos should be hosted externally instead of growing the source repository; GitHub's normal file limits still apply. Test the actual source, seeking and mobile playback after adding it.

Three first-project slots are reserved but no demonstration media has been copied from local experiments without your selection. The two later-project slots deliberately have no image or placeholder copy.
