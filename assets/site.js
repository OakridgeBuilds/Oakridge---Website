(function () {
  var nav = document.getElementById("nav"), menuBtn = document.getElementById("menuBtn");
  if (menuBtn) menuBtn.addEventListener("click", function () {
    var o = nav.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", o ? "true" : "false");
  });

  // Preselect the service on the quote form from ?service=...
  var sel = document.getElementById("q-service");
  if (sel) {
    var m = /[?&]service=([^&]+)/.exec(location.search);
    if (m) sel.value = decodeURIComponent(m[1].replace(/\+/g, " "));
  }

  // Project gallery filter
  document.querySelectorAll(".filters button").forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-filter");
      document.querySelectorAll(".filters button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      document.querySelectorAll("#gallery .proj").forEach(function (p) { p.hidden = !(f === "all" || p.getAttribute("data-cat") === f); });
    });
  });

  // Copy buttons
  document.querySelectorAll(".copy").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-copy");
      function done() { b.textContent = "Copied"; setTimeout(function () { b.textContent = "Copy"; }, 1500); }
      try { navigator.clipboard.writeText(v).then(done, function () { b.textContent = v; }); } catch (e) { b.textContent = v; }
    });
  });

  // Quote form: Netlify handles real submissions; elsewhere (previews) it only shows a note.
  var form = document.getElementById("quoteForm");
  if (form) form.addEventListener("submit", function (e) {
    var msg = document.getElementById("formMsg");
    var name = document.getElementById("q-name"), phone = document.getElementById("q-phone");
    if (!name.value.trim() || !phone.value.trim()) {
      e.preventDefault();
      msg.className = "ok"; msg.textContent = "Please add your name and phone number so we can reach you.";
      (name.value.trim() ? phone : name).focus(); return;
    }
    var live = /(^|\.)oakridgebuilds\.ca$|netlify\.app$/.test(location.hostname);
    if (!live) {
      e.preventDefault();
      msg.className = "ok";
      msg.textContent = "Preview only: on the live site this request is emailed to Oakridge Builds. Nothing was sent.";
    }
  });
  // Google Ads conversions. Labels come from Google Ads > Goals > Conversions > Tag setup.
  // A conversion only fires when its label is filled in.
  var ADS = { id: "AW-18605325472", formLabel: "", phoneLabel: "" };
  function adsConversion(label) {
    if (!label || typeof window.gtag !== "function") return;
    window.gtag("event", "conversion", { send_to: ADS.id + "/" + label });
  }
  // Quote form sent: Netlify redirects to /thanks/. Count once per visit.
  if (/^\/thanks\/?$/.test(location.pathname)) {
    try {
      if (!sessionStorage.getItem("ob_form_conv")) { sessionStorage.setItem("ob_form_conv", "1"); adsConversion(ADS.formLabel); }
    } catch (e) { adsConversion(ADS.formLabel); }
  }
  // Tap on any phone number link.
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (a) adsConversion(ADS.phoneLabel);
  });
})();
