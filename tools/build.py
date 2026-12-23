import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "Digibook"
SITE = "https://arunkaushikdev.github.io/digibook-site/"

def form(fid, compact=False):
    biz = ["Pharmacy / medical store", "Distributor / stockist", "Wholesale", "Retail shop", "Manufacturer", "Other"]
    cur = ["MARG", "Tally", "Busy", "Excel or register", "Another software", "No software yet"]
    opts = lambda xs: "".join(f'<option>{x}</option>' for x in xs)
    return f'''<form data-lead novalidate id="{fid}">
  <div class="form-grid">
    <div class="field" data-name="your name"><label for="{fid}-name">Your name</label><input id="{fid}-name" name="name" autocomplete="name" required><span class="msg"></span></div>
    <div class="field" data-name="your shop or company name"><label for="{fid}-biz">Shop or company</label><input id="{fid}-biz" name="business" autocomplete="organization" required><span class="msg"></span></div>
    <div class="field" data-name="a mobile number"><label for="{fid}-phone">Mobile number</label><input id="{fid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required><span class="msg"></span></div>
    <div class="field" data-name="your email"><label for="{fid}-email">Email</label><input id="{fid}-email" name="email" type="email" autocomplete="email" required><span class="msg"></span></div>
    <div class="field" data-name="your city"><label for="{fid}-city">City</label><input id="{fid}-city" name="city" autocomplete="address-level2"><span class="msg"></span></div>
    <div class="field" data-name="business type"><label for="{fid}-type">Type of business</label><select id="{fid}-type" name="business_type">{opts(biz)}</select><span class="msg"></span></div>
    <div class="field full" data-name="current software"><label for="{fid}-cur">What do you use for billing today? <span class="opt">(optional)</span></label><select id="{fid}-cur" name="current_software">{opts(cur)}</select><span class="msg"></span></div>
    <div class="field full" data-name="a message"><label for="{fid}-msg">Anything we should know? <span class="opt">(optional)</span></label><textarea id="{fid}-msg" name="message" placeholder="Number of bills a day, godowns, special reports you need..."></textarea><span class="msg"></span></div>
    <div class="hp" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></div>
  </div>
  <div class="form-status" role="status" aria-live="polite"></div>
  <div class="form-actions" style="margin-top:16px"><button class="btn green" type="submit">Request access</button><small>We reply within one working day.</small></div>
</form>'''

NAV = [("index.html", "Home"), ("features.html", "Features"), ("plans.html", "Plans")]

def page(fname, title, desc, body, extra_head=""):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta name="theme-color" content="#f2f5f3">
<link rel="canonical" href="{SITE}{"" if fname == "index.html" else fname}">
<meta property="og:url" content="{SITE}{"" if fname == "index.html" else fname}"><meta property="og:site_name" content="{NAME}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{extra_head}</head>
<body>
<header class="site-head"><div class="wrap">
  <a class="brand" href="index.html"><span class="brand-mark">D</span>{NAME}</a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Main">{nav}<a class="btn sm" href="contact.html" data-demo style="color:#fff;border-bottom:1.5px solid var(--ink)">Get early access</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="site-foot"><div class="wrap">
  <div><a class="brand" href="index.html"><span class="brand-mark">D</span>{NAME}</a><p style="margin-top:12px;max-width:38ch">Stock aur GST, dono aasaan. GST billing and stock app for Indian shops and distributors, on your own phone.</p></div>
  <div><h4>Product</h4><ul><li><a href="features.html">Features</a></li><li><a href="features.html#pharma">For pharmacies</a></li><li><a href="contact.html">Get early access</a></li></ul></div>
  <div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="contact.html">Contact</a></li><li><a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a></li></ul></div>
  <div><h4>Legal</h4><ul><li><a href="privacy.html">Privacy Policy</a></li><li><a href="terms.html">Terms of Use</a></li><li><a href="terms.html#refunds">Refunds and cancellation</a></li></ul></div>
  <div class="legal">&copy; 2026 {NAME}, a product of Arun Datt Kaushik. All product names and trademarks belong to their owners. <a href="privacy.html">Privacy</a> &middot; <a href="terms.html">Terms</a></div>
</div></footer>
<div class="m-cta"><a class="btn green" href="contact.html" data-demo>Get early access</a></div>
<dialog id="demo-dialog" aria-labelledby="dlg-title">
  <div class="dlg-top"><div><h2 id="dlg-title">Get early access</h2><p>Tell us about your shop. We will send you the app and show you how it fits your business.</p></div><button class="close" aria-label="Close" type="button">&times;</button></div>
  <div class="dlg-body">{form("demo")}</div>
</dialog>
<script src="assets/site.js" defer></script>
<script src="assets/motion.js" defer></script>
</body>
</html>'''
    (ROOT / fname).write_text(html)

bill = '''<div class="bill" aria-label="Sample GST tax invoice">
  <div class="bill-top"><div><strong>Sharma Medical Store</strong><span>Tax Invoice SALE-00418 &middot; 11 Nov 2026</span></div><span class="bill-tag">Local sale &middot; GST 12%</span></div>
  <table><thead><tr><th>Item</th><th>Batch / Exp</th><th class="r">Qty</th><th class="r">Amount</th></tr></thead><tbody>
    <tr style="--i:0"><td>Paracetamol 500mg<span class="sub">HSN 3004</span></td><td>B2291 &middot; 08/27</td><td class="r num">10</td><td class="r num">&#8377;312.00</td></tr>
    <tr style="--i:1"><td>Azithromycin 250mg<span class="sub">HSN 3004 &middot; Sch H</span></td><td>AZ118 &middot; <span class="exp-soon">02/27</span></td><td class="r num">6</td><td class="r num">&#8377;468.00</td></tr>
    <tr style="--i:2"><td>ORS Powder<span class="sub">HSN 3004</span></td><td>OR771 &middot; 11/27</td><td class="r num">12</td><td class="r num">&#8377;216.00</td></tr>
    <tr style="--i:3"><td>Cetirizine 10mg<span class="sub">HSN 3004</span></td><td>CT405 &middot; 05/28</td><td class="r num">20</td><td class="r num">&#8377;180.00</td></tr>
  </tbody></table>
  <div class="bill-foot">
    <div style="--j:0"><span>Taxable value</span><span class="num">&#8377;1,176.00</span></div>
    <div style="--j:1"><span>SGST 6% + CGST 6%</span><span class="num">&#8377;141.12</span></div>
    <div class="total" style="--j:2"><span>Invoice total</span><span class="num">&#8377;1,317.00</span></div>
  </div>
  <div class="stamp" aria-hidden="true">SAVED</div>
