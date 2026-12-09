#!/usr/bin/env python3
"""สร้างเว็บ แป๊บเดียว (PepDiao) ทุกหน้า
แก้ข้อมูลด้านล่าง แล้วรัน:  python3 tools/build.py
(ไม่รันก็ได้ ไฟล์ HTML ที่สร้างเสร็จแล้วอยู่ครบ แก้ตรงๆ ในไฟล์ได้เลย)"""
import os, html, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ================= ตั้งค่าเว็บ (แก้ตรงนี้) =================
SITE = "https://pepdiao.com"          # โดเมนจริงของคุณ (ใช้ใน canonical / sitemap)
BRAND = "แป๊บเดียว"
BRAND_EN = "PepDiao"
CONTACT = dict(email="hello@pepdiao.com", line="@your-line-id", fb="https://facebook.com/your-page")
CWS_URL = ""                           # ลิงก์ Chrome Web Store ของ Clip Poster Helper (ว่าง = ปุ่มติดตั้งยังกดไม่ได้)
UPDATED = "9 ธ.ค. 2026"

PRODUCTS = [
    dict(slug="clip-poster-helper", name="Clip Poster Helper", icon="▶", live=True,
         img="images/clip-poster-helper.png",
         desc="เลือกแถวจาก Google Sheet แล้วระบบเปิดหน้าอัปโหลดคลิป ใส่ caption และตั้งเวลาให้ทีละรายการ คุณตรวจแล้วกดโพสต์เอง",
         desc_en="Pick rows from Google Sheets and it opens each upload page, fills the caption and sets the schedule. You review, then post.",
         date="ธ.ค. 2026 – ปัจจุบัน", date_en="Dec 2026 – Present", price="฿199/เดือน", price_en="฿199/mo",
         tags=["Chrome Extension", "Google Sheets", "Side Panel"]),
    dict(slug="", name="ส่วนขยายตัวถัดไป", name_en="Next extension", icon="+", live=False,
         desc="กำลังพัฒนา เมื่อพร้อมจะขึ้นที่นี่", desc_en="In development. It will appear here when ready.",
         date="เร็วๆ นี้", date_en="Coming soon", price="เร็วๆ นี้", price_en="Coming soon", tags=["Chrome Extension"]),
]
PLANS = [
    dict(name="สินค้าสำเร็จรูป", name_en="Ready-made", price="฿199", per="/เดือน/ตัว", per_en="/mo per tool", to="products",
         items=["ติดตั้งแล้วใช้ได้ทันที", "คู่มือและเมนูเป็นภาษาไทย", "อัปเดตเวอร์ชันใหม่ให้"]),
    dict(name="ปรับแต่งเพิ่ม", name_en="Customize", price="คุยตามงาน", per="", per_en="", to="contact",
         items=["ปรับฟีเจอร์จากสินค้าเดิม", "เพิ่มแพลตฟอร์มที่ต้องการ", "ประเมินราคาก่อนเริ่มงาน"]),
    dict(name="รับทำ Extension ตามสั่ง", name_en="Built for you", price="เริ่มต้น ฿—", per="", per_en="", to="contact",
         items=["คุยโจทย์และขอบเขตงาน", "พัฒนาและทดสอบ", "ช่วยส่งขึ้น Chrome Web Store"]),
]
FAQ = [
    ("ติดตั้งยังไง", "เปิดหน้าสินค้าที่ต้องการ แล้วกดปุ่มติดตั้งจาก Chrome Web Store จากนั้นปักหมุดไอคอนไว้ที่แถบเครื่องมือ ดูขั้นตอนเต็มได้ที่หน้าคู่มือการใช้งาน"),
    ("ใช้กับเบราว์เซอร์อะไรได้บ้าง", "ใช้กับ Google Chrome เป็นหลัก เบราว์เซอร์ที่ใช้ Chromium (เช่น Edge, Brave) อาจใช้ได้ แต่ยังไม่รับประกันทุกรุ่น"),
    ("ส่วนขยายกดโพสต์แทนฉันเลยไหม", "ขึ้นกับการตั้งค่า โหมดกดยืนยันและตรวจผลอัตโนมัติปิดอยู่เป็นค่าเริ่มต้น คุณตรวจแล้วกดโพสต์เองได้ และเลือกเปิดโหมดอัตโนมัติเมื่อมั่นใจ"),
    ("ถ้าระบบเจอข้อผิดพลาดระหว่างวนคิว จะเกิดอะไรขึ้น", "ระบบจะหยุดคิวทันทีเมื่อเจอข้อผิดพลาดหรือไม่แน่ใจ และมีปุ่ม Health Check กับ Debug log ให้ตรวจสอบสาเหตุ"),
    ("แพลตฟอร์มเปลี่ยนหน้าเว็บแล้วส่วนขยายจะพังไหม", "เป็นไปได้ เพราะหน้าเว็บของแพลตฟอร์มเปลี่ยนได้โดยไม่แจ้งล่วงหน้า เราจะออกเวอร์ชันแก้ให้และบอกไว้ในหน้าประกาศอัปเดต"),
    ("ต้องทำตามกฎของแพลตฟอร์มไหม", "ต้องครับ คุณเป็นผู้รับผิดชอบการใช้งานบัญชีของคุณ ควรอ่านเงื่อนไขของแต่ละแพลตฟอร์มเรื่องการใช้เครื่องมืออัตโนมัติก่อนเปิดโหมดอัตโนมัติ"),
    ("ขอคืนเงินได้ไหม", "ดูรายละเอียดที่หน้านโยบายการคืนเงิน"),
]
# ===========================================================

e = lambda s: html.escape(s, quote=True)

def T(th, en=None):
    """ข้อความไทย (ถ้ามีอังกฤษ จะสลับได้เมื่อกดเปลี่ยนภาษา)"""
    return e(th) if en is None else '<span data-en="%s">%s</span>' % (e(en), e(th))

NAV = [("work", "ผลงาน", "Works"), ("products", "สินค้าของเรา", "Products"), ("services", "บริการและราคา", "Services & pricing"),
       ("guide", "คู่มือการใช้งาน", "Guide"), ("faq", "คำถามที่พบบ่อย", "FAQ")]
LEGAL = [("privacy", "นโยบายความเป็นส่วนตัว", "Privacy policy"), ("terms", "เงื่อนไขการใช้งาน", "Terms of use"),
         ("refund", "นโยบายการคืนเงิน", "Refund policy"), ("changelog", "ประกาศอัปเดต", "Changelog")]
PAGES = []  # (slug, indexable)

def href(slug, base):
    return base + (slug + "/" if slug else "") + "index.html"

