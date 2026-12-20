#!/usr/bin/env python3
"""Builds the product pages and refreshes the shared header/footer on the home page.
Run from the repo root: python3 tools/build.py"""
import json, re, urllib.parse

SITE = "https://arnavandsahiltrading.in"
WA_NO = "919434018792"
MAPS = "https://www.google.com/maps?cid=1449590741786862086"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&destination=Arnav+And+Sahil+Trading+Raghunathpur"
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg>'
PIN_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'

def wa(text):
    return f"https://wa.me/{WA_NO}?text=" + urllib.parse.quote(text, safe="")

NAV = [("About Us", "/#about"), ("Edible Oil", "/edible-oil/"), ("Mustard Oil", "/mustard-oil/"), ("Sugar", "/sugar/"),
       ("City Gold Tea", "/city-gold-tea/"), ("FMCG", "/fmcg-distributor/"), ("Contact", "#visit")]

def header(wa_text):
    links = "\n      ".join(f'<a href="{h}">{t}</a>' for t, h in NAV)
    return f'''<header class="top">
  <div class="wrap bar">
    <a class="logo" href="/" aria-label="Arnav And Sahil Trading home"><img src="/img/ast-logo.png" alt="Arnav And Sahil Trading logo" width="360" height="254"></a>
    <nav class="nav" aria-label="Main">
      {links}
    </nav>
    <a class="btn wa wa-top" href="{wa(wa_text)}" target="_blank" rel="noopener">WhatsApp us</a>
  </div>
  <div class="strip"><div class="wrap"><span>Wholesale &amp; distribution since 2007</span><span>Raghunathpur, Purulia, West Bengal</span></div></div>
</header>'''

def footer(wa_text):
    links = "".join(f'<a href="{h}">{t}</a>' for t, h in NAV[:-1])
    return f'''<footer>
  <div class="wrap">
    <div class="cols">
      <img src="/img/ast-logo.png" alt="Arnav And Sahil Trading" width="360" height="254" loading="lazy">
      <nav aria-label="Footer">
        {links}<a href="/#brands">Brands</a><a href="/articles/">Guides</a><a href="https://www.linkedin.com/company/arnavandsahiltrading" target="_blank" rel="noopener">LinkedIn</a>
      </nav>
    </div>
    <div class="legal">
      <span>© 2026 Arnav And Sahil Trading, Raghunathpur, Purulia</span>
      <span>Wholesale only. Rates on enquiry.</span>
    </div>
  </div>
</footer>

<nav class="actbar" aria-label="Quick contact">
  <a class="w" href="{wa(wa_text)}" target="_blank" rel="noopener">{WA_SVG} WhatsApp for rate</a>
  <a class="d" href="{DIRECTIONS}" target="_blank" rel="noopener">{PIN_SVG} Directions</a>
</nav>'''

TOWNS = ["Raghunathpur","Adra","Kashipur","Para","Anara","Dubra","Cheliyama","Purulia","Bankura","Asansol","Durgapur","Barakar","Dhanbad","Bokaro","Chas","Jamshedpur"]

def delivery(title):
    towns = "".join(f'<li{" class=\"home\"" if i==0 else ""}>{t}</li>' for i, t in enumerate(TOWNS))
    return f'''<div class="banner" id="delivery">
    <div class="wrap">
      <p class="kicker" style="color:#bfe6cf">Delivery area</p>
      <h2>{title}</h2>
      <ul class="towns">{towns}</ul>
      <p>Regular routes in Purulia, Bankura and Paschim Bardhaman districts, plus Dhanbad, Bokaro, Chas and Jamshedpur in Jharkhand. Not on the list? Ask us on WhatsApp.</p>
    </div>
  </div>'''

