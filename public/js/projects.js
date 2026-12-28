(function () {
  "use strict";

  function hx() {
    return window.HabitatX;
  }

  function categoryLabel(cat) {
    if (cat === "architecture") return hx().t("projects.architecture");
    if (cat === "interior") return hx().t("projects.interior");
    if (cat === "landscape") return hx().t("projects.landscape");
    return cat;
  }

  function frameClass(category) {
    return category === "architecture" ? "frame frame--portrait" : "frame frame--landscape";
  }

  function cardFrameClass() {
    return "frame frame--square media-hover";
  }

  function coverMarkup(project) {
    var src = hx().path(project.cover);
    return (
      '<div class="' +
      cardFrameClass() +
      '">' +
      '<img src="' +
      src +
      '" alt="" loading="lazy" width="640" height="640">' +
      "</div>"
    );
  }

  function card(project) {
    var href = hx().path("projects/" + project.category + "/" + project.slug + "/index.html");
    return (
      '<a class="project-card" href="' +
      href +
      '">' +
      coverMarkup(project) +
      '<div class="project-card__meta"><h3>' +
      project.name +
      "</h3><p>" +
      categoryLabel(project.category) +
      "</p></div></a>"
    );
  }

  function renderGrid(host, list) {
    if (!list.length) {
      host.innerHTML = "<p>" + hx().t("projects.empty") + "</p>";
      return;
    }
    host.innerHTML = list.map(card).join("");
  }

  function featured() {
    var groups = document.querySelectorAll("[data-featured-group]");
    if (!groups.length) {
      var host = document.querySelector("[data-featured-projects]");
      if (!host) return;
      var list = hx()
        .getState()
        .projects.filter(function (p) {
          return p.featured;
        })
        .slice(0, 8);
      renderGrid(host, list);
      return;
    }
    var featuredList = hx()
      .getState()
      .projects.filter(function (p) {
        return p.featured;
      });
    groups.forEach(function (group) {
      var cat = group.getAttribute("data-featured-group");
      var list = featuredList.filter(function (p) {
        return p.category === cat;
      });
      var wrap = group.closest(".featured-group");
      if (wrap) wrap.hidden = !list.length;
      renderGrid(group, list);
    });
  }

  function categoryPage() {
    var host = document.querySelector("[data-project-list]");
    if (!host) return;
    var category = host.getAttribute("data-project-list");
    var filter = "all";
    var all = hx()
      .getState()
      .projects.filter(function (p) {
        return p.category === category;
      });

    function apply() {
      var list =
        filter === "all"
          ? all
          : all.filter(function (p) {
              return p.type === filter;
            });
      renderGrid(host, list);
    }

    var filters = document.querySelector("[data-filters]");
    if (filters) {
      filters.addEventListener("click", function (e) {
        var btn = e.target.closest("[data-filter]");
        if (!btn) return;
        filter = btn.getAttribute("data-filter");
        filters.querySelectorAll("[data-filter]").forEach(function (el) {
          el.setAttribute("aria-pressed", el === btn ? "true" : "false");
        });
        apply();
      });
    }

    apply();
    document.addEventListener("habitatx:lang", apply);
  }

  function hub() {
    var host = document.querySelector("[data-project-hub]");
    if (!host) return;
    var projects = hx().getState().projects;
    ["architecture", "interior", "landscape"].forEach(function (cat) {
      var first = projects.find(function (p) {
        return p.category === cat;
      });
      var img = host.querySelector('[data-hub-cover="' + cat + '"]');
      if (img && first) img.src = hx().path(first.cover);
    });
  }

  function bindProjectGallery(root, gallery, asset, name) {
    var hero = root.querySelector(".project-hero");
    var main = root.querySelector("[data-gallery-main]");
    var blur = root.querySelector("[data-gallery-blur]");
    var thumbs = root.querySelector("[data-gallery-thumbs]");
    var prev = root.querySelector("[data-gallery-prev]");
    var next = root.querySelector("[data-gallery-next]");
    if (!main || !thumbs || !hero) return;

    var index = 0;
    var many = gallery.length > 1;
    var startX = 0;
    var startY = 0;

    function applyFit() {
      if (!main.naturalWidth) return;
      var imageRatio = main.naturalWidth / main.naturalHeight;
      hero.classList.toggle("is-tall", imageRatio <= 1.15);
    }

    function show(i) {
      index = (i + gallery.length) % gallery.length;
      var src = asset(gallery[index]);
      main.src = src;
      main.alt = name + (index ? " " + (index + 1) : "");
      if (blur) blur.src = src;
      thumbs.querySelectorAll("button").forEach(function (btn, n) {
        btn.setAttribute("aria-current", n === index ? "true" : "false");
      });
      var active = thumbs.querySelector('[aria-current="true"]');
      if (active) {
        // Scroll the strip only; scrollIntoView would also move the page.
        thumbs.scrollTo({
          left: active.offsetLeft - (thumbs.clientWidth - active.offsetWidth) / 2,
          behavior: "smooth",
        });
      }
      if (main.complete) applyFit();
    }

    main.addEventListener("load", applyFit);
    window.addEventListener("resize", applyFit);
    if (main.complete) applyFit();

    thumbs.innerHTML = gallery
      .map(function (src, i) {
        return (
          '<button type="button" aria-label="' +
          (i + 1) +
          '"><img src="' +
          asset(src) +
          '" alt="" loading="lazy" width="160" height="160"></button>'
        );
      })
      .join("");

    thumbs.addEventListener("click", function (e) {
      var btn = e.target.closest("button");
      if (!btn || !thumbs.contains(btn)) return;
      var buttons = Array.prototype.slice.call(thumbs.children);
      show(buttons.indexOf(btn));
    });

    if (prev) {
      prev.hidden = !many;
      prev.addEventListener("click", function () {
        show(index - 1);
      });
    }
    if (next) {
      next.hidden = !many;
      next.addEventListener("click", function () {
        show(index + 1);
      });
    }

    hero.addEventListener(
      "touchstart",
      function (e) {
        if (e.target.closest("[data-project-panel]")) return;
        startX = e.changedTouches[0].clientX;
        startY = e.changedTouches[0].clientY;
      },
      { passive: true }
    );
    hero.addEventListener(
      "touchend",
      function (e) {
        if (!many || e.target.closest("[data-project-panel]")) return;
        var dx = e.changedTouches[0].clientX - startX;
        var dy = e.changedTouches[0].clientY - startY;
        if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) {
          show(index + (dx < 0 ? 1 : -1));
        }
      },
      { passive: true }
    );

    document.addEventListener("keydown", function (e) {
      if (!many) return;
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
      if (e.target && (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA" || e.target.isContentEditable)) {
        return;
      }
      e.preventDefault();
      show(index + (e.key === "ArrowRight" ? 1 : -1));
    });

    show(0);
  }

  function detail() {
    var root = document.querySelector("[data-project-detail]");
    if (!root) return;
    var category = document.body.getAttribute("data-category");
    var slug = document.body.getAttribute("data-slug");
    var url = hx().path("content/projects/" + category + "/" + slug + "/project.json");

    fetch(url)
      .then(function (res) {
        if (!res.ok) throw new Error("Missing project");
        return res.json();
      })
      .then(function (project) {
        document.title = project.name + " — HabitatX";
        root.querySelector("[data-project-name]").textContent = project.name;
        root.querySelector("[data-crumb-project]").textContent = project.name;
        var catLink = root.querySelector("[data-crumb-category]");
        if (catLink) {
          catLink.setAttribute("data-i18n", "projects." + category);
          catLink.textContent = categoryLabel(category);
        }

        var lang = document.documentElement.lang === "bn" ? "bn" : "en";
        root.querySelector("[data-project-desc]").textContent = project.description[lang] || project.description.en;
        var lede = root.querySelector("[data-project-lede]");
        if (lede) {
          if (project.placeholder) {
            lede.hidden = false;
            lede.setAttribute("data-i18n", "projects.placeholder");
            lede.textContent = hx().t("projects.placeholder");
          } else {
            lede.hidden = true;
          }
        }
        var facts = root.querySelector("[data-project-facts]");
        if (facts && project.facts) {
          facts.textContent = project.facts[lang] || project.facts.en || "";
          facts.hidden = !facts.textContent;
        } else if (facts) facts.hidden = true;
        root.querySelector("[data-meta-location]").textContent =
          lang === "bn" && project.locationBn ? project.locationBn : project.location;
        var yearRow = root.querySelector("[data-year-row]");
        var yearEl = root.querySelector("[data-meta-year]");
        if (project.year) {
          if (yearRow) yearRow.hidden = false;
          yearEl.textContent = project.year;
        } else if (yearRow) {
          yearRow.hidden = true;
        } else {
          yearEl.textContent = "—";
        }
        root.querySelector("[data-meta-status]").textContent = hx().t("status." + project.status);
        root.querySelector("[data-meta-scope]").textContent = project.scope[lang] || project.scope.en;
        root.querySelector("[data-meta-type]").textContent = hx().t("projects." + project.type) || project.type;

        function asset(file) {
          if (!file) return "";
          if (file.indexOf("content/") === 0) return hx().path(file);
          return hx().path("content/projects/" + category + "/" + slug + "/" + file);
        }
        var gallery = project.gallery && project.gallery.length ? project.gallery : [project.cover || "cover.svg"];
        bindProjectGallery(root, gallery, asset, project.name);

        hx().applyI18n(root);
      })
      .catch(function () {
        root.querySelector("[data-project-name]").textContent = "Project not found";
      });

    document.addEventListener("habitatx:lang", function () {
      detailReload();
    });

    function detailReload() {
      var lang = document.documentElement.lang === "bn" ? "bn" : "en";
      fetch(url)
        .then(function (res) {
          return res.json();
        })
        .then(function (project) {
          root.querySelector("[data-project-desc]").textContent = project.description[lang] || project.description.en;
          var facts = root.querySelector("[data-project-facts]");
          if (facts && project.facts) {
            facts.textContent = project.facts[lang] || project.facts.en || "";
            facts.hidden = !facts.textContent;
          }
          root.querySelector("[data-meta-location]").textContent =
            lang === "bn" && project.locationBn ? project.locationBn : project.location;
          root.querySelector("[data-meta-status]").textContent = hx().t("status." + project.status);
          root.querySelector("[data-meta-scope]").textContent = project.scope[lang] || project.scope.en;
        });
    }
  }

  document.addEventListener("habitatx:ready", function () {
    featured();
    categoryPage();
    hub();
    detail();
    document.addEventListener("habitatx:lang", featured);
  });
})();