</div>'''

home = f'''<section class="hero"><div class="wrap">
  <div class="hero-copy">
    <h1>Billing, stock and GST for your counter.</h1>
    <p class="lead">{NAME} is an Android app for pharmacies, distributors and shops. Bill in a few taps, keep stock and accounts straight, and keep every record on your own phone.</p>
    <div class="hero-cta"><a class="btn green" href="contact.html" data-demo>Get early access</a><a class="btn ghost" href="features.html">See all features</a></div>
    <p class="hero-note">Works without internet. Your data stays on your phone.</p>
  </div>
  <div class="bill-wrap">{bill}
    <div class="bill-tabs" role="group" aria-label="Sample bills">
      <button type="button" class="on" aria-selected="true">Pharmacy</button><button type="button" aria-selected="false">Retail</button><button type="button" aria-selected="false">Distributor</button>
    </div>
  </div>
</div></section>

<section class="proof"><div class="wrap">
  <div><b>GST ready</b><span>CGST, SGST and IGST on every bill</span></div>
  <div><b>Batch and expiry</b><span>First-expiry-first-out selling</span></div>
  <div><b>Phone first</b><span>Bill from the counter, in a few taps</span></div>
  <div><b>Offline</b><span>No cloud account, no lost internet</span></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><h2>Everything a shop runs on, in one program</h2><p class="lead">From the first sale of the day to the GST return at month end.</p></div>
  <div class="rows">
    <div class="row"><div class="intro"><h3>Sell</h3><p>Fast bills with the right tax and the right batch.</p></div>
      <ul><li>Sale bills, quotations, orders and delivery challans</li><li>Sales types for local and central GST slabs</li><li>Party history on screen while you bill</li><li>Credit and debit notes, sale and purchase returns</li></ul></div>
    <div class="row"><div class="intro"><h3>Buy and stock</h3><p>Know what you hold, where, and until when.</p></div>
      <ul><li>Purchase entry with batch, expiry, MRP and rates</li><li>Godowns and stock transfers</li><li>Stock adjustment, re-order and minimum stock</li><li>Barcode labels and item master with HSN</li></ul></div>
    <div class="row"><div class="intro"><h3>Accounts</h3><p>Ledgers that match how your CA works.</p></div>
      <ul><li>Ledger master with bill-wise opening balances</li><li>Receipts, payments, cash and bank books</li><li>Expenses, contra, journal and cheques</li><li>Bank reconciliation, TDS and TCS</li></ul></div>
    <div class="row"><div class="intro"><h3>Report</h3><p>Numbers you can hand over as they are.</p></div>
      <ul><li>GSTR-1 and GSTR-3B for filing, e-invoice register</li><li>Outstanding, party statements and ageing</li><li>Stock status and expiry reports</li><li>Profit and loss, sales and purchase books</li></ul></div>
  </div>
  <p style="margin-top:28px"><a class="btn ghost" href="features.html">Explore every feature</a></p>
</div></section>

<section class="sec tint" id="pharma"><div class="wrap split">
  <div class="copy">
    <h2>Made for chemists who cannot afford an expired strip</h2>
    <p class="lead">Every batch carries its expiry. The bill picks the earliest-expiring stock first, and warns you before you sell something risky.</p>
    <ul class="checks">
      <li><b>First-expiry-first-out</b> batch selection on every sale</li>
      <li><b>Expired and near-expiry batches</b> are marked in red and amber</li>
      <li><b>Schedule H, H1 and narcotic</b> items flagged, with doctor and patient details on the bill</li>
      <li><b>Party-wise control</b> over which scheduled drugs a customer may be billed</li>
    </ul>
  </div>
  <div class="panel" aria-label="Batch picker example">
    <div class="panel-head"><span>Batches for Azithromycin 250mg</span><span class="num" style="font-weight:400;color:var(--ink-2)">Stock 94</span></div>
    <table><thead><tr><th>Batch</th><th>Expiry</th><th class="r">Qty</th><th class="r">MRP</th></tr></thead><tbody>
      <tr><td>AZ099 <span class="pill bad">Expired</span></td><td class="num">12/26</td><td class="r num">8</td><td class="r num">&#8377;81</td></tr>
      <tr><td>AZ118 <span class="pill warn">Under 90 days</span></td><td class="num">02/27</td><td class="r num">34</td><td class="r num">&#8377;78</td></tr>
      <tr><td>AZ204 <span class="pill ok">Next to sell</span></td><td class="num">09/27</td><td class="r num">52</td><td class="r num">&#8377;78</td></tr>
    </tbody></table>
  </div>
</div></section>

