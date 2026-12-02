(function () {
  "use strict";

  var darkQuery = window.matchMedia("(prefers-color-scheme: dark)");
  var motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

  function listen(query, handler) {
    if (typeof query.addEventListener === "function") {
      query.addEventListener("change", handler);
    } else if (typeof query.addListener === "function") {
      query.addListener(handler);
    }
  }

  function syncDocumentState() {
    document.documentElement.dataset.theme = darkQuery.matches ? "dark" : "light";
    document.documentElement.dataset.motion = motionQuery.matches ? "reduce" : "full";
  }

  syncDocumentState();
  listen(darkQuery, syncDocumentState);
  listen(motionQuery, syncDocumentState);
})();
