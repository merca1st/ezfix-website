// EZ FIX site behaviour: mobile nav, sticky header state, lead form submit.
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

  document.querySelectorAll("form[data-lead-form]").forEach(function (form) {
    var status = form.querySelector(".form-status");
    var button = form.querySelector('button[type="submit"]');
    var defaultLabel = button ? button.textContent : "";
    var openedAt = Date.now();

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

      if (status) {
        status.className = "form-status";
        status.textContent = "Sending…";
      }
      if (button) {
        button.disabled = true;
        button.textContent = "Sending…";
      }

      fetch(form.getAttribute("action"), {
        method: "POST",
        body: new FormData(form),
        headers: { "X-Requested-With": "XMLHttpRequest", "Accept": "application/json" }
      })
        .then(function (response) {
          return response.json().catch(function () {
            return { ok: false };
          });
        })
        .then(function (payload) {
          if (!payload || !payload.ok) {
            throw new Error((payload && payload.message) || "send failed");
          }
          if (status) {
            status.className = "form-status is-ok";
            status.textContent = payload.message || "Thanks — we will call you back shortly.";
          }
          form.reset();
        })
        .catch(function () {
          if (status) {
            status.className = "form-status is-bad";
            status.textContent = "The request did not go through. Please call (404) 918-7021, or try again in a minute.";
          }
        })
        .then(function () {
          if (button) {
            button.disabled = false;
            button.textContent = defaultLabel;
          }
        });
    });

    // A form filled and submitted within a second was almost certainly a bot;
    // let the honeypot in send.php take the hit instead of nagging real users.
    form.dataset.openedAt = String(openedAt);
  });

  // Review slider. The track is a native scroll container, so without JS the
  // cards are still reachable; with JS the arrows step one card and the status
  // line reports where you are. No autoplay by design.
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)");

  document.querySelectorAll("[data-carousel]").forEach(function (root) {
    var track = root.querySelector("[data-track]");
    var prev = root.querySelector("[data-prev]");
    var next = root.querySelector("[data-next]");
    var status = root.querySelector("[data-status]");
    if (!track || !prev || !next) return;

    var cards = Array.prototype.slice.call(track.querySelectorAll(".review-card"));
    if (!cards.length) return;

    function step() {
      var gap = parseFloat(getComputedStyle(track).columnGap || "0") || 0;
      return cards[0].getBoundingClientRect().width + gap;
    }

    function perView() {
      return Math.max(1, Math.round(track.clientWidth / step()));
    }

    function index() {
      return Math.min(cards.length - perView(), Math.round(track.scrollLeft / step()));
    }

    var current = 0;

    function paint() {
      var max = Math.max(0, cards.length - perView());
      var atStart = track.scrollLeft <= 2;
      var atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 2;
      prev.disabled = atStart || max === 0;
      next.disabled = atEnd || max === 0;
      if (status) {
        var first = Math.min(max, index()) + 1;
        var span = perView();
        status.textContent = span > 1
          ? first + "\u2013" + Math.min(cards.length, first + span - 1) + " of " + cards.length
          : first + " of " + cards.length;
      }
    }

    function go(direction) {
      var max = Math.max(0, cards.length - perView());
      // Base the move on the last target, not on scrollLeft: clicks that land
      // mid-animation would otherwise read a half-finished position and stall.
      current = Math.max(0, Math.min(max, current + direction));
      track.scrollTo({
        left: current * step(),
        behavior: reduced.matches ? "auto" : "smooth"
      });
    }

    prev.addEventListener("click", function () { go(-1); });
    next.addEventListener("click", function () { go(1); });

    // Mouse drag. Touch already scrolls this track natively, but a track that
    // shows a grab cursor and ignores the mouse reads as broken on desktop.
    var drag = null;

    track.addEventListener("pointerdown", function (event) {
      if (event.pointerType !== "mouse" || event.button !== 0) return;
      drag = { x: event.clientX, left: track.scrollLeft, moved: false };
      track.classList.add("is-dragging");
      if (track.setPointerCapture) track.setPointerCapture(event.pointerId);
    });

    track.addEventListener("pointermove", function (event) {
      if (!drag) return;
      var dx = event.clientX - drag.x;
      if (Math.abs(dx) > 4) drag.moved = true;
      track.scrollLeft = drag.left - dx;
    });

    function endDrag(event) {
      if (!drag) return;
      var moved = drag.moved;
      drag = null;
      track.classList.remove("is-dragging");
      if (track.releasePointerCapture && event && event.pointerId !== undefined &&
          track.hasPointerCapture && track.hasPointerCapture(event.pointerId)) {
        track.releasePointerCapture(event.pointerId);
      }
      if (moved) {
        var max = Math.max(0, cards.length - perView());
        current = Math.max(0, Math.min(max, Math.round(track.scrollLeft / step())));
        track.scrollTo({
          left: current * step(),
          behavior: reduced.matches ? "auto" : "smooth"
        });
      }
    }

    track.addEventListener("pointerup", endDrag);
    track.addEventListener("pointercancel", endDrag);
    track.addEventListener("pointerleave", endDrag);
    track.addEventListener("dragstart", function (event) { event.preventDefault(); });

    // Paint straight from the scroll event: a requestAnimationFrame hop leaves
    // the counter stale whenever the tab is backgrounded (rAF is throttled there),
    // and the read is three layout values on a passive listener.
    track.addEventListener("scroll", function () {
      current = index();
      paint();
    }, { passive: true });

    window.addEventListener("resize", function () {
      current = index();
      paint();
    });
    current = index();
    paint();
  });
})();
