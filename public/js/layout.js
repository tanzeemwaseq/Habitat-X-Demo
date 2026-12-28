(function () {
  "use strict";

  var root = document.body.getAttribute("data-root") || "";
  var page = document.body.getAttribute("data-page") || "";
  var LANG_KEY = "habitatx-lang";

  var state = {
    lang: "en",
    site: null,
    dict: { en: {}, bn: {} },
    projects: [],
  };

  function path(rel) {
    return root + rel;
  }

  function getLang() {
    var stored = null;
    try {
      stored = localStorage.getItem(LANG_KEY);
    } catch (e) {
      stored = null;
    }
    if (stored === "bn" || stored === "en") return stored;
    return document.documentElement.lang === "bn" ? "bn" : "en";
  }

  function t(key) {
    var pack = state.dict[state.lang] || {};
    var fallback = state.dict.en || {};
    if (pack[key] != null) return pack[key];
    if (fallback[key] != null) return fallback[key];
    return key;
  }

  function applyI18n(scope) {
    var rootEl = scope || document;
    rootEl.querySelectorAll("[data-i18n]").forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      if (!key) return;
      if (el.hasAttribute("data-i18n-attr")) {
        el.setAttribute(el.getAttribute("data-i18n-attr"), t(key));
      } else {
        el.textContent = t(key);
      }
    });
    rootEl.querySelectorAll("[data-i18n-placeholder]").forEach(function (el) {
      el.setAttribute("placeholder", t(el.getAttribute("data-i18n-placeholder")));
    });
    rootEl.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      el.setAttribute("aria-label", t(el.getAttribute("data-i18n-aria")));
    });
  }

  function setLang(lang) {
    state.lang = lang === "bn" ? "bn" : "en";
    document.documentElement.lang = state.lang;
    document.documentElement.dir = "ltr";
    try {
      localStorage.setItem(LANG_KEY, state.lang);
    } catch (e) {}
    applyI18n(document);
    document.querySelectorAll(".lang button").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-lang") === state.lang ? "true" : "false");
    });
    document.dispatchEvent(new CustomEvent("habitatx:lang", { detail: { lang: state.lang } }));
  }

  function fetchJson(url) {
    return fetch(url).then(function (res) {
      if (!res.ok) throw new Error("Failed to load " + url);
      return res.json();
    });
  }

  function navItems() {
    return [
      { id: "home", href: path("index.html"), key: "nav.home" },
      { id: "projects", href: path("projects/index.html"), key: "nav.projects" },
      { id: "services", href: path("services.html"), key: "nav.services" },
      { id: "about", href: path("about.html"), key: "nav.about" },
      { id: "team", href: path("team.html"), key: "nav.team" },
      { id: "estimate", href: path("estimator.html"), key: "nav.estimate" },
      { id: "contact", href: path("contact.html"), key: "nav.contact" },
    ];
  }

  function isActive(id) {
    if (page === id) return true;
    if (id === "projects" && (page === "project" || page === "projects" || page === "architecture" || page === "interior" || page === "landscape")) {
      return true;
    }
    return false;
  }

  // The bar rests transparently at the top and scrolls away with the page. Once it
  // is out of view it is docked above the viewport, then slides in past 50vh.
  function bindHeaderScroll(host, panel) {
    var queued = false;

    function update() {
      queued = false;
      var y = window.scrollY;
      var open = panel.classList.contains("is-open");
      var docked = open || y > host.offsetHeight;
      if (docked && !host.classList.contains("is-docked")) {
        host.classList.add("is-docked");
        if (open) host.classList.add("is-revealed");
        void host.offsetHeight; // Park it before enabling the transition.
        host.classList.add("is-animated");
      } else if (!docked) {
        host.classList.remove("is-docked", "is-animated");
      }
      // Pages too short to scroll 50vh reveal the bar at their end instead.
      var end = document.documentElement.scrollHeight - window.innerHeight - 2;
      var threshold = Math.min(window.innerHeight / 2, end);
      host.classList.toggle("is-revealed", open || (docked && y >= threshold));
    }

    function queue() {
      if (queued) return;
      queued = true;
      window.requestAnimationFrame(update);
    }

    window.addEventListener("scroll", queue, { passive: true });
    window.addEventListener("resize", queue);
    update();
    return update;
  }

  function renderHeader() {
    var host = document.getElementById("site-header");
    if (!host) return;
    var links = navItems()
      .map(function (item) {
        var current = isActive(item.id) ? ' class="is-active" aria-current="page"' : "";
        return '<a href="' + item.href + '"' + current + ' data-i18n="' + item.key + '"></a>';
      })
      .join("");
    var mobile = navItems()
      .map(function (item) {
        var current = isActive(item.id) ? ' class="is-active" aria-current="page"' : "";
        return '<a href="' + item.href + '"' + current + ' data-i18n="' + item.key + '"></a>';
      })
      .join("");

    host.innerHTML =
      '<a class="skip-link" href="#main" data-i18n="nav.skip"></a>' +
      '<div class="wrap site-header__inner">' +
      '<a class="brand" href="' +
      path("index.html") +
      '"><img src="' +
      path("brand/svg/header/light-brown.svg") +
      '" alt="HabitatX" width="140" height="48"></a>' +
      '<nav class="nav" aria-label="Primary">' +
      links +
      "</nav>" +
      '<div class="header-tools">' +
      '<div class="lang" role="group" aria-label="Language">' +
      '<button type="button" data-lang="en" aria-pressed="true">EN</button>' +
      '<button type="button" data-lang="bn" aria-pressed="false">বাংলা</button>' +
      "</div>" +
      '<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" data-i18n-aria="nav.menu">' +
      "<span></span></button>" +
      "</div></div>" +
      '<nav class="nav-panel" id="mobile-nav" aria-label="Mobile">' +
      mobile +
      "</nav>";

    var toggle = host.querySelector(".menu-toggle");
    var panel = host.querySelector("#mobile-nav");
    var updateHeader = bindHeaderScroll(host, panel);

    function setMenu(open) {
      var key = open ? "nav.close" : "nav.menu";
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("data-i18n-aria", key);
      toggle.setAttribute("aria-label", t(key));
      panel.classList.toggle("is-open", open);
      updateHeader();
    }

    function menuOpen() {
      return panel.classList.contains("is-open");
    }

    toggle.addEventListener("click", function () {
      setMenu(!menuOpen());
    });
    document.addEventListener("click", function (e) {
      if (menuOpen() && !host.contains(e.target)) setMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape" || !menuOpen()) return;
      setMenu(false);
      toggle.focus();
    });
    window.matchMedia("(min-width: 768px)").addEventListener("change", function (e) {
      if (e.matches && menuOpen()) setMenu(false);
    });

    host.querySelectorAll(".lang button").forEach(function (btn) {
      btn.addEventListener("click", function () {
        setLang(btn.getAttribute("data-lang"));
      });
    });
  }

  function renderFooter() {
    var host = document.getElementById("site-footer");
    if (!host || !state.site) return;
    var site = state.site;
    var year = new Date().getFullYear();
    host.innerHTML =
      '<div class="wrap">' +
      '<div class="footer-grid">' +
      '<div class="footer-brand">' +
      '<img src="' +
      path("brand/svg/header/dark-cream.svg") +
      '" alt="HabitatX" width="150" height="52">' +
      '<p data-i18n="footer.tagline"></p>' +
      '<div class="socials">' +
      '<a href="' +
      site.facebook +
      '" rel="noopener noreferrer" target="_blank">Facebook</a>' +
      '<a href="' +
      site.instagram +
      '" rel="noopener noreferrer" target="_blank">Instagram</a>' +
      "</div></div>" +
      '<div class="footer-col"><h2 data-i18n="footer.visit"></h2>' +
      "<p>" +
      (site.office[state.lang] || site.office.en) +
      "</p>" +
      '<p><a href="mailto:' +
      site.email +
      '">' +
      site.email +
      "</a></p>" +
      "<p>" +
      site.phoneDisplay +
      "</p></div>" +
      '<div class="footer-col"><h2 data-i18n="footer.explore"></h2><ul>' +
      navItems()
        .map(function (item) {
          return '<li><a href="' + item.href + '" data-i18n="' + item.key + '"></a></li>';
        })
        .join("") +
      "</ul></div>" +
      '<div class="footer-col"><h2 data-i18n="footer.connect"></h2><ul>' +
      '<li><a href="' +
      site.whatsappUrl +
      '" rel="noopener noreferrer" target="_blank" data-i18n="footer.whatsapp"></a></li>' +
      '<li><a href="mailto:' +
      site.email +
      '" data-i18n="footer.email"></a></li>' +
      '<li><a href="' +
      path("contact.html") +
      '" data-i18n="nav.contact"></a></li>' +
      '<li><a href="' +
      path(site.portfolioPdf) +
      '" download data-i18n="footer.portfolio"></a></li>' +
      "</ul></div></div>" +
      '<div class="footer-bottom"><span>&copy; ' +
      year +
      " HabitatX</span><span data-i18n=\"footer.demo\"></span></div></div>";
  }

  function renderFloatCta() {
    if (page === "contact") return;
    if (document.querySelector("[data-float-cta]")) return;
    var wrap = document.createElement("div");
    wrap.className = "float-cta";
    wrap.setAttribute("data-float-cta", "");
    wrap.innerHTML =
      '<p class="float-cta__bubble" data-i18n="cta.floatLead"></p>' +
      '<a class="float-cta__btn" href="' +
      path("contact.html") +
      '" data-i18n="cta.float"></a>';
    document.body.appendChild(wrap);
    applyI18n(wrap);
  }

  function bindCrumbs() {
    document.querySelectorAll("[data-crumb-root]").forEach(function (el) {
      el.setAttribute("href", path(el.getAttribute("data-crumb-root")));
    });
  }

  function shouldFadeNavigate(anchor) {
    if (!anchor || anchor.target === "_blank" || anchor.hasAttribute("download")) return false;
    var href = anchor.getAttribute("href");
    if (!href || href.charAt(0) === "#" || href.indexOf("mailto:") === 0 || href.indexOf("tel:") === 0) return false;
    var url;
    try {
      url = new URL(anchor.href, window.location.href);
    } catch (e) {
      return false;
    }
    if (url.origin !== window.location.origin) return false;
    if (url.pathname === window.location.pathname && url.hash) return false;
    return true;
  }

  function bindPageFade() {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    document.addEventListener("click", function (e) {
      if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      if (e.button !== 0) return;
      var anchor = e.target.closest("a");
      if (!shouldFadeNavigate(anchor)) return;
      e.preventDefault();
      document.documentElement.classList.add("is-leaving");
      window.setTimeout(function () {
        window.location.href = anchor.href;
      }, 280);
    });
  }

  window.HabitatX = {
    root: root,
    path: path,
    t: t,
    getState: function () {
      return state;
    },
    applyI18n: applyI18n,
    setLang: setLang,
  };

  document.addEventListener("DOMContentLoaded", function () {
    Promise.all([
      fetchJson(path("content/site.json")),
      fetchJson(path("content/i18n/en.json")),
      fetchJson(path("content/i18n/bn.json")),
      fetchJson(path("content/projects.json")).catch(function () {
        return { projects: [] };
      }),
    ])
      .then(function (results) {
        state.site = results[0];
        state.dict.en = results[1];
        state.dict.bn = results[2];
        state.projects = (results[3] && results[3].projects) || [];
        state.lang = getLang();
        renderHeader();
        renderFooter();
        bindCrumbs();
        setLang(state.lang);
        bindPageFade();
        renderFloatCta();
        document.addEventListener("habitatx:lang", function () {
          renderFooter();
          applyI18n(document);
        });
        document.dispatchEvent(new CustomEvent("habitatx:ready", { detail: state }));
      })
      .catch(function (err) {
        console.error(err);
        var header = document.getElementById("site-header");
        if (header) {
          header.innerHTML =
            '<div class="wrap site-header__inner"><a class="brand" href="' +
            path("index.html") +
            '">HabitatX</a></div>';
        }
      });
  });
})();
