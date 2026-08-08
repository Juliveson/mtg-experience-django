/**
 * MTG Experience — progressive enhancement.
 * Everything here is optional: the page is fully readable without JS.
 */
(function () {
  "use strict";

  var prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ------------------------------------------------------ mobile menu -- */

  function initMobileMenu() {
    var toggle = document.querySelector("[data-menu-toggle]");
    var menu = document.querySelector("[data-mobile-menu]");
    if (!toggle || !menu) return;

    function setOpen(open) {
      toggle.setAttribute("aria-expanded", String(open));
      menu.hidden = !open;
    }

    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });

    // A desktop-width resize hides the panel via CSS; keep ARIA state honest.
    window.matchMedia("(min-width: 900px)").addEventListener("change", function (event) {
      if (event.matches) setOpen(false);
    });
  }

  /* ------------------------------------------------- header shadow -- */

  function initHeaderScroll() {
    var header = document.querySelector("[data-header]");
    if (!header) return;

    var ticking = false;
    function update() {
      header.dataset.scrolled = String(window.scrollY > 8);
      ticking = false;
    }

    window.addEventListener(
      "scroll",
      function () {
        if (ticking) return;
        ticking = true;
        window.requestAnimationFrame(update);
      },
      { passive: true },
    );

    update();
  }

  /* ---------------------------------------------------- scroll reveal -- */

  function initReveal() {
    var elements = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
    if (!elements.length) return;

    elements.forEach(function (el) {
      var delay = el.dataset.revealDelay;
      if (delay) el.style.setProperty("--reveal-delay", delay + "ms");
    });

    if (prefersReducedMotion || !("IntersectionObserver" in window)) {
      elements.forEach(function (el) {
        el.dataset.visible = "true";
      });
      return;
    }

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.dataset.visible = "true";
          observer.unobserve(entry.target);
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -60px 0px" },
    );

    elements.forEach(function (el) {
      observer.observe(el);
    });
  }

  /* ------------------------------------------------------ hero typewriter -- */

  function initHero() {
    var hero = document.querySelector("[data-hero]");
    var typewriter = hero && hero.querySelector("[data-typewriter]");
    if (!hero || !typewriter) return;

    var text = typewriter.querySelector(".typewriter__text");
    var accent = typewriter.querySelector(".typewriter__accent");
    var textValue = typewriter.dataset.typewriterText || "";
    var accentValue = typewriter.dataset.typewriterAccent || "";

    function finish() {
      text.textContent = textValue;
      accent.textContent = accentValue;
      hero.dataset.heroStage = "media";
    }

    if (prefersReducedMotion) {
      finish();
      return;
    }

    hero.classList.add("hero--animating");
    text.textContent = "";
    accent.textContent = "";

    function typeInto(element, value, done) {
      var index = 0;

      function next() {
        element.textContent = value.slice(0, index);
        index += 1;
        if (index <= value.length) {
          window.setTimeout(next, 16);
        } else if (done) {
          done();
        }
      }

      next();
    }

    typeInto(text, textValue, function () {
      typeInto(accent, accentValue, function () {
        window.setTimeout(function () {
          hero.dataset.heroStage = "lede";
        }, 70);
        window.setTimeout(function () {
          hero.dataset.heroStage = "buttons";
        }, 150);
        window.setTimeout(function () {
          hero.dataset.heroStage = "media";
        }, 260);
      });
    });
  }

  /* -------------------------------------------------- animated counters -- */

  function animateCounter(el) {
    var target = Number(el.dataset.counter);
    if (!isFinite(target)) return;

    if (prefersReducedMotion) {
      el.textContent = target.toLocaleString();
      return;
    }

    var duration = 1600;
    var start = performance.now();

    function tick(now) {
      var progress = Math.min((now - start) / duration, 1);
      // Cubic ease-out so the number decelerates into its final value.
      var eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = Math.round(target * eased).toLocaleString();
      if (progress < 1) window.requestAnimationFrame(tick);
    }

    window.requestAnimationFrame(tick);
  }

  function initCounters() {
    var counters = Array.prototype.slice.call(document.querySelectorAll("[data-counter]"));
    if (!counters.length) return;

    if (!("IntersectionObserver" in window)) {
      counters.forEach(animateCounter);
      return;
    }

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          observer.unobserve(entry.target);
          animateCounter(entry.target);
        });
      },
      { threshold: 0.4 },
    );

    counters.forEach(function (el) {
      observer.observe(el);
    });
  }

  document.documentElement.classList.remove("no-js");
  initMobileMenu();
  initHeaderScroll();
  initHero();
  initReveal();
  initCounters();
})();
