(function () {
  "use strict";

  function money(n) {
    return Math.round(n).toLocaleString("en-BD");
  }

  function qs(form, name) {
    return form.querySelector('[name="' + name + '"]');
  }

  function setInvalid(form, name, on) {
    var field = qs(form, name).closest(".field");
    if (field) field.classList.toggle("is-invalid", on);
  }

  function validate(form, names) {
    var ok = true;
    names.forEach(function (name) {
      var el = qs(form, name);
      var bad = !el.value || (el.type === "number" && Number(el.value) <= 0);
      setInvalid(form, name, bad);
      if (bad) ok = false;
    });
    return ok;
  }

  function archEstimate(rates, form) {
    var type = qs(form, "type").value;
    var floors = Number(qs(form, "floors").value);
    var area = Number(qs(form, "area").value);
    var location = qs(form, "location").value;
    var scope = qs(form, "scope").value;
    var base = rates.architecture.perSqFt[type] * area;
    var floorMul = 1 + rates.architecture.floorFactor * Math.max(0, floors - 1);
    var mid = base * floorMul * rates.architecture.location[location] * rates.architecture.scope[scope];
    return mid;
  }

  function intEstimate(rates, form) {
    var type = qs(form, "property").value;
    var area = Number(qs(form, "area").value);
    var rooms = Number(qs(form, "rooms").value);
    var location = qs(form, "location").value;
    var scope = qs(form, "scope").value;
    var extra = Math.max(0, rooms - rates.interior.includedRooms) * rates.interior.extraRoom;
    var mid =
      (rates.interior.perSqFt[type] * area + extra) *
      rates.interior.location[location] *
      rates.interior.scope[scope];
    return mid;
  }

  function showResult(panel, mid, rates, payload) {
    var spread = rates.rangeSpread || 0.15;
    var low = mid * (1 - spread);
    var high = mid * (1 + spread);
    var currency = window.HabitatX.t("estimate.currency");
    panel.hidden = false;
    panel.querySelector("[data-range]").textContent =
      currency + " " + money(low) + " – " + money(high);
    panel.querySelector("[data-quote]").onclick = function () {
      try {
        sessionStorage.setItem("habitatx-quote", JSON.stringify(payload));
      } catch (e) {}
      window.location.href = window.HabitatX.path("contact.html") + "?from=estimate";
    };
  }

  document.addEventListener("habitatx:ready", function () {
    var page = document.querySelector("[data-estimator]");
    if (!page) return;

    fetch(window.HabitatX.path("content/estimator-rates.json"))
      .then(function (res) {
        return res.json();
      })
      .then(function (rates) {
        var tabs = page.querySelectorAll("[data-tab]");
        tabs.forEach(function (tab) {
          tab.addEventListener("click", function () {
            var id = tab.getAttribute("data-tab");
            tabs.forEach(function (t) {
              t.setAttribute("aria-selected", t === tab ? "true" : "false");
            });
            page.querySelectorAll("[data-panel]").forEach(function (panel) {
              panel.hidden = panel.getAttribute("data-panel") !== id;
            });
          });
        });

        var arch = page.querySelector("#arch-form");
        arch.addEventListener("submit", function (e) {
          e.preventDefault();
          var ok = validate(arch, ["type", "floors", "area", "location", "scope"]);
          page.querySelector("[data-arch-error]").hidden = ok;
          if (!ok) return;
          var mid = archEstimate(rates, arch);
          var payload = {
            kind: "architecture",
            type: qs(arch, "type").value,
            floors: qs(arch, "floors").value,
            area: qs(arch, "area").value,
            location: qs(arch, "location").value,
            scope: qs(arch, "scope").value,
            mid: mid,
          };
          showResult(page.querySelector("[data-arch-result]"), mid, rates, payload);
        });

        var interior = page.querySelector("#int-form");
        interior.addEventListener("submit", function (e) {
          e.preventDefault();
          var ok = validate(interior, ["property", "area", "rooms", "location", "scope"]);
          page.querySelector("[data-int-error]").hidden = ok;
          if (!ok) return;
          var mid = intEstimate(rates, interior);
          var payload = {
            kind: "interior",
            property: qs(interior, "property").value,
            area: qs(interior, "area").value,
            rooms: qs(interior, "rooms").value,
            location: qs(interior, "location").value,
            scope: qs(interior, "scope").value,
            mid: mid,
          };
          showResult(page.querySelector("[data-int-result]"), mid, rates, payload);
        });
      });
  });
})();