<section class="sec"><div class="wrap split">
  <div class="panel" aria-label="Ledger example">
    <div class="panel-head"><span>Ledger: Gupta Medical Hall</span><span class="pill info">Credit limit &#8377;50,000</span></div>
    <div class="credit"><div class="credit-row"><span>Credit used</span><b class="num"><span class="credit-used">&#8377;16,370</span> of &#8377;50,000</b></div><div class="credit-bar"><i></i></div></div>
    <table><thead><tr><th>Bill</th><th>Date</th><th class="r">Days</th><th class="r">Balance</th></tr></thead><tbody>
      <tr><td>SALE-00377</td><td class="num">14 Oct</td><td class="r num">28</td><td class="r num">&#8377;8,420 Dr</td></tr>
      <tr><td>SALE-00402</td><td class="num">02 Nov</td><td class="r num">9</td><td class="r num">&#8377;12,950 Dr</td></tr>
      <tr><td>RCPT-0091</td><td class="num">06 Nov</td><td class="r num">5</td><td class="r num">&#8377;5,000 Cr</td></tr>
    </tbody></table>
  </div>
  <div class="copy">
    <h2>Know who owes you, before you bill</h2>
    <p class="lead">Open a party and see balance, due amount, last sale, last receipt and pending bills. Set credit limits and credit days once, and billing respects them.</p>
    <div class="kbd-line"><span>Credit limit</span><span>Credit days</span><span>Bill-wise dues</span></div>
  </div>
</div></section>

<section class="sec tint"><div class="wrap">
  <div class="sec-head"><h2>Fits the way your shop works</h2></div>
  <div class="segs">
    <div class="seg"><h3>Pharmacies</h3><p>Batch, expiry, schedule drugs and prescription details, built in.</p></div>
    <div class="seg"><h3>Distributors and wholesalers</h3><p>Party-wise rates, schemes, credit control and bill-wise outstanding.</p></div>
    <div class="seg"><h3>Retail shops</h3><p>Quick POS billing, barcode labels and simple stock counts.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap split">
  <div class="copy">
    <h2>Your data stays with you</h2>
    <p class="lead">{NAME} stores everything on your phone. There is no cloud account to sign up for, no outage that stops billing, and nobody else reads your sales.</p>
  </div>
  <ul class="checks">
    <li><b>Works offline</b>, so a day without internet still ends with all bills saved</li>
    <li><b>Staff logins with PIN</b> and roles: owner, accountant, salesman, store keeper, viewer</li>
    <li><b>Backups</b> you control, saved to the place you choose</li>
    <li><b>Restore</b> a backup on a new phone and carry on</li>
  </ul>
</div></section>

<section class="sec tint"><div class="wrap split">
  <div class="copy">
    <h2>Free to start, no ads until 30 April 2027</h2>
    <p class="lead">Use {NAME} with no ads until 30 April 2027. After that it stays free with ads, and an ad-free subscription is one tap away.</p>
  </div>
  <ul class="checks">
    <li><b>No ads</b> until 30 April 2027</li>
    <li><b>Free with ads</b> after that, with every feature still available</li>
    <li><b>Ad-free subscription</b>, monthly or yearly, billed through Google Play</li>
  </ul>
</div></section>

<section class="sec cta"><div class="wrap">
  <div><h2>See it on your own kind of business</h2><p>Ask for early access. Tell us about your shop and we will show you how your bills look here.</p></div>
  <a class="btn" href="contact.html" data-demo>Get early access</a>
</div></section>'''
page("index.html", f"{NAME}: GST invoice billing, stock and accounts for Indian shops", "Android app for pharmacies, distributors and shops: GST billing, batch and expiry, ledgers and reports. Works offline, data stays on your phone.", home)

def feat(title, intro, items, anchor=""):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'<div class="row"{f" id=\"{anchor}\"" if anchor else ""}><div class="intro"><h3>{title}</h3><p>{intro}</p></div><ul>{lis}</ul></div>'

features = f'''<section class="hero" style="padding-bottom:40px"><div class="wrap" style="grid-template-columns:1fr"><div class="hero-copy">
  <h1 style="font-size:clamp(38px,5.5vw,64px)">Every feature, in plain words</h1>
  <p class="lead">What {NAME} does today, grouped by the job you are doing.</p>
</div></div></section>
<section class="sec" style="padding-top:24px"><div class="wrap"><div class="rows">
{feat("Billing", "The counter screen, built for speed.", ["Sale bills with item search, batch picker and live stock", "Purchase bills and returns", "Quotations, sale orders and delivery challans", "Credit notes and debit notes against the original bill", "Export bills as PDF, Excel or CSV, with your own template", "Round-off on the final amount"])}
{feat("GST and tax", "Right tax on every line, ready for your CA.", ["CGST and SGST for local sales, IGST for central sales", "Sales types with a tax slab per bill, plus item-wise HSN tax", "GSTIN, place of supply and state-wise tax handling", "TDS and TCS on bills", "GSTR-1 and GSTR-3B as portal-ready JSON", "E-invoice register"])}
{feat("Pharmacy tools", "For stores where expiry and schedules matter.", ["Batch-wise stock with expiry and MRP", "First-expiry-first-out batch selection", "Expired and near-expiry batches highlighted", "Schedule H, H1 and narcotic flags on items", "Doctor, patient and prescription number on the bill", "Party-wise rules on which scheduled drugs can be sold"], "pharma")}
{feat("Items and stock", "Know exactly what is on the shelf.", ["Item master with HSN, packing, unit, rack, company and salt", "Rate A, B and C, purchase rate, MRP and minimum margin", "Minimum, maximum and re-order levels", "Godowns, stock transfers and stock adjustment", "Barcode labels", "Free-quantity and discount schemes"])}
{feat("Parties and ledgers", "Customers and suppliers, with their full story.", ["Create ledger with address, GST, licence and credit details", "Bill-wise opening balances", "Credit limit and credit days", "Party statements with balance and pending bills", "Bill tagging by route or salesman"])}
{feat("Accounts", "Daily books without a separate accounting package.", ["Receipts and payments against bills", "Cash book and bank book", "Expenses, contra, journal and cheque register", "Bank reconciliation", "Party statements and outstanding", "Profit and loss"])}
{feat("Reports", "Open a report and get your answer.", ["Sales and purchase books", "Stock status and expiry reports", "Outstanding and ageing by party", "Profit and loss", "Re-order list", "Export the numbers you need as PDF, Excel or CSV"])}
{feat("Control and safety", "Your shop, your rules.", ["Staff users with PIN sign-in", "Roles: owner, accountant, salesman, store keeper, viewer", "Each role sees and does only what it is allowed to", "Backup and restore", "Several companies in one app", "Reminders for stock, dues and expiry"])}
</div></div></section>
<section class="sec cta"><div class="wrap">
  <div><h2>Missing something you need?</h2><p>Tell us through the contact form. If your shop needs a report or a flow we do not have, we want to know.</p></div>
  <a class="btn" href="contact.html" data-demo>Get early access</a>
