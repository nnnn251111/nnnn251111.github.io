/* Empty media entries deliberately render no player or failed network request. */
(function () {
  "use strict";
  const script = document.currentScript;
  const base = new URL("../", script.src);
  function assetURL(value) {
    if (typeof value !== "string" || !value.trim()) return null;
    const url = new URL(value, base);
    if (url.origin !== base.origin && url.protocol !== "https:") return null;
    if (!["http:", "https:"].includes(url.protocol)) return null;
    return url.href;
  }
  function mountMedia(config, root = document) {
    for (const slot of root.querySelectorAll("[data-media]")) {
      const entry = config[slot.dataset.media];
      if (!entry || typeof entry !== "object") continue;
      const src = assetURL(entry.src);
      if (!src) continue;
      const video = document.createElement("video");
      video.controls = true;
      video.playsInline = true;
      video.preload = "metadata";
      video.setAttribute("aria-label", entry.caption || (document.documentElement?.lang === "en" ? "Project demonstration" : "项目演示"));
      const poster = assetURL(entry.poster);
      if (poster) video.poster = poster;
      const captions = assetURL(entry.captions);
      if (captions) {
        const track = document.createElement("track");
        track.kind = "captions";
        track.src = captions;
        track.srclang = "en";
        track.label = "English";
        video.append(track);
      }
      video.src = src;
      video.addEventListener("error", () => {
        if (slot.querySelector(".media-error")) return;
        const error = document.createElement("p");
        error.className = "media-error";
        error.textContent = document.documentElement?.lang === "en"
          ? "Video unavailable. Please try again later." : "视频暂不可用，请稍后重试。";
        error.setAttribute("role", "status");
        slot.append(error);
      });
      slot.replaceChildren(video);
      slot.dataset.state = "ready";
    }
  }
  fetch(new URL("assets/media.json", base))
    .then(response => { if (!response.ok) throw new Error("Media configuration unavailable"); return response.json(); })
    .then(config => mountMedia(config))
    .catch(() => { /* Static project descriptions and honest placeholders remain available. */ });
}());