def visit(wa_text):
    return f'''<section id="visit">
    <div class="wrap">
      <p class="kicker">Visit or WhatsApp</p>
      <h2>Arnav And Sahil Trading, Raghunathpur</h2>
      <div class="visit">
        <dl class="info">
          <div><dt>Address</dt><dd>Muchikuli Road, Near Nanduara More, Ward No 8, Raghunathpur, Purulia, West Bengal 723133</dd></div>
          <div><dt>WhatsApp for rates</dt><dd><a href="{wa(wa_text)}" target="_blank" rel="noopener">Chat on WhatsApp</a> · +91 94340 18792</dd></div>
          <div><dt>Hours</dt><dd class="hours"><span>Sat – Thu</span><span>9:30 am – 7:30 pm</span><span>Friday</span><span>9:30 am – 1:00 pm</span></dd></div>
          <div><dt>Directions</dt><dd><a href="{DIRECTIONS}" target="_blank" rel="noopener">Get directions in Google Maps</a></dd></div>
        </dl>
        <div class="map">
          <iframe title="Map to Arnav And Sahil Trading" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Arnav+And+Sahil+Trading,+Nanduara,+Raghunathpur,+West+Bengal+723133&output=embed"></iframe>
        </div>
      </div>
    </div>
  </section>'''

STORE = {
  "@type": "WholesaleStore", "@id": SITE + "/#store", "name": "Arnav And Sahil Trading", "url": SITE + "/",
  "telephone": "+919434018792", "image": SITE + "/img/hero-warehouse.jpg", "logo": SITE + "/img/ast-logo.png",
  "address": {"@type": "PostalAddress", "streetAddress": "Ward No 8, Muchikuli Road, near Nanduara More",
              "addressLocality": "Raghunathpur", "addressRegion": "West Bengal", "postalCode": "723133", "addressCountry": "IN"},
  "sameAs": [MAPS, "https://www.linkedin.com/company/arnavandsahiltrading"]}

def page(slug, title, desc, crumb, h1, intro, langs, hero_img, wa_text, body, deliv_title, faqs=None):
    url = f"{SITE}/{slug}/"
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]},
          {"@context": "https://schema.org", "@type": "WebPage", "url": url, "name": title, "description": desc,
           "primaryImageOfPage": SITE + "/img/" + hero_img, "about": STORE}]
    lds = "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=1)}\n</script>' for x in ld)
    lang_html = ""
    if langs:
        lang_html = f'<div class="langs" lang="mul"><span lang="bn">{langs[0]}</span><span lang="hi">{langs[1]}</span></div>'
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0f2e20">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Arnav And Sahil Trading">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/{hero_img}">
<link rel="icon" type="image/png" href="/img/ast-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Oswald:wght@600;700&family=Noto+Sans+Bengali:wght@500&family=Noto+Sans+Devanagari:wght@500&display=swap">
<link rel="stylesheet" href="/assets/site.css?v=2">
<link rel="stylesheet" href="/assets/sub.css?v=2">
{lds}
</head>
<body>

{header(wa_text)}

<main>
  <section class="subhero" style="background-image:url(/img/{hero_img})">
    <div class="wrap">
      <div class="crumbs"><a href="/">Home</a> › {crumb}</div>
      <h1>{h1}</h1>
      <p>{intro}</p>
      {lang_html}
      <div class="ctas">
        <a class="btn wa" href="{wa(wa_text)}" target="_blank" rel="noopener">{WA_SVG} WhatsApp for today's rate</a>
        <a class="btn ghost" href="{DIRECTIONS}" target="_blank" rel="noopener">Get Directions</a>
      </div>
    </div>
  </section>

{body}

  {delivery(deliv_title)}

  {visit(wa_text)}
</main>

