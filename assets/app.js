// EZ FIX site behaviour: mobile nav, sticky header state, demo form validation.
(function () {
  "use strict";

  var header = document.querySelector(".site-header");
  var navToggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");

  if (navToggle && nav) {
    navToggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      navToggle.textContent = open ? "Close" : "Menu";
    });
    nav.addEventListener("click", function (event) {
      if (event.target.tagName === "A") {
        nav.classList.remove("is-open");
        navToggle.setAttribute("aria-expanded", "false");
        navToggle.textContent = "Menu";
      }
    });
  }

  if (header) {
    var setHeaderState = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 8);
    };
    setHeaderState();
    window.addEventListener("scroll", setHeaderState, { passive: true });
  }

  function digits(value) {
    return (value || "").replace(/\D/g, "");
  }

  function mark(field, bad) {
    if (!field) return;
    if (bad) {
      field.setAttribute("aria-invalid", "true");
    } else {
      field.removeAttribute("aria-invalid");
    }
  }

  document.querySelectorAll("form[data-demo-form]").forEach(function (form) {
    var status = form.querySelector(".form-status");

    form.addEventListener("input", function (event) {
      if (event.target.matches("input, select, textarea")) {
        event.target.removeAttribute("aria-invalid");
      }
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();

      var name = form.querySelector('[name="name"]');
      var phone = form.querySelector('[name="phone"]');
      var zip = form.querySelector('[name="zip"]');
      var appliance = form.querySelector('[name="appliance"]');
      var phoneDigits = digits(phone ? phone.value : "");

      var checks = [
        [name, name && name.value.trim().length >= 2],
        [phone, phoneDigits.length === 10 || (phoneDigits.length === 11 && phoneDigits[0] === "1")],
        [zip, zip && /^\d{5}$/.test(zip.value.trim())],
        [appliance, appliance && appliance.value !== ""]
      ];

      var firstBad = null;
      checks.forEach(function (pair) {
        mark(pair[0], !pair[1]);
        if (!pair[1] && !firstBad) firstBad = pair[0];
      });

      if (firstBad) {
        if (status) status.textContent = "Please check the highlighted fields — name, a 10-digit phone, a 5-digit ZIP and the appliance type.";
        firstBad.focus();
        return;
      }

      // BACKEND HOOK: replace this block with a fetch() POST to the booking
      // endpoint, then swap the message for a real confirmation.
      if (status) {
        status.textContent = "Demo build — this request was not sent. Call (404) 918-7021 to book the visit.";
      }
      form.reset();
    });
  });
})();
