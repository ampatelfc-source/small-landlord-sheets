"""Builds the Small Landlord Sheets static site into ../site.
Edit config.json (site URL, buy link - currently Payhip) then run: python3 build_site.py"""
import json, os, shutil, html, datetime, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site")
CFG = json.load(open(os.path.join(HERE, "config.json")))
BASE = CFG["base_path"]          # e.g. "/small-landlord-sheets" for github.io project pages, "" for custom domain
SITE = CFG["site_url"].rstrip("/")
BUY = CFG["stripe_link_rental_tracker"]
PRICE = CFG["price_rental_tracker"]
KIT_BUY = CFG.get("buy_link_landlord_kit", "")      # empty until the Payhip product exists and is tested
KIT_PRICE = CFG.get("price_landlord_kit", "12")
BUNDLE_BUY = CFG.get("buy_link_bundle", "")
BUNDLE_PRICE = CFG.get("price_bundle", "23")
SUPPORT = CFG.get("support_email", "smalllandlordsheets@gmail.com")
TODAY = datetime.date.today().isoformat()

def u(p): return f"{BASE}/{p}".replace("//", "/") if p else f"{BASE}/"

def page(path, title, desc, body, extra_head=""):
    canon = f"{SITE}/{path}".rstrip("/") if path else SITE + "/"
    doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="01545ae7a691f923a76f1bbcfb069c23"/>
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{canon}">
<link rel="stylesheet" href="{u('assets/style.css')}">
<link rel="icon" type="image/png" href="{u('assets/img/icon.png')}">
{extra_head}
</head><body>
<header><div class="wrap"><a class="brand" href="{u('')}">Small Landlord Sheets</a>
<nav><a href="{u('tools/')}">Free tools</a><a href="{u('guides/')}">Guides</a><a href="{u('products/rental-property-tracker.html')}">Tracker</a><a href="{u('products/move-in-move-out-kit.html')}">Move-in kit</a></nav></div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
<p><a href="{u('privacy.html')}">Privacy</a><a href="{u('terms.html')}">Terms and refunds</a><a href="{u('contact.html')}">Contact</a></p>
<p>Small Landlord Sheets makes record-keeping tools for small landlords. Nothing on this site is tax, legal or accounting advice.</p>
</div></footer>
</body></html>"""
    f = os.path.join(OUT, path if path.endswith(".html") else os.path.join(path, "index.html"))
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w").write(doc)
    return canon

def cta():
    return f"""<div class="cta"><h2>Keep the whole year in one spreadsheet</h2>