</div></section>'''
page("features.html", f"Features | {NAME}", "Billing, GST, batch and expiry, godowns, ledgers, reports and staff roles. See everything Digibook does.", features)

about = f'''<section class="hero" style="padding-bottom:32px"><div class="wrap" style="grid-template-columns:1fr"><div class="hero-copy">
  <h1 style="font-size:clamp(38px,5.5vw,64px)">Software that thinks like a shopkeeper</h1>
  <p class="lead">We build {NAME} for the people who run Indian counters: chemists, stockists, wholesalers and retailers.</p>
</div></div></section>
<section class="sec" style="padding-top:24px"><div class="wrap split" style="align-items:start">
  <div class="prose">
    <p>Most billing software for Indian shops grew up on the desktop, and the best of it taught a generation of shopkeepers how a proper bill, ledger and stock book work. We kept what works: the flows, the terms and the accounts your CA already knows.</p>
    <p>Then we built it for the phone in your pocket, with a clear screen, fast search, and a design that does not make a new employee afraid of the software.</p>
    <p><strong>You should own your records.</strong> {NAME} keeps your data on your own phone, so it keeps working when the internet does not, and nobody can switch it off.</p>
    <p>We are an independent team. When you tell us something is missing, we want to hear it.</p>
  </div>
  <div class="facts" style="grid-template-columns:1fr">
    <div><b>Built for Indian GST</b><p>CGST, SGST and IGST, HSN codes, place of supply, TDS and TCS.</p></div>
    <div><b>Built for the phone</b><p>Big tap targets and quick search, so billing never waits.</p></div>
    <div><b>Your data, your phone</b><p>Offline by design, with backups you control.</p></div>
    <div><b>Direct support</b><p>Talk to the people who build it.</p></div>
  </div>
</div></section>
<section class="sec cta"><div class="wrap">
  <div><h2>Let's talk about your shop</h2><p>Tell us what you sell and what you use today. We will show you the app on your kind of bills.</p></div>
  <a class="btn" href="contact.html" data-demo>Get early access</a>
</div></section>'''
page("about.html", f"About us | {NAME}", "Digibook is a GST billing, stock and accounts app built for Indian chemists, distributors and shops.", about)

contact = f'''<section class="sec" style="padding-top:clamp(40px,6vw,80px)"><div class="wrap contact-grid">
  <div class="contact-side">
    <h1 style="font-size:clamp(38px,5vw,60px)">Get early access</h1>
    <p class="lead">Share a few details and we will reply within one working day with the app and a walk-through.</p>
    <dl>
      <div><dt>Email</dt><dd><a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a></dd></div>
      <div><dt>What happens next</dt><dd>We write back, ask about your shop, and show the app with your kind of bills. No payment, no pressure.</dd></div>
      <div><dt>Switching from MARG, Tally or Busy?</dt><dd>Say so in the form. We will tell you what we can bring across.</dd></div>
    </dl>
  </div>
  <div class="form-card">{form("contact")}</div>