def card(p, base, mode):
    if p["img"] if "img" in p else False:
        pv = '<div class="pv"><img src="%s%s" alt="ภาพหน้าจอ %s" loading="lazy"></div>' % (base, p["img"], e(p["name"]))
    else:
        pv = ('<div class="pv dark"><span class="lock"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="10" width="16" height="11" rx="2.5"/><path d="M8 10V7a4 4 0 018 0v3"/></svg>%s</span><div class="tags">%s</div></div>'
              % (T("กำลังพัฒนา", "In development"), "".join("<span>%s</span>" % e(t) for t in p["tags"])))
    live = p["live"]
    tag, link = ("a", ' href="%s"' % href("products/" + p["slug"], base)) if live else ("div", "")
    left = ("<b>%s</b>" % T(p["price"], p["price_en"])) if mode == "shop" else T(p["date"], p["date_en"])
    right = ((T("ดูรายละเอียด", "View details") + ' <span class="ar">→</span>') if mode == "shop" else '<span class="ar">→</span>') if live else ""
    return ('<%s class="card%s"%s>%s<div class="body"><div class="ttl"><div class="app" aria-hidden="true">%s</div><h3>%s</h3></div><p>%s</p><div class="ft"><span>%s</span><span>%s</span></div></div></%s>'
            % (tag, "" if live else " soon", link, pv, e(p["icon"]), T(p["name"], p.get("name_en")), T(p["desc"], p["desc_en"]), left, right, tag))

def head(slug, title, desc, base, noindex=False, jsonld=None):
    url = SITE + "/" + (slug + "/" if slug else "")
    full = title if slug == "" else "%s · %s" % (title, BRAND)
    img = SITE + "/images/og-image.png"
    ld = '<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False) if jsonld else ""
    return f'''<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{'noindex, follow' if noindex else 'index, follow, max-image-preview:large'}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="th_TH"><meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(full)}">
<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#0e1526">
<link rel="icon" type="image/png" href="{base}images/favicon.png"><link rel="apple-touch-icon" href="{base}images/favicon.png">
<script>try{{var t=localStorage.getItem("theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/style.css">
{ld}
</head>'''

def header(slug, base):
    links = "".join('<li><a href="%s"%s>%s</a></li>' % (href(s, base), ' aria-current="page"' if slug.split("/")[0] == s else "", T(th, en)) for s, th, en in NAV)
    return f'''<body>
<a class="skip" href="#main">{T("ข้ามไปเนื้อหา", "Skip to content")}</a>
<header class="bar"><div class="in">
<a class="logo" href="{href("", base)}"><img src="{base}images/logo.png" alt="{BRAND}"></a>
<ul class="links" id="links">{links}</ul>
<div class="tools">
<button class="sq" id="theme" aria-label="สลับโหมดสว่าง/มืด"></button>
<div class="lang"><button id="langBtn" aria-haspopup="true" aria-expanded="false"><i class="flag" id="flag"></i><span class="nm" id="langName">ไทย</span><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M6 9l6 6 6-6"/></svg></button>
<div class="menu" id="langMenu"><button data-l="th"><i class="flag"></i>ไทย</button><button data-l="en"><i class="flag en">EN</i>English</button></div></div>
<a class="cta nav" href="{href("contact", base)}">{T("ติดต่อเรา", "Contact us")}</a>
<button class="sq burger" id="burger" aria-label="เมนู" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div></div></header>
<main id="main">'''

def footer(base):
    nav = "".join('<li><a href="%s">%s</a></li>' % (href(s, base), T(th, en)) for s, th, en in NAV + [("contact", "ติดต่อเรา", "Contact us")])
    leg = "".join('<li><a href="%s">%s</a></li>' % (href(s, base), T(th, en)) for s, th, en in LEGAL)
    return f'''</main>
<footer><div class="in"><div class="fg">
<div><img class="flogo" src="{base}images/logo.png" alt="{BRAND}"><p>{T("ส่วนขยาย Chrome ภาษาไทย ที่ช่วยลดงานซ้ำๆ ของคนทำคอนเทนต์และขายของออนไลน์", "Thai-language Chrome extensions that cut repetitive work for content creators and online sellers.")}</p></div>
<nav aria-label="เมนู"><b>{T("เมนู", "Menu")}</b><ul>{nav}</ul></nav>
<nav aria-label="ข้อมูล"><b>{T("ข้อมูล", "Info")}</b><ul>{leg}</ul></nav>
</div><p class="copy">© 2026 {BRAND} ({BRAND_EN})</p></div></footer>
<script src="{base}assets/app.js"></script>
</body>
</html>'''

def write(slug, title, desc, body, noindex=False, jsonld=None):
    depth = slug.count("/") + 1 if slug else 0
    base = "../" * depth
    out = head(slug, title, desc, base, noindex, jsonld) + header(slug, base) + body(base) + footer(base)
    path = os.path.join(ROOT, slug, "index.html") if slug else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(out)
    PAGES.append((slug, not noindex))

def title_block(th, en, sub_th, sub_en):
    return '<div class="in ph"><h1>%s</h1><p class="sub">%s</p></div>' % (T(th, en), T(sub_th, sub_en))

def band(base):
    return f'''<section class="in"><div class="ask"><div><h2>{T("มีไอเดียหรืออยากได้เครื่องมือที่ยังไม่มี?", "Got an idea or need a tool we don't have yet?")}</h2>
<p>{T("เล่างานซ้ำๆ ที่คุณเสียเวลาทำทุกวัน เราอาจทำเป็นส่วนขยายตัวต่อไป", "Tell us about the repetitive task that eats your day. It might become our next extension.")}</p></div>
<a href="{href("contact", base)}">{T("ส่งไอเดียให้เรา", "Send us your idea")}</a></div></section>'''

def sec(th, en, inner, more=None, cls=""):
    m = ('<a class="more" href="%s">%s →</a>' % more) if more else ""
    return '<section class="in sec %s"><div class="sh"><h2>%s</h2>%s</div>%s</section>' % (cls, T(th, en), m, inner)