<p>The Rental Property Tracker logs rent and expenses for 1 to 10 properties and totals every Schedule E line for you. Excel and Google Sheets, no subscription.</p>
<a class="btn" href="{u('products/rental-property-tracker.html')}">See the tracker (${PRICE})</a></div>"""

urls = []
if os.path.exists(OUT):
    for n in os.listdir(OUT):
        if n != "assets": shutil.rmtree(os.path.join(OUT, n)) if os.path.isdir(os.path.join(OUT, n)) else os.remove(os.path.join(OUT, n))
os.makedirs(os.path.join(OUT, "assets", "img"), exist_ok=True)
src_img = os.path.join(HERE, "..", "..", "business", "03_products", "rental-tracker", "images")
for n in sorted(os.listdir(src_img)):
    shutil.copy(os.path.join(src_img, n), os.path.join(OUT, "assets", "img", n))
kit_img = os.path.join(HERE, "..", "..", "business", "03_products", "landlord-kit", "images")
for n in sorted(os.listdir(kit_img)):
    shutil.copy(os.path.join(kit_img, n), os.path.join(OUT, "assets", "img", "kit-" + n))

def buy_block(link, price, label, product):
    """Buy button only when a tested checkout link is in config.json; otherwise a 'coming soon' email link."""
    if link:
        return f'<p class="price">${price}</p><p><a class="btn" href="{link}">{label}</a></p>'
    subj = urllib.parse.quote(f"Tell me when the {product} is available")
    return (f'<p class="price">${price}</p><p><a class="btn navy" href="mailto:{SUPPORT}?subject={subj}">Coming soon: email me when it\'s ready</a></p>'
            f'<p class="note">Checkout opens shortly. Send the email and we\'ll reply with the link once it\'s live.</p>')

shutil.copy(os.path.join(HERE, "..", "..", "business", "02_brand", "shop-icon.png"), os.path.join(OUT, "assets", "img", "icon.png"))

# ---------- Home ----------
urls.append(page("", "Free Landlord Tools and Rental Property Spreadsheets | Small Landlord Sheets",
 "Free calculators and plain-English guides for small landlords, plus a rental property tracker that totals your Schedule E lines.",
f"""<h1>Simple money tools for small landlords</h1>
<p class="lead">Free calculators and plain-English guides for people who own 1 to 10 rentals, plus one spreadsheet that keeps the whole year organized for tax time.</p>
<h2>Free tools</h2>
<div class="grid">
<div class="card"><h3>Prorated rent calculator</h3><p>Work out partial-month rent for a move-in or move-out, three common ways.</p><a href="{u('tools/prorated-rent-calculator.html')}">Open calculator</a></div>
<div class="card"><h3>Rental cash flow calculator</h3><p>Monthly cash flow, cap rate and cash-on-cash return for one property.</p><a href="{u('tools/rental-cash-flow-calculator.html')}">Open calculator</a></div>
</div>
<h2>Guides</h2>
<div class="grid">
<div class="card"><h3>Schedule E expense categories explained</h3><p>What goes on each line, lines 3 to 21, with examples.</p><a href="{u('guides/schedule-e-expense-categories.html')}">Read guide</a></div>
<div class="card"><h3>Move-out inspections and deposit deductions</h3><p>Wear and tear vs damage, proration, and the deadline that costs landlords the most.</p><a href="{u('guides/move-out-inspection-security-deposit-deductions.html')}">Read guide</a></div>
<div class="card"><h3>How to track rental property expenses</h3><p>A 15-minute-a-month system that holds up at tax time.</p><a href="{u('guides/how-to-track-rental-property-expenses.html')}">Read guide</a></div>
</div>
<h2>Spreadsheets</h2>
<div class="grid">
<div class="card"><h3>Rental Property Tracker</h3><p>Rent roll, expenses, mileage and Schedule E totals for 1 to 10 properties.</p><a href="{u('products/rental-property-tracker.html')}">See the tracker (${PRICE})</a></div>
<div class="card"><h3>Move-In / Move-Out, Deposit &amp; Screening Kit</h3><p>Side-by-side inspection, prorated itemized deposit statement and a screening scorecard.</p><a href="{u('products/move-in-move-out-kit.html')}">See the kit (${KIT_PRICE})</a></div>
</div>
{cta()}"""))

# ---------- Product ----------
urls.append(page("products/rental-property-tracker.html", "Rental Property Tracker Spreadsheet with Schedule E Totals (Excel + Google Sheets)",
 "Track rent, expenses and mileage for 1 to 10 rental properties. Every category maps to its Schedule E line. Excel and Google Sheets.",
f"""<h1>Rental Property Tracker</h1>
<p class="lead">Track rent, expenses and mileage for 1 to 10 rental properties, and get your Schedule E totals for each property without adding anything up by hand.</p>
<img src="{u('assets/img/01-hero.png')}" alt="Rental Property Tracker dashboard and Schedule E summary" width="1200">
<p class="price">${PRICE}</p>
<p><a class="btn" href="{BUY}" id="buy">Buy and download</a></p>
<p class="note">Secure checkout through Payhip (card or PayPal). Your download link is emailed to you right after payment, and you can download again any time.</p>
<h2>What it does</h2>
<ul class="check">
<li>Log every payment in or out on one sheet. Pick the property and category from dropdowns.</li>
<li>Each category maps to its Schedule E line (lines 3 to 19). Line 20 and line 21 calculate for every property.</li>
<li>Rent roll for up to 40 leases: partial payments, balance owed, late fees, prorations and tenant turnover.</li>
<li>Shared bills (umbrella insurance, tax prep) split across properties by the percentage you set.</li>
<li>Mortgage principal and capital improvements are kept off Schedule E and listed separately for your preparer.</li>
<li>Bank import helper: paste your bank's CSV and keyword rules suggest property and category.</li>
<li>Error checks flag unknown categories, missing properties, dates typed as text and rent that doesn't match a lease.</li>
<li>Mileage log, assets list, receipt links and a monthly dashboard. Change the tax year to reuse it every year.</li>
</ul>
<img src="{u('assets/img/02-schedule-e.png')}" alt="Schedule E totals by property" width="1200" loading="lazy">
<h2>What you get</h2>
<ul><li>Rental-Property-Tracker.xlsx (blank, ready to use)</li><li>A filled example workbook with a full year of sample data</li><li>PDF quick-start guide</li><li>Free updates: the download link always serves the latest version</li></ul>
<img src="{u('assets/img/03-dashboard-rent-roll.png')}" alt="Dashboard and rent roll" width="1200" loading="lazy">
<h2>Works with</h2>
<ul><li>Microsoft Excel (Windows, Mac, web, iPad)</li><li>Google Sheets (free): upload to Google Drive, then File &gt; Save as Google Sheets</li><li>No macros, add-ons or subscriptions. Not recommended for Apple Numbers.</li></ul>
<h2>Good to know</h2>
<ul><li>Digital download, nothing is shipped.</li><li>Built for US landlords filing Schedule E. Depreciation (line 18) is not calculated; enter the figure from your tax preparer.</li><li>A record-keeping tool, not tax, legal or accounting advice.</li><li>If anything doesn't work as described, email us and we'll fix it or refund you. See <a href="{u('terms.html')}">terms and refunds</a>.</li></ul>
<p><a class="btn" href="{BUY}">Buy and download (${PRICE})</a></p>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Product","name":"Rental Property Tracker","description":"Rental property income and expense spreadsheet with Schedule E totals for 1 to 10 properties.","image":SITE+"/assets/img/01-hero.png","brand":{"@type":"Brand","name":"Small Landlord Sheets"},"offers":{"@type":"Offer","price":PRICE,"priceCurrency":"USD","availability":"https://schema.org/InStock","url":SITE+"/products/rental-property-tracker.html"}})}</script>"""))

