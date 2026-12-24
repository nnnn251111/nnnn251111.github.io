# Project video playlists

Video editing, source attribution, exact order, re-render commands and publishing instructions are documented in [中文视频维护说明](VIDEO_PRODUCTION_ZH.md).

`assets/media.json` holds `hero`, four `clips` playlists and an empty simulation entry. Each clip has `src`, `poster`, a translated `title`, and optionally translated `note`, WebVTT `captions` and `captionsLanguage`. The homepage and project details share each playlist.

Project videos load on demand and use native controls. Clicking a selector plays that item; ending advances to the next item and stops at the final item. Background autoplay is muted and respects reduced motion. Empty projects keep their static placeholder. Only local project assets or HTTPS media URLs are accepted.

Do not substitute a YouTube/Bilibili webpage for a direct MP4 URL. Keep raw footage, model weights and datasets out of the website repository. The shipped exports preserve source playback speed; only measured black tails were removed. Captions burned into the supplied QSπ and LingBot footage retain their original language when the webpage switches language.