# ------------------------------------------------------------ หน้าแรก
def home(base):
    p = PRODUCTS[0]
    strip = [("ภาษาไทยทั้งหมด", "Fully in Thai", "เมนู ปุ่ม และข้อความแจ้งเตือนเป็นภาษาไทย", "Menus, buttons and messages are in Thai"),
             ("ใช้ Google Sheet ที่มีอยู่", "Works with your Sheets", "ไม่ต้องย้ายข้อมูลไปไว้ที่อื่น", "No need to move your data anywhere"),
             ("คุมได้ว่าจะกดยืนยันเอง", "You stay in control", "โหมดอัตโนมัติปิดไว้เป็นค่าเริ่มต้น", "Auto-confirm is off by default"),
             ("หยุดทันทีเมื่อเจอปัญหา", "Stops on errors", "พร้อม Health Check และ Debug log", "With Health Check and Debug log")]
    feats = [("เชื่อมต่อ Google Sheet", "Connect Google Sheets", "เลือกแถวคลิป caption และเวลาโพสต์จากชีตที่คุณใช้อยู่แล้ว", "Pick clips, captions and post times from the sheet you already use."),
             ("วนรันคิวทีละรายการ", "Run the queue", "ไล่ทำทีละคลิป ทีละแพลตฟอร์ม และอัปเดตสถานะกลับลงชีตให้", "Goes clip by clip, platform by platform, and writes the status back to the sheet."),
             ("เลือกระดับอัตโนมัติได้", "Choose your automation level", "ตรวจแล้วกดโพสต์เอง หรือเปิดโหมดกดยืนยันและตรวจผลอัตโนมัติ", "Review and post yourself, or turn on auto-confirm and result checking."),
             ("ตรวจสอบและแก้ปัญหาง่าย", "Easy to check and debug", "มีปุ่ม Health Check, Debug log และรีเซ็ตคิวเมื่อต้องเริ่มใหม่", "Health Check, Debug log and a queue reset when you need a fresh start.")]
    steps = [("ติดตั้งส่วนขยาย", "Install", "ติดตั้งจาก Chrome Web Store แล้วปักหมุดไว้ที่แถบเครื่องมือ", "Install from the Chrome Web Store and pin it to your toolbar."),
             ("เชื่อมต่อ Google Sheet", "Connect your sheet", "ใส่ชื่อไฟล์คลิป caption และเวลาโพสต์ในชีต แล้วเชื่อมต่อในแผงข้าง", "Put clip names, captions and times in the sheet, then connect it in the side panel."),
             ("ตั้งค่าโหมดทำงาน", "Set the mode", "เลือกว่าจะกดยืนยันเอง หรือให้ระบบกดและตรวจผลให้", "Choose whether to confirm yourself or let it confirm and verify."),
             ("กดวนรันคิว", "Run the queue", "ระบบเปิดหน้าอัปโหลด ใส่ caption ตั้งเวลา และบันทึกสถานะ", "It opens the upload page, fills the caption, sets the time and records the status.")]
    return f'''<section class="in hero"><div><span class="pill">{T("ส่วนขยาย Chrome ภาษาไทย", "Thai-language Chrome extensions")}</span>
<h1>{T("งานซ้ำๆ จบได้ในแป๊บเดียว", "Repetitive work, done in a flash")}</h1>
<p class="lead">{T("ส่วนขยายสำหรับคนทำคอนเทนต์และขายของออนไลน์ ลดขั้นตอนที่ต้องกดซ้ำทุกวัน เริ่มจากการโพสต์คลิปตามคิวใน Google Sheet", "Extensions for content creators and online sellers that cut the clicks you repeat every day, starting with queue-based clip posting from Google Sheets.")}</p>
<div class="acts"><a class="cta" href="{href("products", base)}">{T("ดูสินค้าของเรา", "See our products")}</a><a class="cta ghost" href="{href("guide", base)}">{T("ดูวิธีใช้งาน", "How it works")}</a></div>
<p class="micro">{T("มีคำถามก่อนซื้อ ทักมาได้ที่หน้าติดต่อเรา", "Questions before buying? Message us on the contact page.")}</p></div>
{card(p, base, "work")}</section>
<section class="in"><div class="strip">{"".join('<div><b>%s</b><span>%s</span></div>' % (T(a, b), T(c, d)) for a, b, c, d in strip)}</div></section>
{sec("Clip Poster Helper ช่วยอะไรได้บ้าง", "What Clip Poster Helper does", '<div class="feats">' + "".join('<div class="f"><h3>%s</h3><p>%s</p></div>' % (T(a, b), T(c, d)) for a, b, c, d in feats) + "</div>")}
{sec("ผลงาน", "Works", '<div class="grid">' + card(PRODUCTS[0], base, "work") + card(PRODUCTS[1], base, "work") + "</div>", (href("work", base), T("ดูทั้งหมด", "View all")))}
{sec("เริ่มใช้งานอย่างไร", "How to get started", '<ol class="steps">' + "".join('<li><b>%s</b><span>%s</span></li>' % (T(a, b), T(c, d)) for a, b, c, d in steps) + "</ol>", (href("guide", base), T("อ่านคู่มือเต็ม", "Read the full guide")))}
{sec("สินค้าที่เปิดให้บริการ", "Available now", '<div class="grid">' + card(PRODUCTS[0], base, "shop") + "</div>", (href("products", base), T("ดูทั้งหมด", "View all")))}
{band(base)}'''

def page_work(base):
    return title_block("ผลงาน", "Works", "ส่วนขยายที่เราพัฒนาและใช้งานจริง", "Extensions we build and use in real work") + \
        '<section class="in"><div class="grid">%s</div></section>' % "".join(card(p, base, "work") for p in PRODUCTS) + band(base)

def page_products(base):
    return title_block("สินค้าของเรา", "Products", "ติดตั้งแล้วใช้ได้เลย ราคาชัดเจน", "Install and go, with clear pricing") + \
        '<section class="in"><div class="grid">%s</div></section>' % "".join(card(p, base, "shop") for p in PRODUCTS) + band(base)

def page_services(base):
    pl = "".join('<div class="card plan"><h3>%s</h3><div class="price">%s<small>%s</small></div><ul>%s</ul><a class="cta" href="%s">%s</a></div>'
                 % (T(p["name"], p["name_en"]), e(p["price"]), T(p["per"], p["per_en"]) if p["per"] else "", "".join("<li>%s</li>" % e(i) for i in p["items"]),
                    href(p["to"], base), T("ดูสินค้า", "See products") if p["to"] == "products" else T("ปรึกษาเรา", "Talk to us")) for p in PLANS)
    return title_block("บริการและราคา", "Services & pricing", "เลือกแบบที่เหมาะกับงานของคุณ", "Pick what fits your workflow") + \
        '<section class="in"><div class="grid">%s</div></section>' % pl + band(base)

