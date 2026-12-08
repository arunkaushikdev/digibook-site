(function () {
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var inr = function (n) { return n.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var inr0 = function (n) { return n.toLocaleString("en-IN", { maximumFractionDigits: 0 }); };

  var head = $(".site-head");
  function onScroll() { if (head) head.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  function visibleWatcher(el, on, off) {
    if (!el || !("IntersectionObserver" in window)) { on && on(); return; }
    new IntersectionObserver(function (es) { es.forEach(function (e) { e.isIntersecting ? on && on() : off && off(); }); }, { threshold: 0.35 }).observe(el);
  }
  function countTo(el, to, dur, fmt) {
    if (reduce) { el.textContent = fmt(to); return; }
    var t0 = performance.now();
    (function step(t) {
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(to * e);
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }

  var bills = [
    { shop: "Sharma Medical Store", no: "SALE-00418", tag: "GST 12%", rate: 12, kind: "local", rows: [["Paracetamol 500mg", "10 x 31.20", 312], ["Azithromycin 250mg", "6 x 78.00", 468], ["ORS Powder", "12 x 18.00", 216], ["Cetirizine 10mg", "20 x 9.00", 180]] },
    { shop: "Verma General Store", no: "SALE-02107", tag: "GST 5%", rate: 5, kind: "local", rows: [["Basmati Rice 5 kg", "2 x 320.00", 640], ["Sunflower Oil 1 L", "6 x 155.00", 930], ["Tea Leaf 500 g", "3 x 180.00", 540], ["Sugar 1 kg", "10 x 44.00", 440]] },
    { shop: "Mehta Electricals", no: "SALE-00093", tag: "IGST 18%", rate: 18, kind: "central", rows: [["LED Bulb 9W", "120 x 80.00", 9600], ["Extension Board", "40 x 180.00", 7200], ["Switch 6A", "200 x 25.00", 5000], ["MCB 16A", "30 x 160.00", 4800]] }
  ];
  var apps = $$(".app-ui[data-live]"), screenEl = $(".laptop-screen"), cur = 0, timer = null, saveTimer = null, soonTimer = null, totalTimer = null;

  function renderApp(i) {
    var b = bills[i]; cur = i;
    var taxable = b.rows.reduce(function (a, r) { return a + r[2]; }, 0);
    var tax = taxable * b.rate / 100, total = Math.round(taxable + tax);
    var taxLabel = b.kind === "central" ? "IGST " + b.rate + "%" : "SGST " + b.rate / 2 + "% + CGST " + b.rate / 2 + "%";
    var itemsHtml = b.rows.map(function (r, k) {
      return "<div class='app-item' style='--i:" + k + "'><div><b>" + r[0] + "</b><span>" + r[1] + "</span></div><span class='amt'>\u20b9" + inr(r[2]) + "</span></div>";
    }).join("");
    var sumHtml = "<div><span>Taxable value</span><span>\u20b9" + inr(taxable) + "</span></div><div><span>" + taxLabel + "</span><span>\u20b9" + inr(tax) + "</span></div><div class='tot'><span>Total</span><span data-total>\u20b9" + inr(total) + "</span></div>";
    apps.forEach(function (app) {
      $("[data-shop]", app).textContent = b.shop;
      $("[data-no]", app).textContent = b.no;
      $("[data-tag]", app).textContent = b.tag;
      $("[data-items]", app).innerHTML = itemsHtml;
      $("[data-sum]", app).innerHTML = sumHtml;
      app.classList.remove("run", "saved"); void app.offsetWidth; app.classList.add("run");
    });
    clearTimeout(saveTimer); clearTimeout(soonTimer); clearTimeout(totalTimer);
    if (screenEl) screenEl.classList.remove("is-soon");
    if (reduce) {
      apps.forEach(function (app) { app.classList.add("saved"); });
      if (screenEl) screenEl.classList.add("is-soon");
      return;
    }
    apps.forEach(function (app) { $("[data-total]", app).textContent = "\u20b90.00"; });
    totalTimer = setTimeout(function () {
      apps.forEach(function (app) { countTo($("[data-total]", app), total, 800, function (v) { return "\u20b9" + inr(v); }); });
    }, 1900);
    saveTimer = setTimeout(function () { apps.forEach(function (app) { app.classList.add("saved"); }); }, 3300);
    soonTimer = setTimeout(function () { if (screenEl) screenEl.classList.add("is-soon"); }, 4200);
  }
  function next() { renderApp((cur + 1) % bills.length); }
  function play() { stop(); if (!reduce) timer = setInterval(next, 8200); }
  function stop() { if (timer) clearInterval(timer); timer = null; }

  if (apps.length) {
    renderApp(0);
    play();
    document.addEventListener("visibilitychange", function () { document.hidden ? stop() : play(); });
  }

  if (reduce) return;

  if ("IntersectionObserver" in window) {
    var sel = ".sec-head, .row, .seg, .panel, .split .copy, .split > .checks, .facts > div, .cta .wrap > *, .proof .wrap > div, .contact-side > *, .form-card, .prose > p";
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    $$(sel).forEach(function (el) {
      var sibs = el.parentElement ? Array.prototype.filter.call(el.parentElement.children, function (c) { return c.matches(sel); }) : [el];
      el.style.setProperty("--d", Math.min(sibs.indexOf(el), 4) * 80 + "ms");
      el.classList.add("reveal"); io.observe(el);
    });
  }

  var picker = $(".panel[aria-label='Batch picker example']");
  if (picker) {
    var prow = $$("tbody tr", picker), pt = null;
    var seq = [0, 1, 2], run = function (k) {
      prow.forEach(function (r, i) { r.classList.toggle("sel", i === seq[k]); });
      picker.classList.toggle("done", k === seq.length - 1);
      pt = setTimeout(function () { run(k === seq.length - 1 ? 0 : k + 1); }, k === seq.length - 1 ? 3400 : 1100);
    };
    visibleWatcher(picker, function () { if (!pt) run(0); }, function () { clearTimeout(pt); pt = null; prow.forEach(function (r) { r.classList.remove("sel"); }); });
  }

  var credit = $(".credit");
  if (credit) visibleWatcher(credit, function () {
    if (credit.classList.contains("go")) return; credit.classList.add("go");
    countTo($(".credit-used", credit), 16370, 1200, function (v) { return "₹" + inr0(v); });
  });

  var kl = $(".kbd-line");
  if (kl) {
    var spans = $$("span", kl), ki = 0, kt = null;
    var press = function () { spans.forEach(function (s, i) { s.classList.toggle("on", i === ki); }); ki = (ki + 1) % spans.length; kt = setTimeout(press, 1300); };
    visibleWatcher(kl, function () { if (!kt) press(); }, function () { clearTimeout(kt); kt = null; spans.forEach(function (s) { s.classList.remove("on"); }); });
  }

  var cta = $(".m-cta");
  if (cta && !document.getElementById("contact")) {
    var foot = $(".site-foot"), nearFoot = false, dlg = $("#demo-dialog");
    var upd = function () { cta.classList.toggle("show", window.scrollY > 520 && !nearFoot && !(dlg && dlg.open)); };
    if (foot && "IntersectionObserver" in window) new IntersectionObserver(function (es) { nearFoot = es[0].isIntersecting; upd(); }).observe(foot);
    window.addEventListener("scroll", upd, { passive: true }); upd();
    if (dlg) dlg.addEventListener("close", upd);
  }
})();
