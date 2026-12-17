(function () {
  "use strict";

  function init() {
    var root = document.querySelector("[data-hero]");
    if (!root) return;

    var slides = Array.prototype.slice.call(root.querySelectorAll(".hero__slide"));
    var dotsWrap = root.querySelector("[data-hero-dots]");
    var prev = root.querySelector("[data-hero-prev]");
    var next = root.querySelector("[data-hero-next]");
    var pauseBtn = root.querySelector("[data-hero-pause]");
    var index = 0;
    var playing = true;
    var timer = null;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var startX = 0;

    if (reduce) playing = false;

    slides.forEach(function (_, i) {
      var dot = document.createElement("button");
      dot.type = "button";
      dot.className = "hero__dot";
      dot.setAttribute("aria-label", "Slide " + (i + 1));
      dot.addEventListener("click", function () {
        go(i, true);
      });
      dotsWrap.appendChild(dot);
    });

    var dots = Array.prototype.slice.call(dotsWrap.querySelectorAll(".hero__dot"));

    function go(i, user) {
      index = (i + slides.length) % slides.length;
      slides.forEach(function (slide, n) {
        slide.classList.toggle("is-active", n === index);
        slide.setAttribute("aria-hidden", n === index ? "false" : "true");
      });
      dots.forEach(function (dot, n) {
        dot.setAttribute("aria-current", n === index ? "true" : "false");
      });
      if (user) restart();
    }

    function tick() {
      go(index + 1, false);
    }

    function stop() {
      if (timer) {
        clearInterval(timer);
        timer = null;
      }
    }

    function restart() {
      stop();
      if (playing && !reduce) timer = setInterval(tick, 7000);
    }

    function setPlaying(on) {
      playing = on && !reduce;
      if (pauseBtn) {
        pauseBtn.setAttribute("aria-pressed", playing ? "false" : "true");
        pauseBtn.textContent = playing ? "❚❚" : "▶";
        var key = playing ? "home.pause" : "home.play";
        pauseBtn.setAttribute("aria-label", window.HabitatX ? window.HabitatX.t(key) : key);
      }
      restart();
    }

    prev.addEventListener("click", function () {
      go(index - 1, true);
    });
    next.addEventListener("click", function () {
      go(index + 1, true);
    });
    if (pauseBtn) {
      pauseBtn.addEventListener("click", function () {
        setPlaying(!playing);
      });
    }

    root.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") go(index - 1, true);
      if (e.key === "ArrowRight") go(index + 1, true);
    });

    root.addEventListener(
      "touchstart",
      function (e) {
        startX = e.changedTouches[0].clientX;
      },
      { passive: true }
    );
    root.addEventListener(
      "touchend",
      function (e) {
        var dx = e.changedTouches[0].clientX - startX;
        if (Math.abs(dx) > 40) go(index + (dx < 0 ? 1 : -1), true);
      },
      { passive: true }
    );

    document.addEventListener("habitatx:lang", function () {
      setPlaying(playing);
    });

    go(0, false);
    setPlaying(!reduce);
  }

  document.addEventListener("habitatx:ready", init);
})();
