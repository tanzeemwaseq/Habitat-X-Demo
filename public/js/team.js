(function () {
  "use strict";

  var PHOTO_DIR = "content/team/team photos/";
  var PHOTOS = [
    "Waseque Shakil.png",
    "Nafisa Tasnim.png",
    "Shamimul Hasan Anindya.png",
    "Tohfa Jahan.png",
    "Abu Nosor Siraj.png",
    "Asha Habiba.png",
    "Farzana Arthi.png",
    "Utpal Kumar Dey.png",
    "Image Tanzeem.jpg",
  ];
  var FOUNDERS = ["Waseque Shakil", "Nafisa Tasnim"];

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

  function isFounder(member) {
    var name = member && member.name ? member.name : "";
    return FOUNDERS.some(function (key) {
      return name.indexOf(key) !== -1;
    });
  }

  function photoFor(member) {
    var name = (member && member.name ? member.name : "")
      .toLowerCase()
      .replace(/^ar\.\s*|^engr\.\s*/i, "");
    for (var i = 0; i < PHOTOS.length; i++) {
      var key = PHOTOS[i]
        .replace(/\.(png|jpe?g|webp)$/i, "")
        .replace(/^image\s+/i, "")
        .toLowerCase();
      if (name.indexOf(key) !== -1) {
        return hx().path(PHOTO_DIR + PHOTOS[i]);
      }
    }
    return "";
  }

  function initials(name) {
    return String(name || "")
      .replace(/^Ar\.\s*|^Engr\.\s*/i, "")
      .split(/\s+/)
      .filter(Boolean)
      .slice(0, 2)
      .map(function (part) {
        return part.charAt(0);
      })
      .join("")
      .toUpperCase();
  }

  function listMarkup(items) {
    if (!items || !items.length) return "";
    return (
      "<ul>" +
      items
        .map(function (item) {
          return "<li>" + escapeHtml(item) + "</li>";
        })
        .join("") +
      "</ul>"
    );
  }

  function card(member) {
    var name = member.name || "";
    var src = photoFor(member);
    var media = src
      ? '<img src="' +
        encodeURI(src) +
        '" alt="' +
        escapeHtml(name) +
        '" width="800" height="800" loading="lazy">'
      : '<div class="team-ph" aria-hidden="true">' + escapeHtml(initials(name) || "—") + "</div>";
    var extra = member.additionalRole
      ? '<p class="team-card__extra">' + escapeHtml(member.additionalRole) + "</p>"
      : "";
    var role = member.position ? '<p class="team-card__role">' + escapeHtml(member.position) + "</p>" : "";
    var quals = listMarkup(member.qualifications);
    var creds = listMarkup(member.credentials);

    return (
      '<article class="team-card">' +
      '<div class="frame frame--square media-hover">' +
      media +
      "</div>" +
      '<div class="team-card__body">' +
      (name ? "<h3>" + escapeHtml(name) + "</h3>" : "") +
      role +
      extra +
      quals +
      creds +
      "</div></article>"
    );
  }

  function render() {
    var root = document.querySelector("[data-team]");
    if (!root || !hx()) return;

    fetch(hx().path("content/team/team.json"))
      .then(function (res) {
        if (!res.ok) throw new Error("Failed to load team");
        return res.json();
      })
      .then(function (data) {
        var members = Array.isArray(data) ? data : data.members || [];
        var founders = members.filter(isFounder);
        var studio = members.filter(function (member) {
          return !isFounder(member);
        });
        var foundersHost = root.querySelector("[data-team-founders]");
        var studioHost = root.querySelector("[data-team-studio]");
        if (foundersHost) {
          foundersHost.innerHTML = founders.map(card).join("");
          foundersHost.closest(".team-section").hidden = !founders.length;
        }
        if (studioHost) {
          studioHost.innerHTML = studio.map(card).join("");
          studioHost.closest(".team-section").hidden = !studio.length;
        }
      })
      .catch(function (err) {
        console.error(err);
      });
  }

  document.addEventListener("habitatx:ready", render);
})();