{footer(wa_text)}
</body>
</html>
'''
    import os
    os.makedirs(slug, exist_ok=True)
    open(f"{slug}/index.html", "w").write(html)

def packs(items):
    return '<div class="packs">' + "".join(f'<div class="pack"><b>{b}</b><p>{p}</p></div>' for b, p in items) + '</div>'

def qa(items):
    return '<div class="qa">' + "".join(f'<div><b>{q}</b><p>{a}</p></div>' for q, a in items) + '</div>'

MORE = '<div class="more"><a href="/edible-oil/">Edible oil →</a><a href="/mustard-oil/">Mustard oil →</a><a href="/sugar/">Sugar →</a><a href="/city-gold-tea/">City Gold tea →</a><a href="/fmcg-distributor/">FMCG →</a></div>'

# ---------- pages ----------
page("mustard-oil",
  "Mustard Oil Wholesaler in Purulia, Bankura &amp; Asansol | 15 kg Tins",
  "Bulk mustard oil wholesaler in Raghunathpur, Purulia. 15 kg tins, 15 L jars, pouch cartons and truckloads of Fortune, Sonali, Hiramoti, Dhara. Today's rate on WhatsApp.",
  "Mustard oil", "Mustard oil wholesaler in Purulia",
  "Arnav And Sahil Trading supplies mustard oil in 15 kg tins, 15 L jars, pouch cartons and full truckloads to kirana shops, retailers and wholesalers across West Bengal and Jharkhand. Any brand, at the best wholesale rate.",
  ("সরষের তেলের পাইকারি বিক্রেতা — ১৫ কেজি টিন, জার, পাউচ", "सरसों तेल के थोक विक्रेता — 15 किलो टिन, जार, पाउच"),
  "mustard.jpg", "Hi, I found your mustard oil page. Please share today's rate for: ",
  f'''  <section>
    <div class="wrap">
      <p class="kicker">Pack sizes</p>
      <h2>Mustard oil in the pack you need</h2>
      {packs([("15 kg tins","The standard wholesale mustard oil tin for shops and sub-wholesalers."),("15 L jars","Jars for retailers and bulk buyers."),("Pouch cartons","1 L pouches in full cartons for kirana shelves."),("Bottles","1 L, 2 L and 5 L bottles in cartons."),("Full truckloads","For wholesalers who buy by the load.")])}
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap split">
      <img src="/img/tins.jpg" alt="Fortune Kachi Ghani mustard oil 15 kg tins in the AST warehouse" width="1600" height="1200" loading="lazy">
      <div class="prose">
        <p class="kicker">Brands</p>
        <h2>Any brand, at the best wholesale rate</h2>
        <p>We stock Fortune Kachi Ghani, Sonali, Hiramoti, Dhara, HM, Gokul, Patanjali and other mustard oil brands. Most buyers choose on rate, so tell us the brand and quantity and we quote the best rate we can that day.</p>
        <p><b>Mustard oil tin price:</b> rates change every day with the market, so we do not list prices. WhatsApp us the brand, pack and quantity and we reply with today's 15 kg tin rate. No minimum order. First orders from new shops are on cash or advance.</p>
        {MORE}
      </div>
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap">
      <p class="kicker">Common questions</p>
      <h2>Mustard oil wholesale: what buyers ask</h2>
      {qa([("What is today's wholesale price of a 15 kg mustard oil tin?","It changes daily with the market. WhatsApp us the brand and quantity and we send today's rate within minutes during shop hours."),("Do you deliver mustard oil to Bankura, Asansol and Durgapur?","Yes. Our vehicles run regular routes across Purulia, Bankura and Paschim Bardhaman districts, including Asansol, Durgapur, Bishnupur and every town in between."),("Which mustard oil brands do you stock?","Fortune Kachi Ghani, Sonali, Hiramoti, Dhara, HM, Gokul, Patanjali and more. Ask for any brand."),("Is there a minimum order?","No minimum order. First orders from new shops are on cash or advance.")])}
    </div>
  </section>''',
  "Bulk mustard oil across West Bengal and Jharkhand")

page("edible-oil",
  "Edible Oil Wholesaler in Purulia, Bankura &amp; Asansol | 15 kg Tins",
  "Edible oil wholesaler and Fortune distributor in Raghunathpur, Purulia. Soyabean, palm, sunflower, rice bran and mustard oil in 15 kg tins, 15 L jars, cartons and truckloads.",
  "Edible oil", "Edible oil wholesaler in Purulia",
  "Refined soyabean, palm (palmolein), sunflower, rice bran and mustard oil for kirana shops, wholesalers, sweet makers and caterers. 15 kg tins, 15 litre jars, pouch cartons and truckloads, from the area's Fortune distributor.",
  ("ভোজ্য তেলের পাইকারি বিক্রেতা — সয়াবিন, পাম, সূর্যমুখী, ১৫ কেজি টিন", "खाद्य तेल के थोक विक्रेता — सोयाबीन, पाम, सूरजमुखी, 15 किलो टिन"),
  "oil.jpg", "Hi, I found your edible oil page. Please share today's rate for: ",
  f'''  <section>
    <div class="wrap">
      <p class="kicker">Oils we supply</p>
      <h2>Every edible oil a shop sells</h2>
      {packs([("Soyabean oil","Refined soyabean oil in 15 kg tins, 15 L jars and pouch cartons. Fortune, Nepal Soya and more."),("Palm oil (palmolein)","15 kg palm oil tins and jars for shops, sweet makers and caterers. Nepal Palm and more."),("Sunflower oil","Fortune Sunlite and other sunflower oil in 15 litre jars, tins and 1 L pouch cartons."),("Rice bran oil","Rice bran oil in 15 L jars, tins and cartons."),("Mustard oil","Fortune Kachi Ghani, Sonali, Hiramoti, Dhara. <a href=\"/mustard-oil/\">Mustard oil page →</a>"),("Truckloads","Full loads of any refined oil for sub-wholesalers.")])}
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap split">
      <img src="/img/tins.jpg" alt="Fortune oil tins and cartons on pallets in the AST warehouse" width="1600" height="1200" loading="lazy">
      <div class="prose">
        <p class="kicker">Fortune (AWL) distributor</p>
        <h2>Refined oil 15 litre and 15 kg, at distributor rates</h2>
        <p>Arnav And Sahil Trading is the Fortune (AWL) edible oil distributor for Raghunathpur, so shops buy straight from the area's stockist instead of a second wholesaler. We also stock Nepal Soya, Nepal Palm, Dhara and other brands, and quote the best rate on whichever you need.</p>
        <p>Oil rates move every day. WhatsApp the oil, brand, pack and quantity and we reply with today's rate. No minimum order. First orders from new shops are on cash or advance.</p>
        {MORE}
      </div>
    </div>
  </section>''',
  "Edible oil delivered across West Bengal and Jharkhand")

page("sugar",
  "Sugar Wholesaler in Purulia, Bankura &amp; Durgapur | 50 kg Bags",
  "Sugar wholesaler in Raghunathpur, Purulia. Sugar in 50 kg bags, quintal lots and truckloads for shops, sweet makers and caterers. Today's sugar wholesale price on WhatsApp.",
  "Sugar", "Sugar wholesaler in Purulia",
  "Sugar in 50 kg bags, quintal lots and full truckloads for kirana shops, wholesalers, sweet makers and caterers, delivered on our regular routes from Raghunathpur.",
  ("চিনির পাইকারি বিক্রেতা — ৫০ কেজি বস্তা", "चीनी के थोक विक्रेता — 50 किलो बोरी"),
  "sugar.jpg", "Hi, I found your sugar page. Please share today's sugar rate for: ",
  f'''  <section>
    <div class="wrap">
      <p class="kicker">Pack sizes</p>
      <h2>Sugar by the bag or by the truck</h2>
      {packs([("50 kg bags","The standard wholesale sugar bag for shops."),("Quintal lots","Two bags and up for regular buyers."),("Truckloads","Full loads for wholesalers and bulk buyers."),("Functions & weddings","Bulk sugar for sweet makers and caterers.")])}
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap split">
      <img src="/img/sugar.jpg" alt="Sugar bags stacked in the AST warehouse, Raghunathpur" width="1400" height="1050" loading="lazy">
      <div class="prose">
        <p class="kicker">Sugar wholesale price</p>
        <h2>Today's 50 kg sugar price, on WhatsApp</h2>
        <p>The sugar wholesale price changes almost every day with the market, so we do not list a price that would be out of date by tomorrow. WhatsApp us the quantity and we reply with today's 50 kg bag price and delivery to your town.</p>
        <p>We keep steady sugar stock through the wedding and festival season. No minimum order. First orders from new shops are on cash or advance.</p>
        {MORE}
      </div>
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap">
      <p class="kicker">Common questions</p>
      <h2>Sugar wholesale: what buyers ask</h2>
      {qa([("What is the price of a 50 kg sugar bag today?","Sugar prices move almost daily. WhatsApp us your quantity and town and we reply with today's 50 kg bag price, delivered."),("Do you supply sugar in Bankura, Asansol and Durgapur?","Yes, on our regular routes across Purulia, Bankura and Paschim Bardhaman districts."),("Can I order sugar for a wedding or function?","Yes. Bulk sugar for sweet makers, caterers, weddings and functions is welcome."),("Is there a minimum order?","No minimum order. First orders from new shops are on cash or advance.")])}
    </div>
  </section>''',
  "Sugar delivered across West Bengal and Jharkhand")

page("city-gold-tea",
  "City Gold Tea Super Stockist in Purulia | Dealership in Bankura, Asansol",
  "City Gold tea super stockist in Raghunathpur, Purulia. Every pack from ₹1 sachets to 250 gm and jars, for shops and sub-distributors. City Gold dealerships open in new towns.",
  "City Gold tea", "City Gold tea super stockist in Purulia",
  "Arnav And Sahil Trading supplies City Gold tea in every pack size, from ₹1 sachets to 250 gm, to kirana shops, retailers and sub-distributors across West Bengal and Jharkhand. Dealerships are open in new towns.",
  ("সিটি গোল্ড চা-এর সুপার স্টকিস্ট, রঘুনাথপুর", "सिटी गोल्ड चाय के सुपर स्टॉकिस्ट, रघुनाथपुर"),
  "tea.jpg", "Hi, I found your City Gold tea page. Please share today's rate for: ",
  f'''  <section>
    <div class="wrap">
      <p class="kicker">City Gold tea</p>
      <h2>Every pack size, from the area super stockist</h2>
      {packs([("250 gm, 100 gm and 50 gm packs","For kirana shelves. Sold by the carton."),("₹1, ₹5 and ₹10 sachets","Fast-moving sachets for small shops, supplied in bulk bags."),("City Gold Elaichi","₹10 elaichi sachets alongside the regular range."),("Jars","City Gold tea jars for shops."),("Full cartons and bags","Shops order cartons; wholesalers and sub-distributors take bulk.")])}
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap split">
      <img src="/img/tea.jpg" alt="City Gold tea sacks at the AST warehouse" width="1400" height="1050" loading="lazy">
      <div class="prose">
        <p class="kicker">Dealerships</p>
        <h2>City Gold tea dealership in your town</h2>
        <p>Arnav And Sahil Trading is the City Gold tea super stockist for this area. We are building a network of City Gold dealers and sub-distributors in towns that do not have one yet.</p>
        <p>If you run a wholesale or retail business and want a City Gold tea distributorship or dealership in your town, WhatsApp us your shop name and town. Retail shops can also order City Gold cartons directly.</p>
        {MORE}
      </div>
    </div>
  </section>''',
  "City Gold tea across West Bengal and Jharkhand")

page("fmcg-distributor",
  "FMCG Distributor &amp; Kirana Wholesaler in Purulia, Bankura, Asansol",
  "FMCG distributor and kirana wholesaler in Raghunathpur, Purulia. Super stockist for Manpasand, Sargam, City Gold; distributor for Fortune, Jyothy Labs, Ghadi, Alife.",
  "FMCG distributor", "FMCG distributor &amp; kirana wholesaler in Purulia",
  "One supplier for everything a kirana shop reorders: oil, sugar, tea, detergent, soap, rice, atta, dal, spices and more. Super stockist and distributor for leading brands, at distributor rates.",
  ("এফএমসিজি ডিস্ট্রিবিউটর ও মুদি পাইকারি, রঘুনাথপুর", "एफएमसीजी डिस्ट्रीब्यूटर और किराना थोक, रघुनाथपुर"),
  "hero-warehouse.jpg", "Hi, I found your FMCG page. Please share today's rate for: ",
  f'''  <section>
    <div class="wrap">
      <p class="kicker">Brands and our role</p>
      <h2>Super stockist and distributor for leading brands</h2>
      {packs([("Manpasand","Super stockist. Full range."),("Sargam","Super stockist. Detergent powder, cake and bar."),("City Gold Tea","Super stockist. Every pack."),("Parag Milk","Super stockist. Gowardhan Milko and dairy."),("Fortune (AWL)","Distributor. Edible oils; Alife bath soaps."),("Jyothy Labs","Distributor. Ujala, Exo, Margo, Maxo."),("Ghadi","Distributor. Detergent powder and cake."),("Sonali &amp; Hiramoti","Distributor. Mustard oil.")])}
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap split">
      <img src="/img/tea.jpg" alt="City Gold tea stock in the Arnav And Sahil Trading warehouse" width="1400" height="1050" loading="lazy">
      <div class="prose">
        <p class="kicker">Kirana wholesale</p>
        <h2>Everything a kirana shop reorders</h2>
        <p>Edible oil, sugar and tea; rice, atta and besan; dal, posto and soya bari; detergent, soap and Ujala; salt, spices, milk powder and ghee; namkeen, biscuits, mosquito coils and agarbatti. Also stocked: HM, Gokul and Patanjali oils, Bottle Brand and Nirma soaps, Super Power detergent, Nirma salt, MP and Duta spices.</p>
        <p>Send your full list on WhatsApp and get one quote, one delivery. Brands looking for a distributor or super stockist in Purulia, Bankura or Paschim Bardhaman can also reach us on WhatsApp.</p>
        {MORE}
      </div>
    </div>
  </section>''',
  "FMCG supply across West Bengal and Jharkhand")

DISTRICTS = [
 ("purulia","Purulia district","Wholesaler in Purulia: Edible Oil, Mustard Oil, Sugar, Tea &amp; FMCG",
  "Wholesale edible oil, mustard oil, sugar, City Gold tea and FMCG for shops across Purulia district, from our base in Raghunathpur. Regular delivery routes. Rates on WhatsApp.",
  "Wholesale supplier for shops across Purulia district",
  "Our shop and warehouse are in Raghunathpur, so Purulia district is our home ground. Our vehicles cover the whole district on regular routes, delivering oil, sugar, tea and kirana goods to shops and sub-wholesalers.",
  ["Raghunathpur","Purulia town","Adra","Santaldih","Neturia","Santuri","Kashipur","Para","Anara","Hura","Puncha","Manbazar","Jhalda","Balarampur","Baghmundi","Barabazar","Bundwan","Arsha","Dubra","Cheliyama","Every village in the district"],
  "hero-warehouse.jpg"),
 ("bankura","Bankura district","Wholesaler for Bankura: Edible Oil, Mustard Oil, Sugar &amp; City Gold Tea",
  "Wholesale edible oil, mustard oil, sugar, City Gold tea and FMCG delivered to shops across the whole of Bankura district, including Bishnupur, Khatra and Sonamukhi, from Raghunathpur. Distributor rates. Rates on WhatsApp.",
  "Wholesale supplier delivering to Bankura district",
  "We cover the whole of Bankura district. Shops and wholesalers from Bankura town to Bishnupur, Khatra and Sonamukhi buy oil, sugar, City Gold tea and kirana goods from us at distributor rates, delivered on our regular routes from Raghunathpur.",
  ["Bankura town","Bishnupur","Khatra","Sonamukhi","Barjora","Mejia","Saltora","Gangajalghati","Chhatna","Onda","Indpur","Raipur","Simlapal","Taldangra","Kotulpur","Joypur","Patrasayer","Indas","Every village in the district"],
  "tins.jpg"),
 ("asansol-durgapur","Asansol &amp; Durgapur","Wholesaler for Asansol &amp; Durgapur: Edible Oil, Mustard Oil, Sugar, Tea",
  "Wholesale edible oil, mustard oil, sugar, City Gold tea and FMCG delivered to shops in Asansol, Durgapur, Kulti, Raniganj and all of Paschim Bardhaman from Raghunathpur. Rates on WhatsApp.",
  "Wholesale supplier for Asansol, Durgapur and Paschim Bardhaman",
  "We deliver oil, sugar, City Gold tea and kirana goods to shops and sub-wholesalers across the whole of Paschim Bardhaman district, from Asansol, Kulti and Barakar to Raniganj, Andal and Durgapur, on our regular routes from Raghunathpur.",
  ["Asansol","Durgapur","Kulti","Barakar","Raniganj","Jamuria","Andal","Pandabeswar","Salanpur","Chittaranjan","Kanksa","Panagarh","Faridpur","Every town in the district"],
  "oil.jpg"),
]
# Sahil 19 Dec: AST covers the whole of Purulia, Bankura and Paschim Bardhaman districts.
for slug, crumb, title, desc, h1, intro, towns, img in DISTRICTS:
    tl = "".join(f"<li>{t}</li>" for t in towns)
    body = f'''  <section>
    <div class="wrap">
      <p class="kicker">What we supply in {crumb}</p>
      <h2>Oil, sugar, tea and kirana goods at distributor rates</h2>
      {packs([("Edible oil","Soyabean, palm, sunflower and rice bran oil in 15 kg tins, 15 L jars and cartons. <a href='/edible-oil/'>Edible oil →</a>"),("Mustard oil","Fortune Kachi Ghani, Sonali, Hiramoti, Dhara in 15 kg tins, jars and pouches. <a href='/mustard-oil/'>Mustard oil →</a>"),("Sugar","50 kg bags, quintal lots and truckloads. <a href='/sugar/'>Sugar →</a>"),("City Gold tea","Super stockist. Every pack, dealerships open. <a href='/city-gold-tea/'>City Gold →</a>"),("FMCG","Manpasand, Sargam, Ujala, Exo, Margo, Ghadi, Alife and more. <a href='/fmcg-distributor/'>FMCG →</a>")])}
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap prose">
      <p class="kicker">Towns we serve in {crumb}</p>
      <h2>We cover the whole district</h2>
      <ul class="towns" style="justify-content:flex-start;margin-left:0">{tl}</ul>
      <p>WhatsApp your list with your shop name and town. We reply with today's rates and the next delivery day for your area. No minimum order; first orders from new shops are on cash or advance.</p>
      {MORE}
    </div>
  </section>'''
    page(slug, title, desc, crumb, h1, intro, None, img, f"Hi, I am a shop in {crumb.replace('&amp;','and')}. Please share today's rate for: ", body, "Our full delivery area")

# ---------- articles (monthly guides) ----------
# Each article is tools/articles/<YYYY-MM>-<name>.html: a <!--meta {json} --> block, then the body HTML.
import glob, os, html as _h
ARTS = []
for f in sorted(glob.glob("tools/articles/*.html")):
    raw = open(f).read()
    m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->\s*(.*)', raw, re.S)
    meta = json.loads(m.group(1)); meta["body"] = m.group(2).strip(); ARTS.append(meta)
ARTS.sort(key=lambda a: a["date"], reverse=True)

def fmt_date(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

def shell(url, title, desc, img, ld, wa_text, main, og_type="website"):
    lds = "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=1)}\n</script>' for x in ld)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0f2e20">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Arnav And Sahil Trading">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/{img}">
<link rel="icon" type="image/png" href="/img/ast-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Oswald:wght@600;700&family=Noto+Sans+Bengali:wght@500&family=Noto+Sans+Devanagari:wght@500&display=swap">
<link rel="stylesheet" href="/assets/site.css?v=2">
<link rel="stylesheet" href="/assets/sub.css?v=3">
{lds}
</head>
<body>

{header(wa_text)}

<main>
{main}
</main>

{footer(wa_text)}
</body>
</html>
'''

