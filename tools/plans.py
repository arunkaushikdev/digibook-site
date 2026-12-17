import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://arunkaushikdev.github.io/digibook-site/"
MS_URL = "https://apps.microsoft.com/detail/9NNS3ZCMTNHG"
MS_APP = "ms-windows-store://pdp/?productid=9NNS3ZCMTNHG"
UPDATED = "17 Dec 2026"

PLANS = [
    ("Single", "1 PC", "₹1,199", "per year", "₹199", "per month", [
        "Billing, GST, stock, reports",
        "Works offline on 1 PC",
        "Data stays on your PC",
    ]),
    ("Multi", "Up to 3 PCs", "₹2,499", "per year", "₹299", "per month", [
        "Everything in Single",
        "Main PC plus 2 more PCs",
        "Android app connects too",
    ]),
]


def num(t):
    return int(t.replace("₹", "").replace(",", ""))


def inr(n):
    return "₹" + format(n, ",")


def card(name, size, year, year_t, month, month_t, items):
    y, m = num(year), num(month)
    full = m * 12
    save = full - y
    pct = round(save * 100 / full)
    free = round(save / m, 1)
    free = int(free) if free == int(free) else free
    per = round(y / 12)
    width = round(y * 100 / full)
    lis = "".join(f"<li>{html.escape(i)}</li>" for i in items)
    best = name == "Single"
    label = "Best for 1 PC" if name == "Single" else "Best for 2 to 3 PCs"
    ribbon = f'<span class="plan-ribbon">{label}</span>'
    extra = f", {inr(round(y / 3))} per PC with 3 PCs" if name == "Multi" else ""
    return (
        f'<div class="road plan{" plan--best" if best else ""}" data-plan="{name}">{ribbon}'
        f'<div class="plan-top"><h3>{name}</h3><span class="road-tag">{html.escape(size)}</span></div>'
        f'<div class="plan-price"><b>{year}</b><span>{year_t}</span></div>'
        f'<div class="plan-save"><span class="plan-badge">Save <b class="count" data-to="{save}">{inr(save)}</b> a year</span>'
        f'<small>{pct}% less, about {free} months free{extra}</small></div>'
        f'<div class="plan-bars" aria-label="Yearly costs {inr(y)}, twelve monthly payments cost {inr(full)}">'
        f'<div class="plan-bar"><span>12 months, paid monthly</span><i style="--w:100%"></i><em>{inr(full)}</em></div>'
        f'<div class="plan-bar plan-bar--best"><span>1 year, paid yearly <u>Best buy</u></span><i style="--w:{width}%"></i><em>{inr(y)}</em></div></div>'
        f'<p class="plan-month">Or {month} {month_t}, cancel any time</p>'
        f'<ul>{lis}</ul><a class="btn plan-btn" href="{MS_URL}" data-app="{MS_APP}" rel="noopener">Get {name} in Microsoft Store</a></div>'
    )