def page_guide(base):
    def ol(items): return "<ol>" + "".join("<li>%s</li>" % e(i) for i in items) + "</ol>"
    return title_block("คู่มือการใช้งาน", "Guide", "จากติดตั้งจนวนรันคิวครั้งแรก", "From install to your first queue run") + f'''
<section class="in prose">
<h2 id="install">1. ติดตั้งส่วนขยาย</h2>
{ol(["เปิดหน้าสินค้า Clip Poster Helper แล้วกดปุ่มติดตั้งจาก Chrome Web Store", "กดไอคอนจิ๊กซอว์ที่แถบเครื่องมือของ Chrome แล้วกดปักหมุดส่วนขยายไว้", "คลิกไอคอนส่วนขยายเพื่อเปิดแผงข้าง (Side Panel)"])}
<h2 id="sheet">2. เตรียมและเชื่อมต่อ Google Sheet</h2>
{ol(["สร้างชีตที่ใส่ข้อมูลคลิปแถวละหนึ่งรายการ เช่น ชื่อไฟล์คลิป caption เวลาโพสต์ และแพลตฟอร์ม", "เปิดหัวข้อ การเชื่อมต่อชีต ในแผงข้างของส่วนขยาย", "ทำตามขั้นตอนบนหน้าจอเพื่อเชื่อมต่อชีตที่ต้องการ"])}
<h2 id="mode">3. ตั้งค่าโหมดการทำงาน</h2>
<p>ในหัวข้อ การทำงาน มีสวิตช์สองตัว</p>
<ul><li><b>ให้โปรแกรมกดยืนยันและตรวจผลอัตโนมัติ</b> ปิดไว้เป็นค่าเริ่มต้น ถ้าเปิด ระบบจะตรวจความพร้อมก่อนกด กดยืนยันให้ แล้วตรวจสัญญาณว่าโพสต์สำเร็จ</li>
<li><b>ปิดแท็บให้เมื่อโพสต์สำเร็จ</b> ช่วยไม่ให้แท็บค้างเต็มหน้าจอ</li></ul>
<p>ถ้ายังไม่มั่นใจ ให้ปิดโหมดอัตโนมัติไว้ก่อน แล้วตรวจและกดโพสต์เอง</p>
<h2 id="run">4. วนรันคิว</h2>
{ol(["กดปุ่ม ตรวจสุขภาพระบบ (Health Check) เพื่อเช็กความพร้อมก่อนเริ่ม", "กดปุ่ม วนรันคิวอัตโนมัติ ระบบจะทำทีละคลิป ทีละแพลตฟอร์ม และอัปเดตสถานะลงชีต", "ดูสรุปด้านล่างว่า ทั้งหมด ลงแล้ว รอโพสต์ และต้องตรวจ อย่างละกี่รายการ"])}
<p>ถ้าระบบเจอข้อผิดพลาดหรือไม่แน่ใจ จะหยุดคิวทันที เพื่อไม่ให้โพสต์ผิดพลาดต่อเนื่อง</p>
<h2 id="trouble">5. แก้ปัญหาเบื้องต้น</h2>
<ul><li><b>คิวหยุดกลางทาง</b> เปิด Debug log ดูข้อความล่าสุด กดคัดลอก log แล้วส่งให้เราทางหน้าติดต่อเรา</li>
<li><b>อยากเริ่มใหม่ทั้งหมด</b> กดปุ่ม รีเซ็ตคิวทั้งหมด / เริ่มต้นใหม่</li>
<li><b>แพลตฟอร์มเปลี่ยนหน้าเว็บ</b> ตรวจหน้าประกาศอัปเดตว่ามีเวอร์ชันแก้หรือยัง</li></ul>
<p class="note">ข้อควรรู้: คุณเป็นผู้รับผิดชอบการใช้งานบัญชีของคุณ ควรอ่านเงื่อนไขของแต่ละแพลตฟอร์มเรื่องเครื่องมืออัตโนมัติก่อนเปิดโหมดอัตโนมัติ</p>
</section>''' + band(base)

def page_faq(base):
    return title_block("คำถามที่พบบ่อย", "FAQ", "คำตอบสำหรับเรื่องที่ถามบ่อย", "Answers to common questions") + \
        '<section class="in narrow">%s</section>' % "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), e(a)) for q, a in FAQ) + band(base)

def page_contact(base):
    return title_block("ติดต่อเรา", "Contact us", "มีไอเดียหรือเจอปัญหา ทักมาได้เลย", "Got an idea or a problem? Message us") + f'''
<section class="in"><div class="grid">
<a class="card contact" href="mailto:{CONTACT["email"]}"><span>Email</span><b>{e(CONTACT["email"])}</b></a>
<div class="card contact"><span>LINE</span><b>{e(CONTACT["line"])}</b></div>
<a class="card contact" href="{e(CONTACT["fb"])}" rel="noopener"><span>Facebook</span><b>{e(CONTACT["fb"].replace("https://", ""))}</b></a></div></section>
<section class="in narrow"><form class="form" id="cf" data-mail="{e(CONTACT["email"])}">
<label>{T("ชื่อ", "Name")}<input name="n" required></label>
<label>{T("อีเมลหรือ LINE สำหรับติดต่อกลับ", "Email or LINE to reply to")}<input name="c" required></label>
<label>{T("เรื่องที่ต้องการสอบถาม", "Your message")}<textarea name="m" rows="5" required></textarea></label>
<button class="cta" type="submit">{T("ส่งข้อความ", "Send message")}</button>
<p class="micro">{T("กดแล้วจะเปิดโปรแกรมอีเมลของคุณพร้อมข้อความที่กรอก", "This opens your email app with your message filled in.")}</p></form></section>'''

def prose(th, en, sub, secs):
    def body(base):
        inner = "".join("<h2>%s</h2>%s" % (e(h), "".join("<p>%s</p>" % e(x) for x in ps)) for h, ps in secs)
        return title_block(th, en, sub, sub) + '<section class="in prose">%s<p class="note">อัปเดตล่าสุด: %s</p></section>' % (inner, UPDATED)
    return body

PRIVACY = [
    ("ภาพรวม", ["นโยบายนี้อธิบายว่าส่วนขยายและเว็บไซต์ของ %s (%s) เข้าถึง ใช้ และเก็บข้อมูลอะไรบ้าง ติดต่อเรา: %s" % (BRAND, BRAND_EN, CONTACT["email"])]),
    ("ข้อมูลที่ส่วนขยายเข้าถึง", ["ข้อมูลใน Google Sheet ที่คุณเลือกเชื่อมต่อ เช่น ชื่อไฟล์คลิป caption เวลาโพสต์ และสถานะ ใช้เพื่อสร้างคิวและอัปเดตสถานะกลับลงชีตของคุณเท่านั้น",
                                "เนื้อหาหน้าเว็บของแพลตฟอร์มที่คุณสั่งให้ส่วนขยายทำงาน (เช่น หน้าอัปโหลด) เท่าที่จำเป็นต่อการกรอกข้อมูลและตรวจผล",
                                "ค่าตั้งค่าและบันทึกการทำงาน (Debug log) [ยืนยันก่อนเผยแพร่: เก็บไว้ในเครื่องของผู้ใช้เท่านั้นหรือไม่]"]),
    ("สิ่งที่เราไม่ทำ", ["[ยืนยันก่อนเผยแพร่] เราไม่เก็บรหัสผ่านของบัญชีแพลตฟอร์มของคุณ", "[ยืนยันก่อนเผยแพร่] เราไม่ขายข้อมูลของคุณให้บุคคลที่สาม"]),
    ("สิทธิ์ที่ส่วนขยายขอ", ["[ใส่รายการสิทธิ์จากไฟล์ manifest.json ของส่วนขยาย พร้อมเหตุผลที่ต้องใช้แต่ละข้อ]"]),
    ("การลบข้อมูล", ["ถอนการติดตั้งส่วนขยายเพื่อหยุดการเข้าถึงข้อมูลทั้งหมด และสามารถยกเลิกการเชื่อมต่อ Google Sheet ได้จากบัญชี Google ของคุณ"]),
    ("การเปลี่ยนแปลงนโยบาย", ["หากมีการเปลี่ยนแปลง เราจะแก้ไขหน้านี้และปรับวันที่อัปเดตล่าสุด"]),
]
TERMS = [
    ("การยอมรับเงื่อนไข", ["เมื่อติดตั้งหรือใช้ส่วนขยายของ %s ถือว่าคุณยอมรับเงื่อนไขนี้" % BRAND]),
    ("การใช้งาน", ["คุณใช้ส่วนขยายกับบัญชีและเนื้อหาที่คุณมีสิทธิ์ใช้งานเท่านั้น และต้องไม่ใช้เพื่อการที่ผิดกฎหมาย",
                   "คุณเป็นผู้รับผิดชอบการปฏิบัติตามเงื่อนไขของแพลตฟอร์มที่คุณนำเนื้อหาไปโพสต์ รวมถึงข้อกำหนดเรื่องเครื่องมืออัตโนมัติ"]),
    ("ข้อจำกัดความรับผิด", ["แพลตฟอร์มภายนอกอาจเปลี่ยนหน้าเว็บหรือกฎได้โดยไม่แจ้งล่วงหน้า ส่วนขยายจึงอาจทำงานผิดพลาดหรือหยุดทำงานได้ เราไม่รับประกันผลลัพธ์ในทุกกรณี และจะพยายามออกเวอร์ชันแก้ไขให้เหมาะสม"]),
    ("การชำระเงินและการยกเลิก", ["[ใส่รายละเอียดวิธีชำระเงิน รอบบิล และวิธียกเลิกสมาชิกของคุณ]"]),
    ("ทรัพย์สินทางปัญญา", ["ซอฟต์แวร์ ชื่อ และโลโก้เป็นของ %s ห้ามคัดลอก ดัดแปลง หรือจำหน่ายต่อโดยไม่ได้รับอนุญาต" % BRAND]),
    ("การเปลี่ยนแปลงเงื่อนไข", ["เราอาจปรับเงื่อนไขนี้ได้ โดยจะแก้ไขหน้านี้และปรับวันที่อัปเดตล่าสุด"]),
]
REFUND = [
    ("นโยบายการคืนเงิน", ["[ใส่นโยบายของคุณ เช่น คืนเงินได้ภายในกี่วันหลังซื้อ เงื่อนไขที่ไม่คืนเงิน และวิธีขอคืนเงิน]", "ขอคืนเงินหรือสอบถามได้ที่ %s" % CONTACT["email"]]),
]