# ---------- Product: kit ----------
kit_offer = ({"offers": {"@type": "Offer", "price": KIT_PRICE, "priceCurrency": "USD", "availability": "https://schema.org/InStock",
              "url": SITE + "/products/move-in-move-out-kit.html"}} if KIT_BUY else {})
urls.append(page("products/move-in-move-out-kit.html", "Move-In / Move-Out Inspection Checklist, Security Deposit Statement and Tenant Screening Spreadsheet",
 "Record move-in and move-out condition side by side, prorate charges, print an itemized security deposit statement, and screen applicants by written criteria. Excel and Google Sheets.",
f"""<h1>Move-In / Move-Out, Security Deposit &amp; Screening Kit</h1>
<p class="lead">Record the condition of a rental at move-in and move-out side by side, charge only what is fair, and print an itemized deposit statement before your state's deadline. Includes a tenant screening scorecard and a fillable rental application.</p>
<img src="{u('assets/img/kit-01-hero.png')}" alt="Move-in and move-out inspection side by side with charges" width="1200">
{buy_block(KIT_BUY, KIT_PRICE, "Buy and download", "Move-In / Move-Out Kit")}
<h2>What it does</h2>
<ul class="check">
<li>86-item inspection across 16 rooms (add your own). Move-in and move-out sit on the same row, and every item that got worse is marked.</li>
<li>Mark each item "charge" or "normal wear and tear". Enter age and useful life and the tenant share is prorated, so you don't charge full price for an old carpet.</li>
<li>Itemized deposit statement: room, what was found, photo and invoice for every charge; refund due or balance owed.</li>
<li>Deadline countdown from your state's number of days: days left, overdue, or sent on time.</li>
<li>Checks flag charges with no photo, no invoice, no cost or no change in condition before you send anything.</li>
<li>Screening scorecard: write and date your criteria once; every applicant is checked the same way and qualified applicants are numbered in the order their completed application arrived.</li>
<li>Keys and meter readings; unreturned keys flow to the statement. Wear and tear guide included.</li>
</ul>
<img src="{u('assets/img/kit-02-deposit-statement.png')}" alt="Itemized security deposit statement with prorated charges" width="1200" loading="lazy">
<h2>What you get</h2>
<ul><li>Move-In-Move-Out-and-Screening-Kit.xlsx (blank)</li><li>A filled example: one tenancy from screening to refund</li><li>Printable room-by-room checklist (PDF)</li><li>Fillable rental application (PDF)</li><li>Quick-start guide (PDF)</li></ul>
<img src="{u('assets/img/kit-03-screening.png')}" alt="Tenant screening scorecard" width="1200" loading="lazy">
<h2>Works with</h2>
<ul><li>Microsoft Excel (Windows, Mac, web, iPad)</li><li>Google Sheets (free): upload to Google Drive, then File &gt; Save as Google Sheets</li><li>No macros, add-ons or subscriptions. Not recommended for Apple Numbers.</li></ul>
<h2>Good to know</h2>
<ul><li>Digital download, nothing is shipped.</li><li>Built for US landlords. Deposit deadlines, deductions and screening rules differ by state and city; you enter your state's deadline. No lease or eviction forms are included.</li><li>A record-keeping tool, not legal advice.</li><li>If anything doesn't work as described, email us and we'll fix it or refund you. See <a href="{u('terms.html')}">terms and refunds</a>.</li></ul>
<div class="cta"><h2>Get both spreadsheets</h2><p>The Small Landlord Bundle includes the Rental Property Tracker and this kit for ${BUNDLE_PRICE} (instead of buying them separately).</p>
{buy_block(BUNDLE_BUY, BUNDLE_PRICE, "Buy the bundle", "Small Landlord Bundle").replace('class="price"', 'class="price" style="color:#fff"')}</div>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Product","name":"Move-In / Move-Out, Security Deposit & Screening Kit","description":"Move-in and move-out inspection, itemized security deposit statement and tenant screening spreadsheet for Excel and Google Sheets.","image":SITE+"/assets/img/kit-01-hero.png","brand":{"@type":"Brand","name":"Small Landlord Sheets"}, **kit_offer})}</script>"""))