body = f'''<section class="hero plans-hero" style="padding-top:36px;padding-bottom:20px"><div class="wrap" style="grid-template-columns:1fr"><div class="hero-copy">
  <h1 style="font-size:clamp(32px,4vw,46px)">Plans and prices</h1>
  <p class="lead">Digibook is free with every feature until 30 April 2027. After that, Windows needs a subscription from the Microsoft Store to add or change entries.</p>
  <p class="hero-note">Prices last checked {UPDATED}</p>
</div></div></section>
<section class="sec tint" id="windows"><div class="wrap">
  <div class="sec-head plans-head"><h2>Windows plans</h2><p class="lead">Sold monthly or yearly through the Microsoft Store. Prices are in Indian rupees.</p></div>
  <div class="plan-need" role="group" aria-label="How many PCs will use Digibook"><span>How many PCs will use Digibook?</span><button type="button" class="on" aria-pressed="true" data-need="Single">1 PC</button><button type="button" aria-pressed="false" data-need="Multi">2 or 3 PCs</button></div>
  <p class="plan-need-note">Only Multi lets several PCs share one company's data, so pick it if you need more than one PC.</p>
  <div class="roads plans">{"".join(card(*p) for p in PLANS)}</div>
  <p class="plan-fine">Savings compare twelve monthly payments with one yearly payment, at the prices on this page and before any taxes the Microsoft Store may add.</p>
</div></section>
<section class="sec" id="notes"><div class="wrap"><div class="legal-body" style="max-width:76ch">
  <section id="tax"><h2>Taxes</h2><p>The prices above are the plan prices we set in the Microsoft Store. Depending on your account and location, the Store may add GST or other taxes on top, or show them within the price. The Microsoft Store shows the full amount you will pay before you confirm a purchase, and that amount is what applies. Please check it there.</p></section>
  <section id="change"><h2>Prices may change</h2><p>Prices on this page are for information. They may change at any time, and a change applies to purchases made after it. The price shown in the Microsoft Store when you buy is the price that applies. We update this page when prices change, but the Store is the final word.</p></section>
  <section id="free"><h2>Free period, Android and what happens after</h2><ul><li>Until 30 April 2027, Windows and Android are free with all features.</li><li>After that, the Windows app becomes read-only without a subscription. Your data is not deleted: you can still open, view, search, print and export everything.</li><li>On Android, the free version shows ads after that date. An ad-free subscription will be sold through Google Play, and its price will be shown in Google Play before you buy.</li><li>A Mobile add-on for phones that connect to the Windows app may be offered later. Its price is not set yet.</li></ul></section>
  <section id="billing"><h2>Buying, cancelling and refunds</h2><p>Subscriptions are billed and renewed by the Microsoft Store (and Google Play for Android) under their own terms. You can cancel any time from your Microsoft account or Google Play subscriptions page. Refunds follow Microsoft's or Google's refund policy. If something went wrong after you paid, write to <a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a> with your order details. See our <a href="terms.html#payments">Terms of use</a> for details.</p></section>
  <section id="data"><h2>Your data stays yours</h2><p>A subscription does not change where your data lives. Digibook does not collect your business data. It stays on your PC or phone, or on your Main PC. We cannot see, recover or restore it, so please keep your own backups. Read the full <a href="terms.html#data-declaration">data declaration</a> and our <a href="privacy.html">Privacy policy</a>.</p></section>
</div></div></section>
<section class="sec cta"><div class="wrap">
  <div><h2>Questions about plans?</h2><p>Write to us and we will help you pick the right one for your shop.</p></div>
  <a class="btn" href="contact.html" data-demo>Contact us</a>
</div></section>'''

src = (ROOT / "features.html").read_text()
main = re.search(r"<main>.*?</main>", src, re.S)
page = src.replace(main.group(0), "<main>\n" + body + "\n</main>")
page = page.replace("<title>Features | Digibook</title>", "<title>Plans and prices | Digibook</title>")
desc = "Digibook plans and prices for Windows. Free until 30 April 2027, then Single and Multi plans in the Microsoft Store."
desc_old = re.search(r'<meta name="description" content="[^"]*">', page).group(0)
page = page.replace(desc_old, f'<meta name="description" content="{desc}">')
page = page.replace('content="Features | Digibook"', 'content="Plans and prices | Digibook"')
page = re.sub(r'content="Billing, GST[^"]*"', f'content="{desc}"', page)
page = page.replace(SITE + "features.html", SITE + "plans.html")
page = page.replace('<a href="features.html" aria-current="page">Features</a>', '<a href="features.html">Features</a>')
page = page.replace('<a href="plans.html">Plans</a>', '<a href="plans.html" aria-current="page">Plans</a>', 1)
page = page.replace("</body>", """
<script>
(function () {
  var cards = document.querySelectorAll(".plan");
  var counts = document.querySelectorAll(".count");
  function fmt(n) { return "\u20b9" + n.toLocaleString("en-IN"); }
  function run(card) {
    card.classList.add("in");
    var c = card.querySelector(".count");
    var to = +c.getAttribute("data-to");
    var t0 = null;
    function step(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, (t - t0) / 1100);
      c.textContent = fmt(Math.round(to * (1 - Math.pow(1 - k, 3))));
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window);
  if (still) { cards.forEach(function (c) { c.classList.add("in", "still"); }); return; }
  counts.forEach(function (c) { c.textContent = fmt(0); });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } });
  }, { threshold: 0.35 });
  cards.forEach(function (c) { io.observe(c); });
})();
(function () {
  var btns = document.querySelectorAll(".plan-need button");
  var cards = document.querySelectorAll(".plan");
  btns.forEach(function (b) {
    b.addEventListener("click", function () {
      var need = b.getAttribute("data-need");
      btns.forEach(function (x) { var on = x === b; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on ? "true" : "false"); });
      cards.forEach(function (c) { c.classList.toggle("plan--best", c.getAttribute("data-plan") === need); });
    });
  });
  if (/Windows/i.test(navigator.userAgent)) {
    document.querySelectorAll(".plan-btn").forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        var web = a.getAttribute("href");
        var left = false;
        window.addEventListener("blur", function () { left = true; }, { once: true });
        window.location.href = a.getAttribute("data-app");
        setTimeout(function () { if (!left && !document.hidden) window.location.href = web; }, 1800);
      });
    });
  }
})();
</script>
</body>""", 1)
(ROOT / "plans.html").write_text(page)