for a in ARTS:
    url = f"{SITE}/articles/{a['slug']}/"
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/articles/"},
              {"@type": "ListItem", "position": 3, "name": a["h1"], "item": url}]},
          {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
           "image": SITE + "/img/" + a["img"], "datePublished": a["date"], "dateModified": a.get("updated", a["date"]),
           "mainEntityOfPage": url, "inLanguage": "en-IN",
           "author": {"@type": "Organization", "name": "Arnav And Sahil Trading", "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": "Arnav And Sahil Trading", "logo": {"@type": "ImageObject", "url": SITE + "/img/ast-logo.png"}}}]
    others = "".join(f'<li><a href="/articles/{o["slug"]}/">{o["h1"]}</a></li>' for o in ARTS if o is not a)[:4000]
    main = f'''  <article class="art">
    <div class="wrap">
      <div class="crumbs"><a href="/">Home</a> › <a href="/articles/">Guides</a></div>
      <h1>{a["h1"]}</h1>
      <p class="meta">By Arnav And Sahil Trading, Raghunathpur · {fmt_date(a["date"])}</p>
      <p class="lead">{a["intro"]}</p>
      <img class="hero" src="/img/{a["img"]}" alt="{a["img_alt"]}" width="1600" height="1200">
      <div class="prose">
{a["body"]}
      </div>
      <div class="cta-box">
        <b>Need today's wholesale rate?</b>
        <p>Send your item, pack and quantity on WhatsApp. No minimum order.</p>
        <a class="btn wa" href="{wa(a["wa"])}" target="_blank" rel="noopener">{WA_SVG} WhatsApp for today's rate</a>
      </div>
      {('<div class="prose"><h2>More guides</h2><ul>' + others + '</ul></div>') if others else ''}
      {MORE}
    </div>
  </article>
  {visit(a["wa"])}'''
    os.makedirs(f"articles/{a['slug']}", exist_ok=True)
    open(f"articles/{a['slug']}/index.html", "w").write(shell(url, a["title"], a["desc"], a["img"], ld, a["wa"], main, "article"))

