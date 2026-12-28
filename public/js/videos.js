(function () {
  "use strict";

  function hx() {
    return window.HabitatX;
  }

  function escapeHtml(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function youtubeId(video) {
    if (video.youtubeId) return video.youtubeId;
    var url = video.url || video.src || "";
    var match = url.match(/(?:youtu\.be\/|v=|embed\/)([A-Za-z0-9_-]{6,})/);
    return match ? match[1] : "";
  }

  function thumb(video) {
    if (video.thumbnail) return hx().path(video.thumbnail);
    var id = youtubeId(video);
    if (id) return "https://i.ytimg.com/vi/" + id + "/hqdefault.jpg";
    return "";
  }

  function playerMarkup(video) {
    var id = youtubeId(video);
    if (id) {
      return (
        '<iframe title="' +
        escapeHtml(video.title || "Video") +
        '" src="https://www.youtube-nocookie.com/embed/' +
        encodeURIComponent(id) +
        '?rel=0&modestbranding=1" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>'
      );
    }
    if (video.src) {
      return (
        '<video controls playsinline preload="metadata" src="' +
        encodeURI(hx().path(video.src)) +
        '"' +
        (video.thumbnail ? ' poster="' + encodeURI(hx().path(video.thumbnail)) + '"' : "") +
        "></video>"
      );
    }
    return "";
  }

  function init() {
    var section = document.querySelector("[data-motion]");
    if (!section || !hx()) return;
    var player = section.querySelector("[data-motion-player]");
    var list = section.querySelector("[data-motion-list]");
    if (!player || !list) return;

    fetch(hx().path("content/videos.json"))
      .then(function (res) {
        if (!res.ok) throw new Error("No videos");
        return res.json();
      })
      .then(function (data) {
        var videos = (data && data.videos) || [];
        videos = videos.filter(function (video) {
          return youtubeId(video) || video.src;
        });
        if (!videos.length) {
          section.hidden = true;
          return;
        }
        section.hidden = false;
        var index = 0;

        function show(i) {
          index = i;
          player.innerHTML = playerMarkup(videos[index]);
          list.querySelectorAll(".motion__item").forEach(function (btn, n) {
            btn.setAttribute("aria-current", n === index ? "true" : "false");
          });
        }

        list.innerHTML = videos
          .map(function (video, i) {
            var src = thumb(video);
            var media = src
              ? '<img src="' + encodeURI(src) + '" alt="" loading="lazy">'
              : "";
            return (
              '<button class="motion__item" type="button" role="listitem" data-motion-index="' +
              i +
              '"><span class="motion__thumb media-hover">' +
              media +
              "</span><strong>" +
              escapeHtml(video.title || "Video " + (i + 1)) +
              "</strong></button>"
            );
          })
          .join("");

        list.addEventListener("click", function (e) {
          var btn = e.target.closest("[data-motion-index]");
          if (!btn) return;
          show(Number(btn.getAttribute("data-motion-index")));
        });

        show(0);
      })
      .catch(function () {
        section.hidden = true;
      });
  }

  document.addEventListener("habitatx:ready", init);
})();