def page_changelog(base):
    return title_block("ประกาศอัปเดต", "Changelog", "สิ่งที่เปลี่ยนในแต่ละเวอร์ชัน", "What changed in each version") + f'''
<section class="in narrow"><div class="card log"><h3>Clip Poster Helper 1.0.0</h3><span class="date">{UPDATED}</span>
<ul><li>เปิดตัวเวอร์ชันแรก</li><li>เชื่อมต่อ Google Sheet และวนรันคิวทีละคลิป ทีละแพลตฟอร์ม</li><li>โหมดกดยืนยันและตรวจผลอัตโนมัติ (ปิดเป็นค่าเริ่มต้น)</li><li>Health Check, Debug log และรีเซ็ตคิว</li></ul></div></section>'''

def page_detail(base):
    p = PRODUCTS[0]
    if CWS_URL:
        btn = '<a class="cta wide" href="%s" rel="noopener">%s</a>' % (e(CWS_URL), T("ติดตั้งจาก Chrome Web Store", "Install from Chrome Web Store"))
    else:
        btn = '<span class="cta wide off" aria-disabled="true">%s</span>' % T("กำลังเตรียมเปิดให้ติดตั้ง", "Install coming soon")
    feats = ["เชื่อมต่อ Google Sheet", "วนรันคิวทีละคลิป ทีละแพลตฟอร์ม", "อัปเดตสถานะลงชีตอัตโนมัติ", "โหมดกดยืนยันและตรวจผลอัตโนมัติ (ปิดเป็นค่าเริ่มต้น)",
             "ปิดแท็บให้เมื่อโพสต์สำเร็จ (เลือกเปิดได้)", "หยุดคิวทันทีเมื่อเจอข้อผิดพลาด", "Health Check และ Debug log", "สรุปสถานะ ลงแล้ว / รอโพสต์ / ต้องตรวจ"]
    return f'''<div class="in crumb"><a href="{href("products", base)}">{T("สินค้าของเรา", "Products")}</a> / {e(p["name"])}</div>
<section class="in detail"><div>
<div class="ttl big"><div class="app" aria-hidden="true">▶</div><h1>{e(p["name"])}</h1></div>
<p class="lead">{T(p["desc"], p["desc_en"])}</p>
<h2>{T("ความสามารถ", "Features")}</h2><ul class="tick">{"".join("<li>%s</li>" % e(f) for f in feats)}</ul>
<h2>{T("ภาพหน้าจอ", "Screenshot")}</h2><figure class="shot"><img src="{base}{p["img"]}" alt="แผงข้างของ Clip Poster Helper แสดงโหมดการทำงานและสถานะคิว" loading="lazy"></figure>
</div>
<aside class="buy card"><div class="price">{T(p["price"], p["price_en"])}</div>{btn}
<a class="cta ghost wide" href="{href("guide", base)}">{T("อ่านคู่มือการใช้งาน", "Read the guide")}</a>
<p class="micro">{T("ใช้กับ Google Chrome ดูสิ่งที่ส่วนขยายเข้าถึงได้ที่", "Works with Google Chrome. See what the extension accesses in the")} <a href="{href("privacy", base)}">{T("นโยบายความเป็นส่วนตัว", "privacy policy")}</a></p></aside></section>''' + band(base)