# ---------- Guide: move-out / deposit ----------
urls.append(page("guides/move-out-inspection-security-deposit-deductions.html", "Move-Out Inspection and Security Deposit Deductions: Wear and Tear vs Damage | Small Landlord Sheets",
 "How small landlords can document move-in and move-out condition, tell normal wear and tear from damage, prorate charges and meet the deposit deadline.",
f"""<h1>Move-out inspections and security deposit deductions</h1>
<p class="lead">Most deposit disputes come down to three things: no clear move-in record, vague charges, and a missed deadline. Here's a simple way to avoid all three. General information, not legal advice: deposit rules are set by your state and sometimes your city.</p>
<h2>1. Record the condition at move-in</h2>
<p>Walk the unit with the tenant before they move in. Rate every item (new, good, fair, poor, damaged), write down existing damage, and take dated photos or a video of every room. Both of you sign, and the tenant gets a copy. Without this record it is hard to show that damage happened during the tenancy.</p>
<h2>2. Offer a pre-move-out walkthrough</h2>
<p>Two to four weeks before the lease ends, walk through with the tenant and point out anything they can clean or fix themselves. Ask for their forwarding address in writing.</p>
<h2>3. Inspect after the unit is empty</h2>
<p>Do the move-out inspection after belongings are gone and keys are returned, using the same item list as move-in, so each item can be compared directly. If belongings are still there, note that the unit was not vacant rather than signing off on "no damage".</p>
<h2>4. Normal wear and tear vs damage</h2>
<div class="tablewrap"><table><tr><th>Usually normal wear and tear</th><th>Usually damage</th></tr>
<tr><td>Faded paint, a few small nail holes</td><td>Large holes, marker on walls, unapproved paint colors</td></tr>
<tr><td>Carpet worn in walkways</td><td>Pet urine stains, burns, rips</td></tr>
<tr><td>Minor scuffs, loose handles</td><td>Deep gouges, broken doors or locks</td></tr>
<tr><td>Sun-faded blinds</td><td>Bent, broken or missing blinds</td></tr>
<tr><td>Appliances that wore out with age</td><td>Appliances broken by misuse, missing parts</td></tr></table></div>
<h2>5. Prorate replacements of items that wear out</h2>
<p>If a carpet with a useful life of about 10 years is 6 years old when it's ruined, the tenant used up 6 of its 10 years and you would have replaced it in 4 years anyway. Charging the remaining share, 4/10 or 40% of the replacement cost, is a common way to avoid charging full price for an old item. Cleaning and simple repairs are usually charged at cost.</p>
<h2>6. Itemize every charge</h2>
<p>For each deduction, list the room and item, what you found, a photo reference, and a paid invoice, receipt or written estimate. A line like "wall repair $150" invites a dispute; "Bedroom 1 walls: two fist-size holes beside closet, photo IMG_2532, invoice #1180, $180" does not.</p>
<h2>7. Meet your state's deadline</h2>
<p>States set a deadline to return the deposit and send the itemized list, commonly somewhere from 14 to 45 days after move-out. Missing it can cost you the right to keep any of the deposit, and some states add penalties. Look up your state's rule, put the date in your calendar the day the tenant moves out, and send the statement by a method you can prove.</p>
<div class="cta"><h2>Do all of this in one spreadsheet</h2><p>The Move-In / Move-Out Kit puts move-in and move-out side by side, prorates charges, builds the itemized statement and counts down to your deadline. Excel and Google Sheets.</p>
<a class="btn" href="{u('products/move-in-move-out-kit.html')}">See the kit (${KIT_PRICE})</a></div>"""))