if ARTS:
    IDX_WA = "Hi, I found your guides page. Please share today's rate for: "
    cards = "".join(f'''<a class="gcard" href="/articles/{a["slug"]}/"><img src="/img/{a["img"]}" alt="" width="1600" height="1200" loading="lazy"><span class="d">{fmt_date(a["date"])}</span><b>{a["h1"]}</b><p>{a["desc"]}</p></a>''' for a in ARTS)
    main = f'''  <section class="art">
    <div class="wrap">
      <div class="crumbs"><a href="/">Home</a> › Guides</div>
      <h1>Guides for shop owners and wholesalers</h1>
      <p class="lead">Plain, practical guides on buying edible oil, sugar, tea and FMCG wholesale in Purulia, Bankura and Paschim Bardhaman. A new guide every month.</p>
      <div class="guides">{cards}</div>
    </div>
  </section>'''
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "url": SITE + "/articles/", "name": "Guides | Arnav And Sahil Trading", "about": STORE}]
    os.makedirs("articles", exist_ok=True)
    open("articles/index.html", "w").write(shell(SITE + "/articles/", "Wholesale Buying Guides for Shops | Arnav And Sahil Trading",
        "Practical guides for kirana shops and wholesalers in Purulia, Bankura and Asansol on buying edible oil, sugar, City Gold tea and FMCG.", ARTS[0]["img"], ld, IDX_WA, main))

