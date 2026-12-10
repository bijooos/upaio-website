(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Mobile menu
  var menuBtn = document.getElementById("menu-btn");
  var nav = document.getElementById("site-nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.textContent = open ? "Close" : "Menu";
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); menuBtn.textContent = "Menu"; }
    });
  }

  // Hero desk: routine tasks move from the person's desk to AI's desk.
  // The HTML holds the finished state, so the page reads correctly with no script.
  var personChips = document.getElementById("person-chips");
  var aiChips = document.getElementById("ai-chips");
  var replay = document.getElementById("desk-replay");
  var running = false;

  function flipMove(el, target) {
    var first = el.getBoundingClientRect();
    target.appendChild(el);
    var last = el.getBoundingClientRect();
    var dx = first.left - last.left, dy = first.top - last.top;
    if (!el.animate) return Promise.resolve();
    return el.animate(
      [{ transform: "translate(" + dx + "px," + dy + "px)" }, { transform: "translate(0,0)" }],
      { duration: 650, easing: "cubic-bezier(.2,.7,.2,1)" }
    ).finished.catch(function () {});
  }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

  function playDesk() {
    if (!personChips || !aiChips || running || reduce) return;
    running = true;
    var routine = Array.prototype.slice.call(aiChips.querySelectorAll(".task"));
    // Put routine work back on the person's desk, interleaved with judgment work.
    var judgment = Array.prototype.slice.call(personChips.querySelectorAll(".task"));
    routine.forEach(function (t, i) {
      var ref = judgment[i] ? judgment[i].nextSibling : null;
      personChips.insertBefore(t, ref);
    });
    var chain = wait(700);
    routine.forEach(function (t) {
      chain = chain.then(function () { return flipMove(t, aiChips); }).then(function () { return wait(120); });
    });
    chain.then(function () { running = false; });
  }
  if (personChips && aiChips) {
    if ("IntersectionObserver" in window) {
      var seen = false;
      var io = new IntersectionObserver(function (entries) {
        if (!seen && entries[0].isIntersecting) { seen = true; playDesk(); io.disconnect(); }
      }, { threshold: 0.4 });
      io.observe(personChips);
    } else { playDesk(); }
    if (replay) {
      if (reduce) replay.hidden = true;
      replay.addEventListener("click", playDesk);
    }
  }

  // Services tabs
  var tabs = document.querySelectorAll(".svc-tabs [role=tab]");
  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false");
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
    });
  });

  // Routine-hours counter. Uses only the visitor's own numbers.
  var calc = document.getElementById("calc");
  if (calc) {
    var team = document.getElementById("calc-team");
    var hrs = document.getElementById("calc-hours");
    var cost = document.getElementById("calc-cost");
    var fmt = new Intl.NumberFormat("en-IN");
    function upd() {
      var t = +team.value, h = +hrs.value, c = Math.max(0, +cost.value || 0);
      document.getElementById("out-team").textContent = t;
      document.getElementById("out-hours").textContent = h + " h";
      var week = t * h;
      var month = Math.round(week * 52 / 12);
      var fte = month / 176; // 8-hour days, 22 working days
      document.getElementById("res-week").textContent = fmt.format(week);
      document.getElementById("res-month").textContent = fmt.format(month) + " hours";
      document.getElementById("res-fte").textContent = (fte < 0.1 ? "under 0.1" : fte.toFixed(1)) + " people";
      var costRow = document.getElementById("res-cost-row");
      if (c > 0) { costRow.hidden = false; document.getElementById("res-cost").textContent = "₹" + fmt.format(Math.round(month * c)); }
      else { costRow.hidden = true; }
    }
    calc.addEventListener("input", upd);
    calc.addEventListener("submit", function (e) { e.preventDefault(); });
    upd();
  }

  // Contact form. data-mode="whatsapp": the enquiry opens in WhatsApp, addressed to Upaio.
  // To switch to an email form service later (e.g. Web3Forms), change the form's action,
  // method="POST" and data-mode="post", and add the service's hidden access-key field.
  var form = document.getElementById("contact-form");
  if (form && form.getAttribute("data-mode") === "whatsapp") {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ""; };
      var lines = ["Hi Upaio, I'd like to talk about a problem in my business.", ""];
      lines.push("Name: " + v("f-name"));
      if (v("f-company")) lines.push("Business: " + v("f-company"));
      if (v("f-phone")) lines.push("Phone: " + v("f-phone"));
      if (v("f-email")) lines.push("Email: " + v("f-email"));
      if (v("f-size")) lines.push("Team size: " + v("f-size"));
      lines.push("", "Problem: " + v("f-problem"));
      var url = form.getAttribute("action") + "?text=" + encodeURIComponent(lines.join("\n"));
      var msg = document.getElementById("form-msg");
      var w = window.open(url, "_blank", "noopener");
      if (!w) window.location.href = url;
      msg.hidden = false;
      msg.textContent = "WhatsApp is opening with your message. Press send there and we will reply soon.";
    });
  }

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
