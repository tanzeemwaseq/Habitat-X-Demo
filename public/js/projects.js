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

  function coverMarkup(project) {
    var src = hx().path(project.cover);
    var size = project.category === "architecture" ? 'width="900" height="1200"' : 'width="1600" height="1000"';
    return (
      '<div class="' +
      frameClass(project.category) +
      '">' +
      '<img src="' +
      src +
      '" alt="" loading="lazy" ' +
      size +
      ">" +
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
    var host = document.querySelector("[data-featured-projects]");
    if (!host) return;
    var list = hx()
      .getState()
      .projects.filter(function (p) {
        return p.featured;
      })
      .slice(0, 8);
    renderGrid(host, list);
  }

  function categoryPage() {
    var host = document.querySelector("[data-project-list]");
    if (!host) return;
    var category = host.getAttribute("data-project-list");
    host.classList.toggle("project-grid--portrait", category === "architecture");
    host.classList.toggle("project-grid--landscape", category !== "architecture");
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
        var stack = root.querySelector("[data-gallery-stack]");
        var size =
          category === "architecture" ? 'width="1200" height="1600"' : 'width="1600" height="1000"';
        if (stack) {
          stack.innerHTML = gallery
            .map(function (src, i) {
              return (
                '<div class="' +
                frameClass(category) +
                '"><img src="' +
                asset(src) +
                '" alt="' +
                project.name +
                (i ? " " + (i + 1) : "") +
                '" loading="' +
                (i ? "lazy" : "eager") +
                '" ' +
                size +
                "></div>"
              );
            })
            .join("");
        }
        var aside = root.querySelector("[data-project-panel]");
        if (aside) {
          aside.classList.remove("is-in");
          void aside.offsetWidth;
          aside.classList.add("is-in");
        }

        var others = hx()
          .getState()
          .projects.filter(function (p) {
            return p.category === category && p.slug !== slug;
          });
        var next = root.querySelector("[data-next-project]");
        if (next && others[0]) {
          next.hidden = false;
          next.href = hx().path("projects/" + others[0].category + "/" + others[0].slug + "/index.html");
          next.textContent = others[0].name;
        } else if (next) {
          next.hidden = true;
        }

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
  });
})();