# ---------- Tools ----------
urls.append(page("tools/", "Free Landlord Calculators | Small Landlord Sheets", "Free calculators for small landlords: prorated rent and rental property cash flow.",
f"""<h1>Free landlord calculators</h1><p class="lead">No sign-up. Everything runs in your browser and nothing you type is sent anywhere.</p>
<div class="grid">
<div class="card"><h3>Prorated rent calculator</h3><p>Partial-month rent, three methods side by side.</p><a href="{u('tools/prorated-rent-calculator.html')}">Open</a></div>
<div class="card"><h3>Rental cash flow calculator</h3><p>Cash flow, cap rate and cash-on-cash return.</p><a href="{u('tools/rental-cash-flow-calculator.html')}">Open</a></div>
</div>"""))

urls.append(page("tools/prorated-rent-calculator.html", "Prorated Rent Calculator (Move-In or Move-Out) | Small Landlord Sheets",
 "Calculate prorated rent for a partial month using the actual days in the month, a 30-day month, or a 365-day year. Free, no sign-up.",
f"""<h1>Prorated rent calculator</h1>
<p class="lead">Work out rent for a partial month when a tenant moves in or out mid-month. Your lease decides which method applies, so the calculator shows all three.</p>
<div class="calc" id="pr">
<div class="row">
<div><label for="rent">Monthly rent ($)</label><input id="rent" type="number" inputmode="decimal" min="0" step="0.01" value="1500"></div>
<div><label for="mode">Tenant is</label><select id="mode"><option value="in">Moving in (pays from this date)</option><option value="out">Moving out (pays through this date)</option></select></div>
</div>
<label for="date">Date</label><input id="date" type="date">
<div class="result" id="out" aria-live="polite"></div>
</div>
<h2>The three methods</h2>
<div class="tablewrap"><table>
<tr><th>Method</th><th>Daily rate</th><th>When it's used</th></tr>
<tr><td>Actual days in month</td><td>Monthly rent / days in that month (28 to 31)</td><td>The most common method. Each month's daily rate is a little different.</td></tr>
<tr><td>30-day month</td><td>Monthly rent / 30</td><td>Simple and the same every month. Some leases and property managers use it.</td></tr>
<tr><td>365-day year</td><td>Monthly rent x 12 / 365</td><td>Same daily rate all year. Common in some states and commercial leases.</td></tr>
</table></div>
<h2>Counting the days</h2>
<p>Move-in: the tenant pays for the move-in day and every day after it through the end of the month. Move-out: the tenant pays from the 1st through the move-out day. With the 30-day method, days are capped at 30, so a tenant moving in on the 31st pays one day.</p>
<p class="note">Check your lease and local rules. Some leases say to round to the nearest dollar or require a full month for the first month.</p>
{cta()}
<script>
(function(){{
 var d=document.getElementById('date'),r=document.getElementById('rent'),m=document.getElementById('mode'),o=document.getElementById('out');
 var t=new Date();d.value=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-15';
 function f(x){{return '$'+x.toLocaleString('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}})}}
 function calc(){{
  var rent=parseFloat(r.value),v=d.value;
  if(!(rent>=0)||!v){{o.innerHTML='<span class="err">Enter the monthly rent and a date.</span>';return}}
  var p=v.split('-'),y=+p[0],mo=+p[1],day=+p[2],dim=new Date(y,mo,0).getDate();
  var days=m.value==='in'?dim-day+1:day;
  var d30=m.value==='in'?Math.max(1,30-Math.min(day,30)+1):Math.min(day,30);
  var a=rent/dim*days,b=rent/30*d30,c=rent*12/365*days;
  o.innerHTML='<div>Days charged: '+days+' of '+dim+'</div>'+
   '<div>Actual days in month: <strong>'+f(a)+'</strong></div>'+
   '<div>30-day month ('+d30+' days): <strong>'+f(b)+'</strong></div>'+
   '<div>365-day year: <strong>'+f(c)+'</strong></div>';
 }}
 [d,r,m].forEach(function(e){{e.addEventListener('input',calc);e.addEventListener('change',calc)}});calc();
 window.__prorate=calc;
}})();
</script>"""))