</div></section>'''
page("contact.html", f"Contact | {NAME}", "Get early access to Digibook. Share your shop details and we will reply within one working day.", contact)


def legal(fname, title, desc, heading, updated, sections):
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in sections)
    body = "".join(f'<section id="{i}"><h2>{t}</h2>{b}</section>' for i, t, b in sections)
    html = f"""<section class="sec plain" style="padding-top:clamp(40px,6vw,80px)"><div class="wrap">
  <div class="legal-head"><h1 style="font-size:clamp(36px,5vw,56px)">{heading}</h1><p class="lead" style="font-size:16px">Last updated {updated}</p></div>
  <div class="legal-grid">
    <nav class="legal-toc" aria-label="On this page"><b>On this page</b><ol>{toc}</ol></nav>
    <article class="legal-body">{body}</article>
  </div>
</div></section>"""
    page(fname, title, desc, html)

UPDATED = "24 December 2026"
PRIVACY = [
 ("who", "Who we are", """<p>{NAME} (GST Invoice Billing - Digibook) is a billing, stock and accounts app for Android phones and for Windows PCs (the {NAME} desktop app, distributed through the Microsoft Store), made by Arun Datt Kaushik ("we", "us"). This policy covers the {NAME} Android app, the {NAME} desktop app and this website.</p>
 <p>Questions or requests about your data: <a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a>.</p>"""),
 ("short", "The short version", """<ul>
 <li>Your business data (items, parties, bills, ledgers, reports) is stored <strong>on your own phone or PC</strong>. We do not receive it, and we cannot read it.</li>
 <li>There is no account to create and no {NAME} server that holds your data.</li>
 <li>When ads are shown in the Android app, they are served by Google AdMob, which may use your device's advertising ID. The Windows desktop app shows no ads.</li>
 <li>If you choose to back up to Google Drive, the backup goes straight from your phone or PC to <strong>your own Google Drive</strong>. It never passes through us. This is off until you sign in with Google. See <a href="#drive">Backup to your Google Drive</a>.</li>
 <li>If you choose to connect your phone or several PCs to a Main PC, they talk to each other directly over your shop Wi-Fi or LAN. Nothing goes through our servers. This is off until you turn it on.</li>
 <li>If you fill a form on this website, we receive what you type, and we use it to contact you about {NAME}.</li>
 <li>We do not sell personal data.</li>
 <li>Because we never hold your business data, you are responsible for keeping backups. See the <a href=\"terms.html#data-declaration\">data declaration</a> in the Terms of use.</li></ul>"""),
 ("app", "Data in the app", """<p>Everything you enter in {NAME} is saved in a database on your phone: company details, items and stock, parties and ledgers, sale and purchase bills, GSTIN, PAN, licence numbers, staff users, and reports. This stays on that phone.</p>
 <ul><li><strong>Backups.</strong> A backup is a file you create and then share or save wherever you choose, for example to another app. You can also back up to your own Google Drive from inside Digibook, as described in <a href="#drive">Backup to your Google Drive</a>. We never see a backup either way.</li>
 <li><strong>Restore.</strong> Restoring reads a backup file you pick on your phone.</li>
 <li><strong>Staff PINs.</strong> PINs are stored on your phone as a one-way hash. We cannot recover a forgotten PIN for you.</li>
 <li><strong>Export and printing.</strong> PDF, Excel and CSV files you create stay where you save or share them.</li>
 <li><strong>Reminders.</strong> Notifications about stock, dues and expiry are created on your phone. They do not use a push service.</li>
 <li><strong>Connecting to a Main PC (optional).</strong> If you connect the phone to your shop's Main PC, the data you see and enter is kept on the Main PC instead of on the phone while you are connected. See <a href="#lan">Using your phone and several PCs on your shop network</a>.</li></ul>
 <p>Because we do not hold your business data, you are responsible for keeping your phone and backups safe. See the <a href="terms.html#your-data">Terms of Use</a>.</p>"""),
 ("desktop", "The Windows desktop app", """<p>The {NAME} desktop app is installed from the Microsoft Store and works the same way as the Android app: it has no account and no {NAME} server.</p>
 <ul><li><strong>Where data is kept.</strong> Your company data is saved in a database in the app's private folder on your PC. We do not receive it and cannot read it.</li>
 <li><strong>Backups.</strong> A backup is a file you create and save where you choose, or a backup you send to your own Google Drive. We never see either. See <a href="#drive">Backup to your Google Drive</a>.</li>
 <li><strong>Staff PINs.</strong> PINs are stored on your PC as a one-way hash. We cannot recover a forgotten PIN.</li>
 <li><strong>No ads, no analytics.</strong> The desktop app shows no ads and sends no usage analytics or crash reports to us.</li>
 <li><strong>Internet.</strong> The desktop app works offline. It goes online so the Microsoft Store can confirm your trial or subscription, and only if you use Google Drive backup, to talk to Google Drive.</li></ul>"""),
 ("lan", "Using your phone and several PCs on your shop network", """<p>If you use more than one device, you can choose one PC as the <strong>Main PC</strong> that holds the data and connect other PCs, and the Android app, to it as <strong>Clients</strong>. This is off until you turn it on in Settings on the Main PC, and the phone connects only when you choose Connect to my Main PC on the first screen, or Main PC (LAN) in the app, and pair it.</p>
 <ul><li><strong>Local only.</strong> Client PCs and phones reach the Main PC directly over your local network (shop Wi-Fi or LAN). Your business data does not pass through us or any cloud service.</li>
 <li><strong>What happens on the phone.</strong> The phone is only ever a Client, never the Main PC. While it is connected, everything you view, add or change in the app is read from and saved on the Main PC. The phone's own data is not changed, not copied to the Main PC and not merged with it. When you disconnect, the app goes back to the data stored on the phone. The app shows when it is connected, and shows an Offline notice if it loses the Main PC. Files you export, print, share or back up from the phone are saved where you choose.</li>
 <li><strong>What the phone keeps.</strong> After pairing, the phone stores the Main PC's name and network address, a device token the Main PC gave it, and a random ID for this install. It sends the phone's make and model so you can recognise it in the Main PC's device list. Disconnecting removes the saved link from the phone.</li>
 <li><strong>Finding the Main PC.</strong> The Find Main PC button sends a short message to every device on your local Wi-Fi (UDP port 47821) and listens for a reply. Digibook Main PCs answer with their name. You can also type the Main PC's address instead.</li>
 <li><strong>Pairing.</strong> A Client PC or phone pairs once using a six-digit code shown on the Main PC. The code works once and expires after 10 minutes. After pairing, the Main PC stores only a hashed device token, the device name and when it last connected. You can remove a device at any time.</li>
 <li><strong>Plain HTTP.</strong> Traffic between your PCs and phones on the network is not encrypted, so anyone on the same network who can capture it may be able to read it. The phone connects only to the Main PC address you enter or pick when you pair, but the app does not itself stop you from entering an address outside your network, so enter only your own Main PC's address. Use this feature only on a network you trust, such as your own shop router with a strong Wi-Fi password, and not on public or shared Wi-Fi.</li>
 <li><strong>Windows Firewall.</strong> Windows may ask you to allow {NAME} on private networks when you turn on the Main PC. The app listens on TCP port 47820 and uses UDP port 47821 to find the Main PC.</li>
 <li><strong>Each person signs in separately.</strong> Every PC keeps its own staff sign-in, and the Main PC enforces the same rules for every device. The Main PC's licence decides whether a connected phone can add or change entries.</li>
 <li><strong>Removing a device.</strong> If you remove a phone or PC on the Main PC, it loses access immediately and the app tells the person using it.</li></ul>"""),
 ("drive", "Backup to your Google Drive", """<div class="decl"><p><strong>Optional, and off until you sign in with Google.</strong> Your backup goes straight from your phone or PC to your own Google Drive. It never passes through us, and we cannot see it.</p>
 <ul><li><strong>What we ask Google for.</strong> One permission, to use the app's own hidden storage folder in your Google Drive (the Drive "app data" scope). Digibook cannot see, list or open any other file or folder in your Drive. We also read your Google email address, only to show which account is connected.</li>
 <li><strong>What is sent.</strong> A copy of the company you choose to back up, saved to that folder. Restoring downloads it back to your phone or PC.</li>
 <li><strong>Backup password.</strong> You can lock a backup with a password, and it is encrypted on your device before it is uploaded. We cannot recover the password, and nobody can open that backup without it. A backup saved without a password is a plain copy of your database, so anyone who can open your Google account could read it.</li>
 <li><strong>What stays on your device.</strong> The email address of the connected account and the sign-in that lets the app reach your Drive. On Windows these are kept encrypted with Windows secure storage, and on Android the sign-in is held by Google Play services. Signing out removes them from the app. The Windows app also withdraws the permission at Google when you sign out. On Android you can withdraw it in your Google Account.</li>
 <li><strong>Your Drive space and Google's rules.</strong> Backups use your own Google Drive storage and are handled by Google under the <a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a>. We never receive them.</li>
 <li><strong>Deleting backups.</strong> The Windows app can delete a backup from the list. On Android, or any time, you can remove the Digibook backups under Manage apps in Google Drive settings, or withdraw access in your Google Account under Security, then Third-party access.</li></ul>
 <p>Digibook's use and transfer to any other app of information received from Google APIs will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy" rel="noopener">Google API Services User Data Policy</a>, including the Limited Use requirements. We use the Drive permission only to save and restore your backups. We do not use it for ads, we do not share it, and no person at Digibook reads it.</p></div>"""),
 ("ads", "Ads", """<p>The Windows desktop app shows no ads. In the Android app, no ads are shown until 30 April 2027. After that, the free version shows banner ads served by Google AdMob. The app asks for non-personalised ads only. To show and measure ads, Google may collect your device's advertising ID, IP address, device and app information, and ad interactions, under <a href="https://policies.google.com/privacy">Google's privacy policy</a>. You can reset your advertising ID or opt out of ad personalisation in your phone's Android settings. Ads are not shown while you have an active ad-free subscription.</p>
 <p>We do not give AdMob any of your business data.</p>"""),
 ("buying", "Subscription and payments", """<p><strong>Android.</strong> The ad-free subscription is bought and billed through Google Play. Google collects and processes your payment details under its own policies. We never see or store your card number, UPI PIN or bank password. The app asks Google Play whether your subscription is active so that it can stop showing ads. It also asks Google Play whether a newer version of the app is available and, if you agree, installs it through Google Play. Google handles this under its own policies, and we do not receive any data from it.</p>
 <p><strong>Windows.</strong> The desktop app is free until 30 April 2027. After that a subscription bought through the Microsoft Store is needed to keep adding and changing entries. Microsoft collects and processes your payment details under its own policies, and we never see them. The desktop app asks the Microsoft Store whether your subscription is active. Your last-seen date, used to catch a clock set backwards, is kept in the app's folder on your PC and is not sent to us.</p>
 <p>We do not keep a record of your purchase on any server of ours.</p>"""),
 ("permissions", "Permissions the app asks for", """<ul><li><strong>Internet and network state.</strong> Used for ads, for checking your subscription with Google Play, for the optional Google Drive backup, for checking whether a newer version is available on Google Play, and for the optional Main PC connection. The rest of the app works offline.</li>
 <li><strong>Notifications and reminders.</strong> Used to show reminders on your phone. The notification component we use also lists these Android permissions: run after the phone restarts, keep the phone awake briefly to show a reminder, vibrate, run a foreground service, schedule exact alarms and read Do Not Disturb settings. Our reminders are scheduled without exact alarms, and none of these send any data to us.</li>
 <li><strong>Advertising ID.</strong> The ads component uses Android's advertising ID, as described under Ads.</li>
 <li><strong>Files.</strong> Used when you choose a backup to restore or save an export. The app reads only the file you pick.</li>
 <li><strong>Wi-Fi and local network.</strong> Used only if you connect the phone to a Main PC, to find it and talk to it on your Wi-Fi. On Android the app reads the Wi-Fi state and briefly allows multicast so that discovery works. It does not use your location or read your Wi-Fi name. The app's network settings allow plain, unencrypted (HTTP) connections, because the Main PC connection uses them. This permission is not limited to local addresses, so only enter or choose the address of your own Main PC on your own network. Ads and Google Play use encrypted connections.</li></ul>
 <p>On Windows the desktop app asks for no special permissions. It uses the local network only when you turn on the Main PC or Client PC feature.</p>"""),
 ("website", "This website", """<ul><li><strong>Forms.</strong> When you ask for early access or contact us, we receive the details you enter: name, shop or company, mobile number, email, city, business type, the software you use today, and your message. The form is delivered to us as email through FormSubmit, a form-handling service. We use the details only to reply to you and follow up about {NAME}.</li>
 <li><strong>Fonts.</strong> Pages load a font from Google Fonts. Google receives your IP address and browser details when it serves the font.</li>
 <li><strong>Hosting.</strong> The site is hosted on GitHub Pages. GitHub may keep standard server logs such as IP addresses.</li>
 <li><strong>Cookies and analytics.</strong> The site does not set cookies and does not use analytics or advertising trackers.</li></ul>"""),
 ("use", "Why we use data, and our legal basis", """<p>We use the personal data we receive, such as website form details and emails you send us, to reply to your enquiries, give support, and improve the product based on what you tell us. We process it because you gave it to us for these purposes, or because the law requires it, in line with the Digital Personal Data Protection Act, 2023 and other Indian law that applies.</p>"""),
 ("share", "Who we share data with", """<p>We share personal data only with the services that help us run {NAME}: the form service named above and our hosting provider. Ads and subscriptions are handled directly between you and Google (Android) or Microsoft (Windows), as described above. If you use Google Drive backup, your backups go to your own Google Drive and Google handles them under its own policy. We receive none of it. We may also disclose data if a court or authority lawfully requires it. We do not sell personal data.</p>"""),
 ("keep", "How long we keep it", """<p>Enquiry details: until your request is handled, and up to 24 months after if you may still become a user. Data on your own phone or PC stays until you delete it or uninstall the app. The link between a phone and a Main PC stays until you disconnect, remove the device or uninstall. Backups in your Google Drive stay until you delete them, and the Google sign-in kept on your device stays until you sign out or uninstall.</p>"""),
 ("security", "Security", """<p>Your data is stored in the app's private storage on your phone or PC, and you can lock the app with staff PINs. Keep your phone's or PC's own screen lock on, keep Windows updated, use the Main PC and phone connection only on a trusted network, set a password on backups you keep in Google Drive and keep your Google account secure, remove devices you no longer use, and keep backup files in a safe place. No system is perfectly secure, so we cannot promise absolute security, but we work to protect the data we handle.</p>"""),
 ("rights", "Your rights and choices", """<p>You can ask us to tell you what personal data we hold about you, correct it, or delete it, and you can withdraw consent for things like follow-up emails at any time. Write to <a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a> from the email address you used. We aim to reply within 30 days. If you are not satisfied with our answer, you may complain to the Data Protection Board of India once it is operational.</p>
 <p>To delete the data in the app, clear the app's storage or uninstall it. Backups you saved to Google Drive stay in your Drive until you delete them, as described in <a href="#drive">Backup to your Google Drive</a>. On Windows, uninstalling the desktop app from Settings removes its data folder. Remember to keep a backup first if you still need your records.</p>"""),
 ("children", "Children", """<p>{NAME} is business software and is not meant for children. We do not knowingly collect personal data from anyone under 18.</p>"""),
 ("changes", "Changes to this policy", """<p>If we change this policy, we will update the date at the top. If a change is significant, we will also tell users inside the app.</p>"""),
 ("grievance", "Grievance contact", """<p>Arun Datt Kaushik, {NAME}<br>Email: <a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a></p>"""),
]
legal("privacy.html", f"Privacy Policy | {NAME}", f"What {NAME} collects, what stays on your phone or PC, and how your rights work.", "Privacy Policy", UPDATED, [(i, t, b.replace("{NAME}", NAME)) for i, t, b in PRIVACY])

TERMS = [
 ("agree", "Using these terms", """<p>These terms are an agreement between you and Arun Datt Kaushik, who offers {NAME} ("we", "us"). By installing or using the app or this website, you accept them. If you use {NAME} for a company, you confirm you can accept these terms for that company.</p>"""),
 ("what", "What {NAME} is", """<p>{NAME} is an app for Android and Windows for stock, billing, GST and accounts. It helps you prepare bills, records and reports. It is a tool: you decide what to enter and what to file.</p>"""),
 ("data-declaration", "Data declaration", """<div class="decl"><p><strong>We do not collect your business data.</strong> Your items, parties, bills, ledgers, stock, reports and backups stay on your own phone or PC, or on your own Main PC, or in your own Google Drive if you choose to back up there. They are never sent to us, and Digibook has no server that holds them. We cannot see, access, recover, restore or delete your data.</p><p>Because your data is never with us, you are fully responsible for it. We are not responsible or liable for any loss, damage, leak, wrong entry, corruption or misuse of data kept on your devices, backups (including backups in your Google Drive) or network, for data lost when a device is lost, reset or fails, or for any decision, tax filing, penalty or legal consequence that follows from the data you enter or the reports you produce. Please take regular backups and keep them somewhere safe.</p><p>The free Android version shows ads served by Google AdMob, and payments are handled by the Microsoft Store and Google Play, and backups you send to Google Drive are handled by Google. These providers handle information under their own policies, as explained in our <a href=\"privacy.html\">Privacy policy</a>. This declaration does not limit any responsibility that cannot be limited by law.</p></div>"""),
 ("licence", "Your licence", """<p>We grant you a non-exclusive, non-transferable right to use the app on your own devices for your own business, within the number of devices your plan allows. You may not copy, resell, rent, reverse-engineer, or remove ad or subscription checks from the app.</p>"""),
 ("free", "Free version and ads", """<p>{NAME} is free to use. On Android, no ads are shown until 30 April 2027. After that the free version shows ads. An ad-free subscription removes them. The Windows desktop app never shows ads.</p>"""),
 ("your-data", "Your data and your responsibility", """<p>Your business data belongs to you and is stored on your phone or, if you connect the phone to a Main PC, on that PC. We cannot see it, recover it, or restore it. You are responsible for:</p>
 <ul><li>taking regular backups, including of the Main PC if your phone or other PCs depend on it, and keeping them in a safe place;</li><li>keeping your phone, its screen lock, and staff PINs secure;</li><li>if you back up to Google Drive, keeping your Google account secure, remembering any backup password you set (we cannot recover it), and keeping enough Drive space. Google Drive is provided by Google under its own terms, and we are not responsible for its availability, its storage limits, or backups that Google removes or cannot return;</li><li>the accuracy of what you enter, including GST rates, HSN codes, party details and stock;</li><li>checking bills, reports and returns before you print, share, or file them, and following the tax, drug and other laws that apply to your business.</li></ul>
 <p>Features that flag schedule drugs, expiry, credit limits or tax mismatches are aids. They do not replace your own compliance duties.</p>"""),
 ("desktop", "Windows desktop app: trial, plans and read-only mode", """<p>The {NAME} desktop app is distributed only through the Microsoft Store.</p>
 <ul><li><strong>Free trial.</strong> {NAME} is free with all features until 30 April 2027. Changing the date on your PC does not extend the trial.</li>
 <li><strong>Plans.</strong> After the trial you need a subscription bought through the Microsoft Store. <strong>Single</strong> covers 1 PC. <strong>Multi</strong> covers up to 3 PCs connected to one Main PC. Each plan is sold monthly or yearly. The Microsoft Store ties a subscription to your Microsoft account, not to one PC, so the app limits how many PCs can share data, and the plan you buy is meant for the number of PCs it names. Using one plan on more PCs than it covers is not allowed. A <strong>Mobile</strong> add-on, which lets the Android app work with the desktop over your shop Wi-Fi, may be offered separately later. Prices are shown in the Microsoft Store before you buy, and may change for future purchases. See <a href=\"plans.html\">Plans and prices</a>; the price shown in the Store when you buy is the price that applies.</li>
 <li><strong>Read-only after the trial.</strong> If the trial ends and you have no active subscription, the app does not delete or lock your data. You can still open, view, search, print and export everything. Adding, editing and deleting entries is paused until you subscribe. If a paid subscription lapses there is a short grace period of a few days before this happens.</li>
 <li><strong>Several PCs and phones.</strong> The Main PC holds the data and Client PCs send their changes to it. The Android app can also connect to the Main PC as a Client over your shop Wi-Fi, and it uses the Main PC's data while connected. A phone you connect is subject to the Main PC's plan and licence: if the Main PC is read-only, so is the phone. The number of devices you can connect depends on your plan. You are responsible for the security of your network, because traffic between your PCs and phones on the local network is not encrypted. Do not use this feature on public or shared Wi-Fi, and remove devices that people who left your business were using.</li>
 <li><strong>Licence check.</strong> The app asks the Microsoft Store whether your subscription is active. It needs an internet connection now and then for this, and keeps working offline in between.</li>
 <li><strong>Your data and backups.</strong> The same responsibilities in "Your data and your responsibility" apply to your PC and to the Main PC. Back up the Main PC regularly, since Client PCs depend on it.</li></ul>"""),
 ("payments", "Subscription and payments", """<p>The ad-free subscription is sold monthly or yearly through Google Play. The price is shown in rupees in the app and on Google Play before you buy, and may change for future purchases. Taxes, including GST, are added where applicable. Google Play bills you and renews the subscription until you cancel it. Desktop subscriptions are sold and billed by the Microsoft Store in the same way, under Microsoft's terms.</p>"""),
 ("refunds", "Refunds and cancellation", """<p>You can cancel the subscription at any time from <strong>Subscriptions</strong> in Google Play. After you cancel, ads stay off until the end of the period you already paid for. Because payments are taken and refunded by Google, refunds follow Google Play's refund policy and are requested through Google Play.</p>
 <p><strong>Windows desktop.</strong> You can cancel a desktop subscription at any time from your Microsoft account's subscriptions page. Refunds for Microsoft Store purchases follow Microsoft's refund policy and are requested through the Microsoft Store. The free period is free, so nothing is charged during it. If your subscription ends, the app becomes read-only and your data stays on your PC.</p>
 <p> If you were charged by mistake or something did not work after you paid, write to <a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a> with your order details and we will help you with it. You can stop using {NAME} at any time.</p>"""),
 ("support", "Support and updates", """<p>We provide support by email. We may release updates that fix issues or add features, and some updates may be needed to keep ads and subscriptions working.</p>"""),
 ("ip", "Ownership", """<p>We own {NAME}, its design, and its code. You own your business data. Product names and trademarks of other companies belong to their owners, and we use them only to say what we work with.</p>"""),
 ("warranty", "No guarantee, and limit of liability", """<p>We work to make {NAME} accurate and reliable, but the app is provided "as is". We do not promise it will be error-free or always available, or that it fits every business's needs. To the extent the law allows, we are not liable for indirect or consequential loss, lost profits, lost data, penalties, or tax or legal consequences that result from using the app. Our total liability for any claim is limited to the fees you paid for the subscription in the 12 months before the claim.</p>
 <p>Nothing here limits liability that cannot be limited by law.</p>"""),
 ("ending", "Ending these terms", """<p>You can stop using {NAME} whenever you like. We may suspend access if you break these terms. After you uninstall the app, your data is removed from the phone or PC, so keep a backup if you need it.</p>"""),
 ("law", "Governing law", """<p>These terms follow the laws of India. Disputes will be handled by the courts that have jurisdiction in India. We would like to hear about a problem first, so please write to us and we will try to resolve it.</p>"""),
 ("changes", "Changes", """<p>We may update these terms. The date above shows the latest version. Using {NAME} after a change means you accept the updated terms.</p>"""),
 ("contact", "Contact", """<p>Arun Datt Kaushik, {NAME}<br>Email: <a href="mailto:arun.idevs@gmail.com">arun.idevs@gmail.com</a></p>"""),
]
legal("terms.html", f"Terms of Use | {NAME}", f"Terms for using {NAME} on Android and Windows: free trial, subscription, your data, refunds and support.", "Terms of Use", UPDATED, [(i, t.replace("{NAME}", NAME), b.replace("{NAME}", NAME)) for i, t, b in TERMS])

nf = '''<section class="sec"><div class="wrap" style="display:grid;gap:20px;justify-items:start"><h1>Page not found</h1><p class="lead">That address does not exist. Go back to the home page or see the features.</p><div class="hero-cta"><a class="btn green" href="index.html">Home</a><a class="btn ghost" href="features.html">Features</a></div></div></section>'''
page("404.html", f"Page not found | {NAME}", "Page not found.", nf)

(ROOT / "assets" / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#14213d"/><text x="16" y="21.5" font-family="Arial,sans-serif" font-weight="700" font-size="14" text-anchor="middle" fill="#fff">D</text><circle cx="26" cy="26" r="3" fill="#5fd1a8"/></svg>')
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + SITE + "sitemap.xml\n")
(ROOT / "sitemap.xml").write_text("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n" + "".join("  <url><loc>" + SITE + ("" if f == "index.html" else f) + "</loc></url>\n" for f in ["index.html", "features.html", "plans.html", "about.html", "contact.html", "privacy.html", "terms.html"]) + "</urlset>\n")
(ROOT / ".nojekyll").write_text("")
print("built")