# ------------------------------------------------------------ CSS / JS
CSS = r'''
:root{--font:"Sarabun","Noto Sans Thai",system-ui,sans-serif;--bg:#f5f6f8;--surface:#fff;--ink:#0e1526;--muted:#566075;--line:#e1e5ee;--btn:#0e1526;--btn-ink:#fff;--accent:#f28c28;--accent-ink:#9a4b00;--soft:#eef0f5;--dark:#0b1220;--chip:#1c2540;--chip-ink:#e8ecf7;--ok:#14825a}
[data-theme="dark"]{--bg:#0b101d;--surface:#141b2d;--ink:#eef1f8;--muted:#a3adc2;--line:#243049;--btn:#f2f4fa;--btn-ink:#0e1526;--accent-ink:#ffb36b;--soft:#1b2540;--dark:#070b14;--ok:#4fd6a0}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);font-size:19px;line-height:1.6}
a{color:inherit;text-decoration:none}button{font:inherit;color:inherit;cursor:pointer}img{max-width:100%}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px;border-radius:8px}
.skip{position:absolute;left:-999px;top:8px;background:var(--btn);color:var(--btn-ink);padding:8px 16px;border-radius:8px;z-index:50}.skip:focus{left:8px}
.in{max-width:1100px;margin:0 auto;padding:0 24px}
.bar{background:var(--surface);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:20}
.bar .in{display:flex;align-items:center;gap:26px;height:76px}
.logo{display:flex;align-items:center}.logo img{height:40px;width:auto;display:block}
[data-theme="dark"] .logo img{background:#fff;border-radius:10px;padding:4px 10px}
.links{display:flex;gap:24px;flex:1;margin:0;padding:0;list-style:none;font-size:18px}
.links a{color:var(--muted);padding:6px 0;border-bottom:2px solid transparent;white-space:nowrap}
.links a:hover{color:var(--ink)}.links a[aria-current="page"]{color:var(--ink);font-weight:600;border-color:var(--accent)}
.tools{display:flex;align-items:center;gap:10px}
.sq{width:44px;height:44px;border-radius:12px;border:1px solid var(--line);background:var(--surface);display:grid;place-items:center}.sq:hover{background:var(--soft)}
.lang{position:relative}.lang>button{height:44px;border-radius:12px;border:1px solid var(--line);background:var(--surface);padding:0 12px;display:flex;align-items:center;gap:8px;font-size:17px}
.flag{width:22px;height:15px;border-radius:2px;background:linear-gradient(#a51931 0 16%,#f4f5f8 16% 33%,#2d2a4a 33% 67%,#f4f5f8 67% 84%,#a51931 84%);border:1px solid rgba(0,0,0,.15);display:inline-grid;place-items:center;font-style:normal}
.flag.en{background:#1d3a8a;color:#fff;font-size:9px;font-weight:700}
.menu{position:absolute;right:0;top:50px;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:6px;min-width:150px;display:none;box-shadow:0 14px 30px -14px rgba(0,0,0,.3)}.menu.open{display:block}
.menu button{display:flex;gap:10px;align-items:center;width:100%;border:0;background:transparent;padding:9px 10px;border-radius:8px;text-align:left}.menu button:hover{background:var(--soft)}
.cta{display:inline-flex;align-items:center;justify-content:center;height:46px;padding:0 22px;border-radius:12px;background:var(--btn);color:var(--btn-ink);font-weight:600;font-size:18px;white-space:nowrap;border:2px solid var(--btn)}
.cta:hover{filter:brightness(1.15)}.cta.ghost{background:transparent;color:var(--ink);border-color:var(--line)}.cta.wide{width:100%;margin-top:10px}.cta.off{opacity:.55;cursor:not-allowed}
.burger{display:none}
main{min-height:70vh;padding-bottom:80px}
h1{font-size:clamp(40px,6.2vw,62px);line-height:1.15;margin:0 0 14px;font-weight:700}
h2{font-size:clamp(26px,3.6vw,34px);line-height:1.3;margin:0}h3{margin:0}
.ph{padding-top:64px}.sub{font-size:clamp(20px,2.6vw,25px);color:var(--muted);margin:0 0 44px;max-width:34em}
.lead{font-size:clamp(20px,2.4vw,23px);color:var(--muted);max-width:32em;margin:0 0 26px}
.pill{display:inline-block;background:var(--soft);border:1px solid var(--line);border-radius:99px;padding:3px 16px;font-size:16px;color:var(--accent-ink);font-weight:600;margin-bottom:18px}
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center;padding-top:72px;padding-bottom:40px}
.acts{display:flex;gap:12px;flex-wrap:wrap}.micro{color:var(--muted);font-size:16px;margin:16px 0 0}.micro a{text-decoration:underline}
.strip{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;padding:18px 0}
.strip div{padding:6px 4px 6px 16px;border-left:4px solid var(--accent)}.strip b{display:block;font-size:19px}.strip span{color:var(--muted);font-size:16px;line-height:1.4;display:block}
.sec{padding-top:64px}.sh{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:26px;flex-wrap:wrap}.more{color:var(--muted);font-weight:600}.more:hover{color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));gap:30px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:26px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 1px 2px rgba(14,21,38,.04)}
a.card:hover{border-color:var(--ink)}
.pv{height:314px;background:var(--soft);overflow:hidden;border-bottom:1px solid var(--line)}.pv img{width:100%;height:100%;object-fit:cover;object-position:top center;display:block}
.pv.dark{background:var(--dark);padding:26px 30px;display:flex;flex-direction:column;justify-content:space-between;color:#c9d1e4;border-bottom:0}
.lock{display:flex;gap:10px;align-items:center;font-size:19px}.tags{display:flex;flex-wrap:wrap;gap:10px}
.tags span{background:var(--chip);color:var(--chip-ink);border:1px solid #2c3858;border-radius:99px;padding:4px 18px;font-size:18px}
.body{padding:30px;display:flex;flex-direction:column;gap:12px;flex:1}.ttl{display:flex;gap:16px;align-items:center}
.app{width:54px;height:54px;border-radius:15px;background:var(--dark);color:#fff;display:grid;place-items:center;font-size:22px;flex:none}
.body h3{font-size:26px;line-height:1.3;font-weight:600}.body p{margin:0;color:var(--muted);flex:1}
.ft{display:flex;justify-content:space-between;align-items:center;margin-top:14px;color:var(--muted);font-size:18px}.ft b{color:var(--ink)}.ft .ar{font-size:20px;color:var(--ink)}
.soon{border-style:dashed}
.feats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:18px}
.f{background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:24px 28px}.f h3{font-size:22px;margin-bottom:4px}.f p{margin:0;color:var(--muted)}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px;list-style:none;padding:0;margin:0;counter-reset:s}
.steps li{counter-increment:s;background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:22px 24px}
.steps li::before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--accent);color:#1b1100;font-weight:700;margin-bottom:10px}
.steps b{display:block;font-size:21px}.steps span{color:var(--muted);font-size:17px;line-height:1.5}
.ask{margin-top:64px;background:var(--dark);color:#eef1f8;border-radius:26px;padding:40px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.ask h2{font-size:clamp(24px,3vw,30px)}.ask p{margin:6px 0 0;color:#aeb8cf}
.ask a{background:var(--accent);color:#1b1100;font-weight:700;padding:12px 26px;border-radius:12px}
.plan{padding:32px;gap:14px}.plan h3{font-size:24px}.price{font-size:38px;font-weight:700;line-height:1.2}.price small{font-size:18px;font-weight:500;color:var(--muted)}
.plan ul{list-style:none;padding:0;margin:0;color:var(--muted);flex:1}.plan li{padding:4px 0 4px 28px;position:relative}.plan li::before,.tick li::before{content:"✓";position:absolute;left:0;color:var(--ok);font-weight:700}
.narrow{max-width:800px}details{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:18px 24px;margin-bottom:14px}
summary{font-weight:600;cursor:pointer;font-size:21px}details p{margin:12px 0 0;color:var(--muted)}
.contact{padding:30px;gap:4px}.contact span{color:var(--muted);font-size:17px}.contact b{font-size:23px;word-break:break-all}
.form{display:flex;flex-direction:column;gap:16px;margin-top:40px}.form label{display:flex;flex-direction:column;gap:6px;font-weight:600}
.form input,.form textarea{font:inherit;padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--surface);color:var(--ink)}.form .cta{align-self:flex-start}
.prose{max-width:800px}.prose h2{font-size:27px;margin:40px 0 10px}.prose p,.prose li{color:var(--muted)}.prose ol,.prose ul{padding-left:26px}.prose li{margin:6px 0}.prose b{color:var(--ink)}
.note{background:var(--soft);border-left:4px solid var(--accent);border-radius:10px;padding:12px 18px;margin-top:28px;font-size:17px}
.crumb{padding-top:32px;color:var(--muted);font-size:17px}.crumb a{text-decoration:underline}
.detail{display:grid;grid-template-columns:1fr 340px;gap:48px;padding-top:24px;align-items:start}.detail h2{font-size:26px;margin:36px 0 12px}.ttl.big .app{width:64px;height:64px;font-size:28px}.ttl.big h1{margin:0;font-size:clamp(34px,5vw,50px)}
.tick{list-style:none;padding:0;margin:0}.tick li{position:relative;padding:5px 0 5px 28px;color:var(--muted)}
.shot{margin:0;max-width:380px;border:1px solid var(--line);border-radius:22px;overflow:hidden;background:var(--surface)}.shot img{display:block;width:100%}
.buy{padding:28px;position:sticky;top:100px}.buy .price{font-size:34px}
.log{padding:28px}.log h3{font-size:24px}.log .date{color:var(--muted);font-size:17px}.log ul{color:var(--muted);padding-left:24px}
footer{background:var(--surface);border-top:1px solid var(--line);color:var(--muted)}
.fg{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:40px;padding:44px 0 24px}.flogo{height:36px;width:auto;margin-bottom:12px}
footer b{color:var(--ink);display:block;margin-bottom:8px}footer ul{list-style:none;margin:0;padding:0}footer li{margin:4px 0;font-size:17px}footer a:hover{color:var(--ink)}footer p{margin:0;font-size:17px;max-width:26em}
.copy{border-top:1px solid var(--line);padding:18px 0 28px;font-size:16px!important;max-width:none!important}
@media (max-width:1100px){
.burger{display:grid}.logo{flex:1}.bar .in{gap:12px}.cta.nav{display:none}
.links{display:none;position:absolute;left:0;right:0;top:76px;background:var(--surface);border-bottom:1px solid var(--line);flex-direction:column;gap:0;padding:8px 24px 16px}.links.open{display:flex}.links a{display:block;padding:12px 0;border-bottom:1px solid var(--line)}}
@media (max-width:860px){.hero,.detail{grid-template-columns:1fr}.buy{position:static}.fg{grid-template-columns:1fr}.hero{padding-top:44px}}
@media (max-width:520px){.in{padding:0 16px}.lang>button .nm{display:none}.pv{height:240px}.ph{padding-top:40px}.ask{padding:28px}}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
'''