urls.append(page("tools/rental-cash-flow-calculator.html", "Rental Property Cash Flow Calculator (Cap Rate and Cash-on-Cash) | Small Landlord Sheets",
 "Estimate monthly cash flow, net operating income, cap rate and cash-on-cash return for a rental property. Free, runs in your browser.",
f"""<h1>Rental property cash flow calculator</h1>
<p class="lead">Estimate what a rental actually leaves you each month after vacancy, repairs, management and the mortgage.</p>
<div class="calc" id="cf">
<div class="row">
<div><label for="price">Purchase price ($)</label><input id="price" type="number" inputmode="decimal" value="250000"></div>
<div><label for="down">Down payment and closing costs ($)</label><input id="down" type="number" inputmode="decimal" value="62500"></div>
<div><label for="loan">Loan amount ($)</label><input id="loan" type="number" inputmode="decimal" value="200000"></div>
<div><label for="rate">Interest rate (% per year)</label><input id="rate" type="number" inputmode="decimal" step="0.01" value="7"></div>
<div><label for="term">Loan term (years)</label><input id="term" type="number" inputmode="numeric" value="30"></div>
<div><label for="rentm">Monthly rent ($)</label><input id="rentm" type="number" inputmode="decimal" value="2100"></div>
<div><label for="vac">Vacancy (% of rent)</label><input id="vac" type="number" inputmode="decimal" value="5"></div>
<div><label for="maint">Repairs and maintenance (% of rent)</label><input id="maint" type="number" inputmode="decimal" value="8"></div>
<div><label for="mgmt">Property management (% of rent)</label><input id="mgmt" type="number" inputmode="decimal" value="0"></div>
<div><label for="tax">Property tax ($ per year)</label><input id="tax" type="number" inputmode="decimal" value="3600"></div>
<div><label for="ins">Insurance ($ per year)</label><input id="ins" type="number" inputmode="decimal" value="1500"></div>
<div><label for="other">HOA, utilities, other ($ per month)</label><input id="other" type="number" inputmode="decimal" value="0"></div>
</div>
<div class="result" id="cfout" aria-live="polite"></div>
</div>
<h2>How it's calculated</h2>
<ul>
<li><b>Net operating income (NOI)</b> = rent minus vacancy, repairs, management, property tax, insurance and other costs. It leaves out the mortgage.</li>
<li><b>Cap rate</b> = yearly NOI / purchase price.</li>
<li><b>Cash flow</b> = NOI minus the mortgage payment (principal and interest).</li>
<li><b>Cash-on-cash return</b> = yearly cash flow / cash you put in (down payment and closing costs).</li>
</ul>
<p class="note">An estimate for comparing properties, not investment advice. Big repairs (roof, HVAC) are lumpy; the maintenance percentage spreads them out.</p>
{cta()}
<script>
(function(){{
 var ids=['price','down','loan','rate','term','rentm','vac','maint','mgmt','tax','ins','other'],o=document.getElementById('cfout');
 function g(i){{var v=parseFloat(document.getElementById(i).value);return isFinite(v)?v:0}}
 function f(x){{return (x<0?'-$':'$')+Math.abs(x).toLocaleString('en-US',{{minimumFractionDigits:0,maximumFractionDigits:0}})}}
 function pct(x){{return isFinite(x)?(x*100).toFixed(2)+'%':'n/a'}}
 function calc(){{
  var L=g('loan'),r=g('rate')/1200,n=g('term')*12,R=g('rentm');
  var pmt=L<=0||n<=0?0:(r===0?L/n:L*r/(1-Math.pow(1+r,-n)));
  var opex=R*(g('vac')+g('maint')+g('mgmt'))/100+g('tax')/12+g('ins')/12+g('other');
  var noi=R-opex,cf=noi-pmt,price=g('price'),down=g('down');
  o.innerHTML='<div>Mortgage payment: <strong>'+f(pmt)+'</strong> /month</div>'+
   '<div>Operating costs: '+f(opex)+' /month</div>'+
   '<div>Net operating income: '+f(noi)+' /month ('+f(noi*12)+' /year)</div>'+
   '<div>Cash flow: <strong>'+f(cf)+'</strong> /month ('+f(cf*12)+' /year)</div>'+
   '<div>Cap rate: <strong>'+(price>0?pct(noi*12/price):'n/a')+'</strong></div>'+
   '<div>Cash-on-cash return: <strong>'+(down>0?pct(cf*12/down):'n/a')+'</strong></div>';
  window.__cf={{pmt:pmt,noi:noi,cf:cf}};
 }}
 ids.forEach(function(i){{document.getElementById(i).addEventListener('input',calc)}});calc();
}})();
</script>"""))

