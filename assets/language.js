/* Apply the saved language before the page paints; navigation keeps the preference. */
(function () {
  "use strict";
  const root = document.documentElement;
  function setLanguage(language) {
    language = language === "en" ? "en" : "zh-CN";
    root.lang = language;
    try { localStorage.setItem("portfolio-language", language); } catch (_) { /* Storage may be disabled. */ }
    const suffix = language === "en" ? "en" : "zh";
    const title = document.querySelector("title");
    if (title) document.title = title.getAttribute("data-title-" + suffix) || document.title;
    const description = document.querySelector('meta[name="description"]');
    if (description) description.content = description.getAttribute("data-description-" + suffix) || description.content;
    document.querySelectorAll("[data-set-language]").forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.setLanguage === language));
    });
  }
  let language = "zh-CN";
  try { language = localStorage.getItem("portfolio-language") || language; } catch (_) { /* Use Chinese by default. */ }
  root.lang = language === "en" ? "en" : "zh-CN";
  function initialize() {
    setLanguage(root.lang);
    document.querySelectorAll("[data-set-language]").forEach(button => {
      button.addEventListener("click", () => setLanguage(button.dataset.setLanguage));
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initialize);
  else initialize();
}());
