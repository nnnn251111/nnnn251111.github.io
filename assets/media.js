/* Project playlists use supplied footage; empty projects keep their static placeholder. */
(function () {
  "use strict";
  const base = new URL("../", document.currentScript.src);
  function assetURL(value) {
    if (typeof value !== "string" || !value.trim()) return null;
    try {
      const url = new URL(value, base);
      if (!["http:", "https:"].includes(url.protocol)) return null;
      if (url.origin !== base.origin && url.protocol !== "https:") return null;
      return url.href;
    } catch (_) { return null; }
  }
  function element(tag, className) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    return node;
  }
  function translated(node, text) {
    for (const [language, value] of [["zh-CN", text.zh], ["en", text.en]]) {
      const span = element("span"); span.lang = language; span.textContent = value; node.append(span);
    }
    return node;
  }
  function mountGallery(slot, entry) {
    const clips = (entry.clips || (entry.src ? [{...entry, title:{zh:entry.caption || "项目演示",en:entry.caption || "Project demonstration"}}] : []))
      .filter(clip => assetURL(clip.src));
    if (!clips.length) return;
    const video = element("video");
    video.controls = true; video.playsInline = true; video.muted = true; video.preload = "none";
    const screen = element("div", "gallery-screen"); screen.append(video);
    const caption = element("p", "gallery-caption");
    const options = element("div", "gallery-options"); options.setAttribute("role", "group"); options.setAttribute("aria-label", "Video selection");
    const note = element("div", "gallery-note");
    const buttons = clips.map((clip, index) => {
      const button = translated(element("button"), clip.title);
      button.type = "button";
      button.addEventListener("click", () => select(index, true));
      options.append(button); return button;
    });
    let active = 0;
    function select(index, play) {
      active = index;
      const clip = clips[index];
      video.pause(); video.src = assetURL(clip.src); video.poster = assetURL(clip.poster) || "";
      video.setAttribute("aria-label", clip.title.en);
      video.replaceChildren();
      const captions = assetURL(clip.captions);
      if (captions) {
        const track = element("track"); track.kind = "captions"; track.src = captions;
        track.srclang = clip.captionsLanguage || "en"; track.label = track.srclang;
        video.append(track);
      }
      caption.replaceChildren(); translated(caption, clip.title);
      note.replaceChildren(); if (clip.note) translated(note, clip.note);
      buttons.forEach((button, i) => button.setAttribute("aria-pressed", String(i === index)));
      if (play) video.play().catch(() => { /* Native controls remain available if autoplay is blocked. */ });
    }
    video.addEventListener("ended", () => { if (active + 1 < clips.length) select(active + 1, true); });
    video.addEventListener("error", () => {
      note.replaceChildren(); translated(note, {zh:"视频暂不可用，请稍后重试。",en:"Video unavailable. Please try again later."});
    });
    slot.className = "media-gallery"; slot.dataset.state = "ready";
    slot.replaceChildren(screen, caption, options, note);
    if (entry.bridge) {
      const link = translated(element("a", "gallery-bridge"), entry.bridge.title);
      link.href = assetURL(entry.bridge.href); slot.append(link);
    }
    select(0, false);
  }
  function mountHero(hero) {
    const video = document.querySelector("[data-hero-video]");
    if (!video || !assetURL(hero.src)) return;
    video.src = assetURL(hero.src); video.poster = assetURL(hero.poster) || "";
    video.muted = true; video.loop = true; video.playsInline = true;
    const chapters = document.querySelectorAll("[data-hero-chapter]");
    const toggle = document.querySelector("[data-hero-toggle]");
    function state() {
      toggle.replaceChildren(); translated(toggle, video.paused ? {zh:"播放背景",en:"Play background"} : {zh:"暂停背景",en:"Pause background"});
      toggle.setAttribute("aria-pressed", String(!video.paused));
    }
    chapters.forEach((button, index) => button.addEventListener("click", () => {
      video.currentTime = hero.chapters[index].start;
      video.play().catch(state);
    }));
    video.addEventListener("timeupdate", () => {
      const index = hero.chapters.findLastIndex(chapter => chapter.start <= video.currentTime);
      chapters.forEach((button, i) => button.setAttribute("aria-pressed", String(i === index)));
    });
    video.addEventListener("play", state); video.addEventListener("pause", state);
    toggle.addEventListener("click", () => video.paused ? video.play().catch(state) : video.pause());
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
    if (!reduced.matches) video.play().catch(state);
    state();
    document.addEventListener("visibilitychange", () => { if (document.hidden) video.pause(); });
  }
  fetch(new URL("assets/media.json", base))
    .then(response => { if (!response.ok) throw new Error("Media configuration unavailable"); return response.json(); })
    .then(config => {
      for (const slot of document.querySelectorAll("[data-media]")) {
        if (config[slot.dataset.media]) mountGallery(slot, config[slot.dataset.media]);
      }
      if (config.hero) mountHero(config.hero);
    })
    .catch(() => { /* The static descriptions and placeholders remain readable offline. */ });
}());