# ---------- Guides ----------
urls.append(page("guides/", "Plain-English Guides for Small Landlords | Small Landlord Sheets", "Guides on rental bookkeeping and Schedule E for people with 1 to 10 rentals.",
f"""<h1>Guides for small landlords</h1>
<div class="grid">
<div class="card"><h3>Schedule E expense categories explained</h3><p>Lines 3 to 21, with examples.</p><a href="{u('guides/schedule-e-expense-categories.html')}">Read</a></div>
<div class="card"><h3>Move-out inspections and deposit deductions</h3><p>Wear and tear vs damage, proration and deadlines.</p><a href="{u('guides/move-out-inspection-security-deposit-deductions.html')}">Read</a></div>
<div class="card"><h3>How to track rental property expenses</h3><p>A simple monthly system.</p><a href="{u('guides/how-to-track-rental-property-expenses.html')}">Read</a></div>
</div>"""))

rows = [("3","Rents received","All rent collected, including advance rent and fees a tenant pays you, such as late fees."),
("4","Royalties received","Oil, gas, mineral or copyright royalties. Most landlords leave this blank."),
("5","Advertising","Listing fees, signs, online rental ads."),
("6","Auto and travel","Mileage or actual costs for trips to the property, the hardware store or a showing."),
("7","Cleaning and maintenance","Routine upkeep: cleaning between tenants, lawn care, pest control, gutter cleaning."),
("8","Commissions","Leasing commissions paid to an agent for finding a tenant."),
("9","Insurance","Landlord, liability, flood and similar policies for the rental."),
("10","Legal and other professional fees","Attorney, tax preparer (the rental part), bookkeeping."),
("11","Management fees","What you pay a property manager."),
("12","Mortgage interest paid to banks","The interest on your Form 1098. Not the principal."),
("13","Other interest","Interest on other loans or credit cards used for the rental."),
("14","Repairs","Fixes that keep the property working, like a leaking faucet or broken window. Bigger improvements are depreciated instead."),
("15","Supplies","Small items used up for the rental: light bulbs, smoke detector batteries, cleaning supplies."),
("16","Taxes","Property tax on the rental. Not your income tax."),
("17","Utilities","Water, trash, gas or electric you pay for the rental."),
("18","Depreciation expense or depletion","The yearly deduction for the building and improvements, usually from Form 4562. Your preparer normally works this out."),
("19","Other","Anything that fits nowhere else, such as HOA dues or a licensing fee. List each one."),
("20","Total expenses","Lines 5 through 19 added up."),
("21","Income or loss","Line 3 plus line 4, minus line 20.")]
trs = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
urls.append(page("guides/schedule-e-expense-categories.html", "Schedule E Expense Categories Explained, Line by Line | Small Landlord Sheets",
 "What goes on each line of IRS Schedule E Part I (lines 3 to 21) for rental property, with plain-English examples for small landlords.",
f"""<h1>Schedule E expense categories explained</h1>
<p class="lead">Schedule E Part I is where US landlords report rental income and expenses, one column per property. Here's what belongs on each line.</p>
<div class="tablewrap"><table><tr><th>Line</th><th>Category</th><th>What goes here</th></tr>{trs}</table></div>
<h2>Three mistakes that cost landlords</h2>
<ol><li><b>Deducting mortgage principal.</b> Only interest goes on line 12. Principal pays down the loan; it isn't an expense.</li>
<li><b>Putting improvements under repairs.</b> A new roof or a kitchen remodel usually has to be depreciated over years, not deducted on line 14 at once. Keep a separate list for your preparer.</li>
<li><b>Mixing properties.</b> Schedule E wants each property in its own column, so tag every receipt with its property from day one.</li></ol>
<p class="note">Line numbers follow the current IRS Schedule E (Form 1040). This is general information, not tax advice. Check the IRS instructions or a tax professional for your situation.</p>
{cta()}"""))