JS = r'''(function(){
var d=document,$=function(s){return d.querySelector(s)};
var theme=d.documentElement.getAttribute("data-theme")||"light",lang="th";
try{lang=localStorage.getItem("lang")||"th"}catch(e){}
var SUN='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
var MOON='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/></svg>';
function paintTheme(){d.documentElement.setAttribute("data-theme",theme);$("#theme").innerHTML=theme==="dark"?SUN:MOON}
function paintLang(){
 d.documentElement.lang=lang;
 [].forEach.call(d.querySelectorAll("[data-en]"),function(el){if(el.getAttribute("data-th")===null)el.setAttribute("data-th",el.innerHTML);el.innerHTML=lang==="en"?el.getAttribute("data-en"):el.getAttribute("data-th")});
 $("#langName").textContent=lang==="en"?"English":"ไทย";var f=$("#flag");f.className="flag"+(lang==="en"?" en":"");f.textContent=lang==="en"?"EN":"";
}
$("#theme").onclick=function(){theme=theme==="dark"?"light":"dark";try{localStorage.setItem("theme",theme)}catch(e){}paintTheme()};
var lb=$("#langBtn"),lm=$("#langMenu");
lb.onclick=function(e){e.stopPropagation();var o=lm.classList.toggle("open");lb.setAttribute("aria-expanded",o)};
d.addEventListener("click",function(){lm.classList.remove("open");lb.setAttribute("aria-expanded","false")});
[].forEach.call(lm.querySelectorAll("button"),function(b){b.onclick=function(){lang=b.getAttribute("data-l");try{localStorage.setItem("lang",lang)}catch(e){}paintLang()}});
$("#burger").onclick=function(){var o=$("#links").classList.toggle("open");this.setAttribute("aria-expanded",o)};
var cf=$("#cf");if(cf)cf.onsubmit=function(ev){ev.preventDefault();var f=cf.elements;
 location.href="mailto:"+cf.getAttribute("data-mail")+"?subject="+encodeURIComponent("สอบถามจากเว็บ: "+f.n.value)+"&body="+encodeURIComponent(f.m.value+"\n\nติดต่อกลับ: "+f.c.value)};
paintTheme();paintLang();
})();
'''

README = '''# แป๊บเดียว (PepDiao) — เว็บร้านส่วนขยาย Chrome

เว็บ HTML ล้วน ไม่ต้องติดตั้งอะไร เปิด `index.html` ดูในเบราว์เซอร์ได้เลย

## โครงสร้าง
```
index.html              หน้าแรก
work/ products/ services/ guide/ faq/ contact/
products/clip-poster-helper/    หน้ารายละเอียดสินค้า
privacy/ terms/ refund/ changelog/
assets/style.css  assets/app.js
images/                  logo.png  favicon.png  og-image.png  ภาพสินค้า
sitemap.xml  robots.txt  404.html
tools/build.py           (ไม่บังคับ) ตัวสร้างหน้าทั้งหมดจากข้อมูลชุดเดียว
```

## ก่อนเผยแพร่ (ต้องทำ)
1. วางโลโก้ของคุณทับ `images/logo.png` (แนวนอน สูงประมาณ 80px ขึ้นไป พื้นโปร่งใส) และ `images/favicon.png` (สี่เหลี่ยมจัตุรัส 256x256)
2. เปลี่ยน `images/og-image.png` (1200x630) เป็นภาพแชร์ของคุณ
3. แก้ข้อความที่อยู่ใน [ ] ในหน้า privacy / terms / refund ให้เป็นข้อมูลจริง แล้วลบวงเล็บออก
4. แก้ราคา อีเมล LINE Facebook ให้เป็นของจริง (ดูหัวไฟล์ `tools/build.py`)
5. เมื่อมีลิงก์ Chrome Web Store ให้ใส่ที่ `CWS_URL`
6. เปลี่ยน `https://pepdiao.com` ใน `tools/build.py`, `sitemap.xml`, `robots.txt` เป็นโดเมนจริง

## วิธีแก้ข้อมูลแล้วสร้างหน้าใหม่
แก้ส่วน "ตั้งค่าเว็บ" บนสุดของ `tools/build.py` แล้วรัน
```
python3 tools/build.py
```
(รอบแรกที่รัน ถ้ามี `images/logo.png` อยู่แล้วจะไม่ถูกเขียนทับ)

## อัปขึ้น GitHub
1. สร้าง repository ใหม่ที่ github.com (ชื่อเช่น `pepdiao-site`)
2. กด Add file > Upload files ลากไฟล์และโฟลเดอร์ **ที่อยู่ข้างใน** `pepdiao-site` ทั้งหมดเข้าไป แล้วกด Commit
3. หรือใช้ git: `git init && git add . && git commit -m "first" && git branch -M main && git remote add origin <URL> && git push -u origin main`

## เผยแพร่เว็บ
- ระวัง: GitHub Pages ไม่อนุญาตให้ใช้โฮสต์เว็บที่มีเป้าหมายหลักเป็นการขายหรือรับชำระเงิน ถ้าจะขายจริงให้ใช้ Cloudflare Pages หรือเจ้าอื่น (เชื่อมกับ repo นี้ได้ ตรวจเงื่อนไขของเจ้าที่เลือกก่อน)
- Cloudflare Pages: เชื่อม repo > Build command เว้นว่าง > Output directory ใส่ `/`
'''

