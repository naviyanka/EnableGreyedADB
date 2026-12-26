/* EnableGreyedADB site — progressive enhancement. No dependencies. */
(function () {
  "use strict";

  /* --- sticky nav: add shadow/blur once scrolled --- */
  var nav = document.getElementById("nav");
  var onScroll = function () {
    if (window.scrollY > 8) nav.classList.add("scrolled");
    else nav.classList.remove("scrolled");
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* --- mobile menu --- */
  var toggle = document.getElementById("navToggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
    // close after choosing a link
    document.querySelectorAll("#navlinks a").forEach(function (a) {
      a.addEventListener("click", function () {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.setAttribute("aria-label", "Open menu");
      });
    });
  }

  /* --- device explorer: search + status filter over existing DOM cards --- */
  var grid = document.getElementById("deviceGrid");
  var search = document.getElementById("deviceSearch");
  var noResults = document.getElementById("noResults");
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip"));
  var activeFilter = "all";

  function applyFilters() {
    if (!grid) return;
    var q = (search && search.value ? search.value : "").trim().toLowerCase();
    var cards = grid.querySelectorAll(".device");
    var shown = 0;
    cards.forEach(function (card) {
      var matchStatus = activeFilter === "all" || card.getAttribute("data-status") === activeFilter;
      var hay = (card.getAttribute("data-search") || "").toLowerCase();
      var matchText = !q || hay.indexOf(q) !== -1;
      var show = matchStatus && matchText;
      card.style.display = show ? "" : "none";
      if (show) shown++;
    });
    if (noResults) noResults.style.display = shown === 0 ? "block" : "none";
  }

  if (search) search.addEventListener("input", applyFilters);
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      chips.forEach(function (c) { c.setAttribute("aria-pressed", "false"); });
      chip.setAttribute("aria-pressed", "true");
      activeFilter = chip.getAttribute("data-filter");
      applyFilters();
    });
  });

  /* --- scroll reveal (respects reduced motion) --- */
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var reveals = document.querySelectorAll(".reveal");
  if (reduce || !("IntersectionObserver" in window)) {
    reveals.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }
})();