urls.append(page("guides/how-to-track-rental-property-expenses.html", "How to Track Rental Property Expenses (A Simple Monthly System) | Small Landlord Sheets",
 "A 15-minute-a-month system for tracking rental income and expenses so Schedule E takes an hour, not a weekend.",
f"""<h1>How to track rental property expenses</h1>
<p class="lead">You don't need accounting software for 1 to 10 rentals. You need one place for every transaction, a category for each, and 15 minutes a month.</p>
<h2>1. Use a separate bank account</h2><p>One checking account (and card) for the rentals keeps personal spending out and makes the bank statement your backup record.</p>
<h2>2. Record every transaction with five fields</h2><p>Date, property, category, amount, and a short note. The category should match a Schedule E line so totals fall out automatically at tax time.</p>
<h2>3. Save the receipt the same day</h2><p>Photograph it and save it to a folder named for the year and property. Put the file link next to the transaction.</p>
<h2>4. Do a monthly 15-minute close</h2><ul><li>Download the month's bank CSV and match it to your log.</li><li>Check who paid rent and who's behind.</li><li>Log mileage for property trips.</li></ul>
<h2>5. Keep improvements and principal separate</h2><p>Capital improvements are depreciated and mortgage principal isn't deductible, so list them apart from regular expenses.</p>
<h2>6. At tax time, hand over totals</h2><p>If your categories match Schedule E, your preparer gets one total per line per property, plus depreciation details and your 1098.</p>
<p class="note">General information, not tax advice.</p>
{cta()}"""))

# ---------- Policies ----------
email = CFG["support_email"]
urls.append(page("privacy.html", "Privacy | Small Landlord Sheets", "Privacy policy for Small Landlord Sheets.",
f"""<h1>Privacy</h1><p>Last updated {TODAY}.</p>
<p>The calculators run entirely in your browser; nothing you type is sent to us. This site uses no tracking cookies or analytics.</p>
<p>When you buy, checkout and file delivery are handled by Payhip, with payments processed by Stripe or PayPal. We receive your name, email and the purchase details so we can deliver your files and help you. We never see your card number. See <a href="https://payhip.com/privacy">Payhip's privacy policy</a>.</p>
<p>We don't sell or share your information. To have your details deleted, email {html.escape(email)}.</p>
<p>This site is hosted on GitHub Pages, which may log visitor IP addresses for security. See GitHub's privacy statement.</p>"""))
urls.append(page("terms.html", "Terms and Refunds | Small Landlord Sheets", "Terms of sale and refund policy for Small Landlord Sheets digital products.",
f"""<h1>Terms and refunds</h1><p>Last updated {TODAY}.</p>
<h2>What you're buying</h2><p>A digital download for your own use (personal or your own rental business). Please don't resell or share the files.</p>
<h2>Refunds</h2><p>If the product doesn't work as described, email {html.escape(email)} within 30 days. We'll fix the problem or refund you in full.</p>
<h2>Updates</h2><p>Your download link serves the latest version at no extra charge.</p>
<h2>No advice</h2><p>Our products and guides are record-keeping tools and general information. They are not tax, legal, accounting or investment advice.</p>"""))
urls.append(page("contact.html", "Contact | Small Landlord Sheets", "Contact Small Landlord Sheets.",
f"""<h1>Contact</h1><p>Questions, a problem with a download, or a feature request: email <a href="mailto:{html.escape(email)}">{html.escape(email)}</a>. We reply within 2 business days.</p>"""))

# ---------- sitemap / robots / 404 ----------
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  "".join(f"<url><loc>{x}</loc><lastmod>{TODAY}</lastmod></url>\n" for x in urls) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
page("404.html", "Page not found | Small Landlord Sheets", "Page not found.", f"""<h1>Page not found</h1><p><a href="{u('')}">Go to the home page</a></p>""")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("built", len(urls), "pages")
