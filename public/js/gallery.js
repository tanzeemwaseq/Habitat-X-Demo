(function () {
  "use strict";

  document.addEventListener("keydown", function (e) {
    var thumbs = document.querySelector("[data-gallery-thumbs]");
    if (!thumbs || !thumbs.children.length) return;
    if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
    var current = thumbs.querySelector('[aria-current="true"]');
    var buttons = Array.prototype.slice.call(thumbs.children);
    var i = Math.max(0, buttons.indexOf(current));
    var next = e.key === "ArrowRight" ? i + 1 : i - 1;
    if (next < 0) next = buttons.length - 1;
    if (next >= buttons.length) next = 0;
    buttons[next].click();
    buttons[next].focus();
  });
})();