# ------------------------------------------------------------ รูปที่ต้องมี (สร้างเฉพาะถ้ายังไม่มี)
def make_images():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception:
        return
    fonts = glob.glob("/usr/share/fonts/**/Loma-Bold.otf", recursive=True) + glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf", recursive=True)
    if not fonts:
        return
    F = lambda s: ImageFont.truetype(fonts[0], s)
    img_dir = os.path.join(ROOT, "images")
    os.makedirs(img_dir, exist_ok=True)
    ink, org, navy = (14, 21, 38, 255), (242, 140, 40, 255), (14, 21, 38, 255)
    p = os.path.join(img_dir, "logo.png")
    if not os.path.exists(p):
        im = Image.new("RGBA", (520, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((10, 8), BRAND, font=F(96), fill=ink); d.rounded_rectangle((10, 128, 500, 140), 6, fill=org); im.save(p)
    p = os.path.join(img_dir, "favicon.png")
    if not os.path.exists(p):
        im = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 255, 255), 56, fill=navy); d.text((128, 118), "ป", font=F(150), fill=(255, 255, 255, 255), anchor="mm")
        d.rounded_rectangle((60, 200, 196, 214), 7, fill=org); im.save(p)
    p = os.path.join(img_dir, "og-image.png")
    if not os.path.exists(p):
        im = Image.new("RGB", (1200, 630), (14, 21, 38)); d = ImageDraw.Draw(im)
        d.text((80, 150), BRAND, font=F(150), fill=(255, 255, 255)); d.rounded_rectangle((80, 345, 640, 362), 8, fill=(242, 140, 40))
        d.text((80, 400), "ส่วนขยาย Chrome ภาษาไทย", font=F(54), fill=(190, 200, 222))
        d.text((80, 480), "งานซ้ำๆ จบได้ในแป๊บเดียว", font=F(54), fill=(190, 200, 222)); im.save(p)

# ------------------------------------------------------------ สร้างทั้งหมด
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "style.css"), "w", encoding="utf-8").write(CSS.strip() + "\n")
    open(os.path.join(ROOT, "assets", "app.js"), "w", encoding="utf-8").write(JS)
    write("", "แป๊บเดียว · ส่วนขยาย Chrome ภาษาไทย ช่วยทำงานซ้ำๆ", "ส่วนขยาย Chrome ภาษาไทยสำหรับคนทำคอนเทนต์และขายของออนไลน์ ลดงานซ้ำๆ เริ่มจาก Clip Poster Helper โพสต์คลิปตามคิวใน Google Sheet", home,
          jsonld={"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "alternateName": BRAND_EN, "url": SITE + "/", "inLanguage": "th"})
    write("work", "ผลงาน", "ส่วนขยาย Chrome ที่เราพัฒนาและใช้งานจริง", page_work)
    write("products", "สินค้าของเรา", "ส่วนขยาย Chrome ภาษาไทยพร้อมใช้งาน ราคาชัดเจน", page_products)
    write("products/clip-poster-helper", "Clip Poster Helper", "ส่วนขยาย Chrome ที่เลือกแถวจาก Google Sheet แล้วเปิดหน้าอัปโหลดคลิป ใส่ caption ตั้งเวลา และวนรันคิวให้", page_detail,
          jsonld={"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Clip Poster Helper", "applicationCategory": "BrowserApplication", "operatingSystem": "Chrome", "inLanguage": "th"})
    write("services", "บริการและราคา", "แพ็กเกจสินค้าสำเร็จรูป การปรับแต่ง และรับทำส่วนขยายตามสั่ง", page_services)
    write("guide", "คู่มือการใช้งาน", "วิธีติดตั้ง เชื่อมต่อ Google Sheet ตั้งค่า และวนรันคิวของ Clip Poster Helper", page_guide)
    write("faq", "คำถามที่พบบ่อย", "คำตอบเรื่องการติดตั้ง การใช้งาน ความปลอดภัย และการคืนเงิน", page_faq,
          jsonld={"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    write("contact", "ติดต่อเรา", "ส่งไอเดีย สอบถาม หรือแจ้งปัญหาการใช้งาน", page_contact)
    write("changelog", "ประกาศอัปเดต", "สิ่งที่เปลี่ยนในแต่ละเวอร์ชันของส่วนขยาย", page_changelog)
    write("privacy", "นโยบายความเป็นส่วนตัว", "ข้อมูลที่ส่วนขยายและเว็บไซต์เข้าถึง ใช้ และเก็บ", prose("นโยบายความเป็นส่วนตัว", "Privacy policy", "ข้อมูลที่เราเข้าถึงและใช้", PRIVACY))
    write("terms", "เงื่อนไขการใช้งาน", "เงื่อนไขการใช้งานส่วนขยายและเว็บไซต์", prose("เงื่อนไขการใช้งาน", "Terms of use", "กติกาการใช้งานส่วนขยายและเว็บไซต์", TERMS))
    write("refund", "นโยบายการคืนเงิน", "เงื่อนไขและวิธีขอคืนเงิน", prose("นโยบายการคืนเงิน", "Refund policy", "เงื่อนไขและวิธีขอคืนเงิน", REFUND))
    # 404
    nf = lambda base: '<section class="in ph" style="text-align:left"><h1>ไม่พบหน้านี้</h1><p class="sub">ลิงก์อาจผิดหรือหน้านี้ถูกย้ายแล้ว</p><a class="cta" href="%s">กลับหน้าแรก</a></section>' % href("", base)
    out = head("404", "ไม่พบหน้านี้", "ไม่พบหน้าที่ต้องการ", "", noindex=True).replace(SITE + "/404/", SITE + "/") .replace('href="assets/', 'href="/assets/').replace('href="images/', 'href="/images/')
    out += header("404", "/").replace('href="/index.html"', 'href="/"') + nf("/") + footer("/").replace('src="/assets', 'src="/assets')
    out = out.replace('href="/index.html"', 'href="/"')
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(out)
    # sitemap / robots
    urls = "".join("<url><loc>%s/%s</loc></url>\n" % (SITE, (s + "/" if s else "")) for s, idx in PAGES if idx)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
    open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")
    open(os.path.join(ROOT, ".gitignore"), "w").write(".DS_Store\nThumbs.db\nnode_modules/\n*.zip\n")
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(README)
    make_images()
    print("สร้างเสร็จ %d หน้า" % len(PAGES))

if __name__ == "__main__":
    main()