# ---------- sitemap.xml + llms.txt guides list ----------
import datetime as _dt
CORE = ["", "edible-oil/", "mustard-oil/", "sugar/", "city-gold-tea/", "fmcg-distributor/", "purulia/", "bankura/", "asansol-durgapur/"]
old = open("sitemap.xml").read() if os.path.exists("sitemap.xml") else ""
def lastmod(path, default):
    m = re.search(re.escape(f"<loc>{SITE}/{path}</loc><lastmod>") + r"([\d-]+)", old)
    return m.group(1) if m else default
today = _dt.date.today().isoformat()
rows = [(p, lastmod(p, today)) for p in CORE]
if ARTS:
    rows.append(("articles/", ARTS[0]["date"]))
    rows += [(f"articles/{a['slug']}/", a.get("updated", a["date"])) for a in ARTS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{d}</lastmod></url>\n" for p, d in rows) + "</urlset>\n"
open("sitemap.xml", "w").write(sm)
if ARTS:
    llms = open("llms.txt").read()
    llms = re.sub(r"\n## Guides\n.*?(?=\n## |\Z)", "", llms, flags=re.S)
    g = "\n## Guides\n" + "".join(f"- {_h.unescape(a['title'])}: {SITE}/articles/{a['slug']}/\n" for a in ARTS)
    llms = llms.replace("\n## Contact", g + "\n## Contact")
    open("llms.txt", "w").write(llms)

# ---------- home: refresh header/footer ----------
home = open("index.html").read()
HOME_WA = "Hi, I found you on your website. Please share today's rate for: "
home = re.sub(r'<header class="top">.*?</header>', header(HOME_WA).replace('href="#visit"', 'href="#visit"'), home, flags=re.S)
home = re.sub(r'<footer>.*?</body>', footer(HOME_WA) + "\n</body>", home, flags=re.S)
if '/assets/sub.css?v=2' not in home:
    home = home.replace('<link rel="stylesheet" href="/assets/site.css?v=2">', '<link rel="stylesheet" href="/assets/site.css?v=2">\n<link rel="stylesheet" href="/assets/sub.css?v=2">')
open("index.html", "w").write(home)
print("built")
