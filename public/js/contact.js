(function () {
  "use strict";

  function required(form, names) {
    var ok = true;
    names.forEach(function (name) {
      var el = form.querySelector('[name="' + name + '"]');
      var bad = !el.value.trim();
      var field = el.closest(".field");
      if (field) field.classList.toggle("is-invalid", bad);
      if (bad) ok = false;
    });
    return ok;
  }

  function bindLinks(site) {
    document.querySelectorAll("[data-site-email]").forEach(function (el) {
      el.setAttribute("href", "mailto:" + site.email);
      if (el.hasAttribute("data-fill")) el.textContent = site.email;
    });
    document.querySelectorAll("[data-site-whatsapp]").forEach(function (el) {
      el.setAttribute("href", site.whatsappUrl);
    });
    document.querySelectorAll("[data-site-phone]").forEach(function (el) {
      el.textContent = site.phoneDisplay;
    });
    document.querySelectorAll("[data-site-office]").forEach(function (el) {
      var lang = document.documentElement.lang === "bn" ? "bn" : "en";
      el.textContent = site.office[lang] || site.office.en;
    });
    document.querySelectorAll("[data-pdf]").forEach(function (el) {
      el.setAttribute("href", window.HabitatX.path(site.portfolioPdf));
    });
  }

  document.addEventListener("habitatx:ready", function () {
    var site = window.HabitatX.getState().site;
    bindLinks(site);
    document.addEventListener("habitatx:lang", function () {
      bindLinks(site);
    });

    var inquiry = document.getElementById("inquiry-form");
    if (inquiry) {
      var params = new URLSearchParams(window.location.search);
      if (params.get("from") === "estimate") {
        try {
          var quote = JSON.parse(sessionStorage.getItem("habitatx-quote") || "null");
          if (quote) {
            var note = inquiry.querySelector('[name="message"]');
            var bits = [window.HabitatX.t("contact.quotePrefill"), quote.kind];
            if (quote.type) bits.push(quote.type);
            if (quote.property) bits.push(quote.property);
            if (quote.floors) bits.push(quote.floors + " floors");
            if (quote.area) bits.push(quote.area + " sq ft");
            if (quote.rooms) bits.push(quote.rooms + " spaces");
            if (quote.location) bits.push(quote.location);
            if (quote.scope) bits.push(quote.scope);
            note.value = bits.join(" · ");
          }
        } catch (e) {}
      }

      inquiry.addEventListener("submit", function (e) {
        e.preventDefault();
        var ok = required(inquiry, ["name", "email", "message"]);
        inquiry.querySelector("[data-form-error]").hidden = ok;
        inquiry.querySelector("[data-form-success]").hidden = !ok;
      });
    }

    var booking = document.getElementById("booking-form");
    if (booking) {
      booking.addEventListener("submit", function (e) {
        e.preventDefault();
        var mode = booking.querySelector('input[name="mode"]:checked');
        var names = ["name", "email", "phone", "date", "time", "message"];
        var ok = required(booking, names) && !!mode;
        booking.querySelector("[data-form-error]").hidden = ok;
        booking.querySelector("[data-form-success]").hidden = !ok;
      });
    }
  });
})();
