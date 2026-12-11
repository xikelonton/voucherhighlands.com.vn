#!/usr/bin/env python3
"""Site tĩnh voucherhighlands.com.vn. Sửa data.json rồi chạy: python3 build.py -> ../dist/"""
import json, os, html, datetime
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "dist")
D = json.load(open(os.path.join(HERE, "data.json"), encoding="utf-8"))
S = D["site"]
E = html.escape


def k(n):
    return f"{n}K" if n else "–"


def aff(src, page):
    u = S["aff_url"]
    if u.startswith("TODO"):
        return "#lay-ma"
    if "shorten.asia" in u:  # shorten.asia bỏ tham số, không gắn sub1/sub2
        return u
    sep = "&" if "?" in u else "?"
    return f"{u}{sep}sub1={quote(src)}&sub2={quote(page)}"


CSS = """
:root{--bg:#fbf7f2;--card:#fff;--ink:#2a1d17;--mute:#6f625b;--brand:#a3241c;--brand2:#7a1a14;--ok:#1f7a4d;--line:#eadfd5}
*{box-sizing:border-box}.upd{margin:-6px 0 10px;color:var(--mute);font-size:13px}html{-webkit-text-size-adjust:100%}#ma{scroll-margin-top:110px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
a{color:var(--brand)}html{scroll-behavior:smooth}
header{position:sticky;top:0;z-index:30;background:linear-gradient(135deg,#b52a20,#8a1d16);color:#fff;transition:box-shadow .25s}
header.sc{box-shadow:0 6px 18px rgba(80,20,10,.28)}
.wrap{max-width:760px;margin:0 auto;padding:0 16px}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0 8px;transition:padding .25s}
header.sc .top{padding:7px 0 5px}
.logo{display:flex;align-items:center;gap:9px;color:#fff;font-weight:800;text-decoration:none;font-size:17px;letter-spacing:-.2px}
.logo i{display:grid;place-items:center;width:32px;height:32px;border-radius:10px;background:#fff;color:var(--brand);font-style:normal;font-size:17px;box-shadow:0 2px 6px rgba(0,0,0,.18);transition:width .25s,height .25s}
header.sc .logo i{width:28px;height:28px}
.logo i svg{width:70%;height:70%;display:block}
.vid{margin:14px auto 6px;max-width:320px}.vid video{width:100%;height:auto;border-radius:18px;background:#2a1d17;box-shadow:0 6px 20px rgba(0,0,0,.15);display:block}.vid figcaption{font-size:13px;color:var(--mute);text-align:center;margin-top:6px}
.logo small{display:block;font-size:11px;font-weight:500;opacity:.85;letter-spacing:0}
header.sc .logo small{display:none}
.cta{flex:0 0 auto;background:#ffd166;color:#4a1a0c;font-weight:800;font-size:13px;text-decoration:none;padding:7px 12px;border-radius:999px;box-shadow:0 2px 0 rgba(0,0,0,.18);transition:transform .15s}
.cta:active{transform:scale(.96)}
nav{display:flex;gap:6px;overflow-x:auto;padding:2px 0 10px;scrollbar-width:none;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;
mask-image:linear-gradient(90deg,transparent 0,#000 10px,#000 calc(100% - 24px),transparent);-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 10px,#000 calc(100% - 24px),transparent)}
nav::-webkit-scrollbar{display:none}
nav a{scroll-snap-align:start;flex:0 0 auto;display:flex;align-items:center;gap:5px;color:#fff;text-decoration:none;white-space:nowrap;font-size:14px;font-weight:600;padding:7px 12px;border-radius:999px;background:rgba(255,255,255,.12);transition:background .2s,color .2s,transform .15s}
nav a:hover{background:rgba(255,255,255,.22)}nav a:active{transform:scale(.96)}
nav a.on{background:#fff;color:var(--brand);box-shadow:0 2px 8px rgba(0,0,0,.15)}
@media(min-width:760px){nav{mask-image:none;-webkit-mask-image:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}header,.top,.logo i,nav a{transition:none}}
h1{font-size:26px;line-height:1.25;margin:22px 0 6px}h2{font-size:20px;margin:30px 0 10px}h3{font-size:17px;margin:0 0 4px}
.stamp{display:inline-block;background:#e7f4ec;color:var(--ok);font-weight:600;font-size:14px;padding:4px 10px;border-radius:999px}
.lead{margin:8px 0 0;color:var(--mute);font-size:15px}
.tldr{background:var(--card);border-left:4px solid var(--brand);padding:12px 14px;border-radius:8px;margin:14px 0}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0}
@media(min-width:640px){.grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}}
.vc{position:relative;display:flex;flex-direction:column;background:var(--card);border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:0 2px 10px rgba(90,30,20,.08);transition:transform .15s,box-shadow .15s}
.vc:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(90,30,20,.16)}
.vc.best{border:2px solid #e0a11b;box-shadow:0 6px 20px rgba(224,161,27,.28)}
.vc.gone{opacity:.45;filter:grayscale(1)}
.pic{position:relative;display:block;aspect-ratio:4/5;overflow:hidden;background:#f1e4da}
.pic img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;transition:transform .3s}
.vc:hover .pic img{transform:scale(1.04)}
.rib{position:absolute;top:8px;right:8px;background:#e0a11b;color:#2a1d17;font-weight:800;font-size:12px;padding:4px 8px;border-radius:999px;box-shadow:0 2px 6px rgba(0,0,0,.2)}
.save{position:absolute;left:0;right:0;bottom:0;padding:18px 10px 8px;background:linear-gradient(transparent,rgba(0,0,0,.72));color:#fff;font-weight:700;font-size:13px}
.vb{display:flex;flex-direction:column;flex:1;padding:10px 10px 12px}
.vb h3{margin:0;line-height:1.25}.amt{display:block;color:var(--brand);font-size:20px;font-weight:800}.cond{display:block;font-size:13px;color:var(--mute);font-weight:600}
.full{display:none}.note{font-size:13px;color:var(--mute);margin:6px 0;flex:1}
.meta{display:flex;flex-wrap:wrap;gap:4px 8px;font-size:12px;margin:0 0 8px}.ok{color:var(--ok);font-weight:600}.left{color:var(--mute)}.left.hot{color:#c0392b;font-weight:700}
.vb .btn{display:block;text-align:center;margin:0;padding:11px 8px;font-size:15px;border-radius:10px;background:linear-gradient(180deg,#c0392b,var(--brand2));box-shadow:0 3px 0 #5b120e;animation:pulse 2.4s infinite}
.vb .btn:active{transform:translateY(2px);box-shadow:0 1px 0 #5b120e}
@keyframes pulse{0%,100%{box-shadow:0 3px 0 #5b120e,0 0 0 0 rgba(192,57,43,.35)}50%{box-shadow:0 3px 0 #5b120e,0 0 0 6px rgba(192,57,43,0)}}
@media(prefers-reduced-motion:reduce){.vb .btn{animation:none}.vc,.pic img{transition:none}}
.sticky{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line);box-shadow:0 -4px 16px rgba(0,0,0,.08);font-size:15px}
.sticky small{display:block;font-size:12px;color:var(--mute)}.sticky b{color:var(--brand)}
.sticky .btn{margin:0;padding:10px 18px;font-size:15px;border-radius:10px;white-space:nowrap}
@media(min-width:900px){.sticky{display:none}}body.has-sticky{padding-bottom:76px}
.btn{display:inline-block;margin-top:6px;background:var(--brand);color:#fff;text-decoration:none;font-weight:700;padding:7px 14px;border-radius:8px;font-size:14px}
table{width:100%;border-collapse:collapse;background:var(--card);font-size:15px;margin:8px 0}
th,td{border:1px solid var(--line);padding:7px 8px;text-align:left}th{background:#f3e9e1}
.tbl{overflow-x:auto}.toc{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.toc a{color:var(--brand);background:var(--card);border:1px solid var(--line);border-radius:999px;padding:4px 10px;font-size:.9em;text-decoration:none}h2[id]{scroll-margin-top:110px}details{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin:8px 0}
summary{font-weight:700;cursor:pointer}.src{font-size:13px;color:var(--mute);margin-top:26px}
footer{margin-top:40px;padding:20px 0 40px;border-top:1px solid var(--line);font-size:13px;color:var(--mute)}
"""
# 11/12/2026: giống site cũ. Máy tính: bấm "Lấy mã" hiện mã QR (mã nằm trong Zalo mini app, chỉ mở trên điện thoại).
# Điện thoại: chuyển thẳng sang link lấy mã như cũ.
QR = """<div id="qr" class="qr" hidden><div class="qr-card" role="dialog" aria-modal="true" aria-labelledby="qrT">
<button type="button" class="qr-x" aria-label="Đóng">×</button>
<p id="qrT" class="qr-t">Quét mã để lấy voucher trên điện thoại</p>
<p>Mã Highlands nằm trong Zalo mini app, chỉ mở được trên điện thoại. Mở <b>Zalo</b> hoặc camera, quét mã dưới đây.</p>
<div id="qrC" class="qr-c"></div>
<a id="qrD" class="qr-d" href="#" rel="nofollow sponsored" data-direct="1">Mở trên máy tính này (cần Zalo PC)</a></div></div>
<style>.qr{position:fixed;inset:0;z-index:99;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.55);padding:16px}.qr[hidden]{display:none}
.qr-card{position:relative;max-width:360px;width:100%;background:#fff;border-radius:16px;padding:28px 24px 22px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.3)}
.qr-card p{margin:0 0 14px;font-size:15px;line-height:1.5}.qr-card .qr-t{margin-bottom:8px;font-size:18px;font-weight:800;color:var(--brand)}
.qr-c{display:flex;justify-content:center;min-height:220px;margin-bottom:14px}.qr-c img,.qr-c canvas{width:220px;height:220px}
.qr-d{font-size:13px;color:var(--mute)}.qr-x{position:absolute;top:6px;right:12px;border:0;background:none;font-size:28px;line-height:1;cursor:pointer;color:#666}</style>
<script>(function(){var desk=!/Android|iPhone|iPad|iPod|Mobile|Zalo|FBAN|FBAV|Instagram/i.test(navigator.userAgent)&&!(navigator.maxTouchPoints>1);
if(!desk)return;var m=document.getElementById("qr"),c=document.getElementById("qrC"),d=document.getElementById("qrD"),lib=null;
function load(cb){if(window.QRCode)return cb();if(lib)return lib.addEventListener("load",cb);lib=document.createElement("script");
lib.src="/js/qrcode.min.js";lib.onload=cb;
lib.onerror=function(){c.textContent="Không tải được mã QR, hãy mở trang này trên điện thoại."};document.head.appendChild(lib)}
function hide(){m.hidden=true}m.addEventListener("click",function(e){if(e.target===m||e.target.classList.contains("qr-x"))hide()});
document.addEventListener("keydown",function(e){if(e.key==="Escape")hide()});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href*=shorten]");
if(!a||a.hasAttribute("data-direct")||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();
var u=a.href,src=a.dataset.src||"";d.href=u;c.innerHTML="";m.hidden=false;
load(function(){c.innerHTML="";new QRCode(c,{text:u,width:220,height:220,correctLevel:QRCode.CorrectLevel.M})});
if(typeof gtag==="function")gtag("event","voucher_qr_shown",{placement:src,page_path:location.pathname})})})();</script>"""


PAGES = [  # slug, nav label, icon
    ("", "Hôm nay", "🎟️"),
    ("ma-giam-gia-highlands-coffee/", "Mã giảm giá", "💸"),
    ("highlands-mua-1-tang-1/", "Mua 1 tặng 1", "🎁"),
    ("khuyen-mai-highlands/", "Ưu đãi thẻ", "💳"),
    ("menu-highlands-coffee/", "Menu & giá", "☕"),
    ("gio-mo-cua-highlands/", "Giờ mở cửa", "🕖"),
    ("gioi-thieu/", "Giới thiệu", "ℹ️"),
]


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs):
    return "<h2>Câu hỏi thường gặp</h2>" + "".join(
        f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faqs)


def page(slug, title, desc, h1, body, faqs=None, crumb=None, stick=False, ans="", extra=None):
    url = S["domain"] + "/" + slug
    graph = [
        {"@type": "Organization", "@id": S["domain"] + "/#org", "name": S["name"], "url": S["domain"] + "/",
         "sameAs": [S["fb_page"]]},
        {"@type": "WebSite", "@id": S["domain"] + "/#web", "url": S["domain"] + "/", "name": S["name"],
         "inLanguage": "vi", "publisher": {"@id": S["domain"] + "/#org"}},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": "vi",
         "datePublished": "2026-11-22", "dateModified": iso(D["today"]), "isPartOf": {"@id": S["domain"] + "/#web"},
         "author": {"@id": S["domain"] + "/#org"}, "publisher": {"@id": S["domain"] + "/#org"},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".ans", ".tldr"]}},
    ]
    graph[0]["description"] = "Trang tổng hợp độc lập mã giảm giá Highlands Coffee, không thuộc Highlands Coffee."
    if extra:
        graph.extend(extra)
    if not crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Voucher Highlands", "item": S["domain"] + "/"}]})
    if crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Voucher Highlands", "item": S["domain"] + "/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    if faqs:
        graph.append(faq_schema(faqs))
    preload = f'<link rel="preload" as="image" href="{D["vouchers"][0]["img"]}" fetchpriority="high">' if stick else ""
    robots = "index,follow,max-image-preview:large" if S["allow_index"] else "noindex,nofollow"
    nav = "".join(f'<a href="/{s}"{" class=on aria-current=page" if s == slug else ""}><span aria-hidden="true">{ic}</span>{E(l)}</a>' for s, l, ic in PAGES)
    ga = ""
    if S["ga4"]:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={S["ga4"]}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{S["ga4"]}");'
              'document.addEventListener("click",function(e){var a=e.target.closest("a[href*=shorten]");if(a)gtag("event","click_voucher",{placement:a.dataset.src||"",page_path:location.pathname,device:(!/Android|iPhone|iPad|iPod|Mobile|Zalo|FBAN|FBAV|Instagram/i.test(navigator.userAgent)&&!(navigator.maxTouchPoints>1))?"desktop":"mobile",transport_type:"beacon"})});</script>')
    doc = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="{S["name"]}">
<meta property="og:image" content="{S["domain"]}{D["vouchers"][0]["img"]}"><meta name="twitter:card" content="summary_large_image">
{preload}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta name="theme-color" content="#a3241c">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>{ga}
</head><body{" class=has-sticky" if stick else ""}><header id="hd"><div class="wrap"><div class="top"><a class="logo" href="/"><i><svg viewBox="8 6 48 50" width="22" height="22" aria-hidden="true"><path d="M14 24h32l-3 24a6 6 0 0 1-6 5H23a6 6 0 0 1-6-5z" fill="#a3241c"/><path d="M46 28h3a6 6 0 0 1 0 12h-4" stroke="#a3241c" stroke-width="4" fill="none"/><path d="M24 10c-3 3 3 5 0 9M32 10c-3 3 3 5 0 9" stroke="#e0a23a" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="25" cy="32" r="3.2" fill="#fff"/><circle cx="35" cy="43" r="3.2" fill="#fff"/><path d="M37 30L23 45" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/></svg></i><span>Voucher Highlands<small>Mã còn dùng được hôm nay</small></span></a><a class="cta" href="/#ma" data-src="top-cta">🎟️ Lấy mã</a></div><nav aria-label="Menu chính">{nav}</nav></div></header>
<script>(function(){{var h=document.getElementById("hd"),t=0;function f(){{h.classList.toggle("sc",scrollY>24)}}addEventListener("scroll",function(){{if(!t){{t=1;requestAnimationFrame(function(){{f();t=0}})}}}},{{passive:true}});f();var a=h.querySelector("nav a.on");if(a&&a.scrollIntoView)a.parentNode.scrollLeft=a.offsetLeft-16}})();</script>
<main class="wrap"><h1>{E(h1)}</h1><p class="upd">Cập nhật {D["today"]}</p>{('<p class="tldr ans">' + ans + "</p>") if ans else ""}{body}{faq_html(faqs) if faqs else ""}</main>{sticky(slug or "home") if stick else ""}
<footer><div class="wrap">Trang tổng hợp độc lập, không thuộc Highlands Coffee. Mã lấy miễn phí trong Zalo mini app Highlands; một số nút là liên kết tiếp thị.
Theo dõi bài mỗi sáng trên <a href="{S["fb_page"]}" rel="nofollow">Facebook</a>. Cập nhật {D["checked"]}.</div></footer>{QR}</body></html>"""
    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
    open(os.path.join(OUT, slug, "index.html"), "w", encoding="utf-8").write(doc)
    return url


def offers_list():
    items = []
    for i, v in enumerate(D["vouchers"], 1):
        o = {"@type": "Offer", "name": v["title"], "description": v.get("cond", "") + ". " + v.get("note", ""),
             "priceCurrency": "VND", "validThrough": D["expires_iso"] + "T23:59:59+07:00", "url": S["domain"] + "/#ma",
             "offeredBy": {"@type": "Organization", "name": "Highlands Coffee"}}
        if v.get("min"):
            o["eligibleTransactionVolume"] = {"@type": "PriceSpecification", "price": v["min"], "priceCurrency": "VND"}
        items.append({"@type": "ListItem", "position": i, "item": o})
    return {"@type": "ItemList", "name": f"Mã Highlands còn dùng được tháng {D['month']}", "numberOfItems": len(items), "itemListElement": items}


def money_codes():
    return ", ".join(f"giảm {v['off']//1000}K cho đơn từ {v['min']//1000}K" for v in D["vouchers"] if v["off"] and v["id"] != "20pt")


def iso(dmy):
    d, m, y = dmy.split("/")
    return f"{y}-{m}-{d}"


def cards(page_id, eager=2):
    out = []
    for i, v in enumerate(D["vouchers"]):
        pct = f"Tiết kiệm ~{round(v['off'] * 100 / v['min'])}%" if v["off"] and v["min"] else "Miễn phí 1 ly"
        if v["id"] == "20pt":
            pct = "Tối đa 20%"
        best = '<span class="rib">🔥 Lời nhất</span>' if v.get("best") else ""
        load = "eager" if i < eager else "lazy"
        href = aff(v['id'], page_id)
        out.append(f"""<article class="vc{' best' if v.get('best') else ''}">
<a class="pic" href="{href}" data-src="{v['id']}-img" rel="nofollow sponsored" aria-label="Lấy mã {E(v['short'])}">
<img src="{v['img']}" width="400" height="600" loading="{load}" decoding="async" alt="Voucher Highlands {E(v['short'])} {E(v['cond'])}">{best}
<span class="save">{pct}</span></a>
<div class="vb"><h3><span class="amt">{E(v['short'])}</span> <span class="cond">{E(v['cond'])}</span></h3>
<p class="full">{E(v['title'])}</p><p class="note">{E(v['note'])}</p>
<p class="meta"><span class="ok">✓ Kiểm tra {D['checked'][:5]}</span> <span class="left" data-exp="{D['expires_iso']}">HSD {D['expires'][:5]}</span></p>
<a class="btn" data-src="{v['id']}" href="{href}" rel="nofollow sponsored">Lấy mã ngay <span aria-hidden="true">→</span></a></div></article>""")
    js = ("<script>(function(){var n=new Date();document.querySelectorAll('.left[data-exp]').forEach(function(e){"
          "var d=Math.ceil((new Date(e.dataset.exp+'T23:59:59+07:00')-n)/864e5);"
          "if(d<0){e.textContent='Đã hết hạn';e.closest('.vc').classList.add('gone')}"
          "else if(d<=3){e.textContent='⏰ Còn '+(d||'<1')+' ngày';e.classList.add('hot')}"
          "else e.textContent='Còn '+d+' ngày'})})();</script>")
    return '<div class="grid">' + "".join(out) + "</div>" + js


def sticky(page_id):
    v = next((x for x in D["vouchers"] if x.get("best")), D["vouchers"][0])
    return (f'<div class="sticky"><div><b>{E(v["short"])}</b> {E(v["cond"])}<small>Miễn phí qua Zalo · 1 chạm</small></div>'
            f'<a class="btn" data-src="sticky" href="{aff(v["id"], page_id)}" rel="nofollow sponsored">Lấy mã →</a></div>')


RULES = [
    ("Một hóa đơn dùng được mấy mã?", "Một mã. Đi đông có thể tách thành 2 hóa đơn để dùng 2 mã."),
    ("Mã có dùng khi đặt ShopeeFood, GrabFood không?", "Không. Mã lấy trong Zalo chỉ dùng khi mua tại quầy."),
    ("Cửa hàng nào không nhận mã?", "Cửa hàng trong sân bay, khu vui chơi như VinWonders và một số cửa hàng đặc thù. Nếu không chắc, hỏi nhân viên trước khi gọi món."),
    ("Ngưỡng hóa đơn tính trước hay sau giảm giá?", "Tính trên tổng tiền món trước khi trừ mã."),
]


def build():
    n = len(D["vouchers"])
    month = D["month"]
    dd = D["today"][:5]
    urls = []
    # 1. Trang chủ
    body = f"""<span class="stamp">Hôm nay <span id="dd">{dd}</span>: {n} mã còn dùng được</span><script>(function(){{var d=new Date(),e=document.getElementById("dd");if(e&&d<=new Date("{D['expires_iso']}T23:59:59+07:00"))e.textContent=("0"+d.getDate()).slice(-2)+"/"+("0"+(d.getMonth()+1)).slice(-2)}})();</script>

<p class="lead" id="ma">Bấm vào mã muốn dùng, Zalo mở ra, nhận mã và đưa nhân viên quét tại quầy.</p>{cards('home')}
<h2>Đi mấy người thì dùng mã nào</h2><div class="tbl"><table><tr><th>Số người</th><th>Gọi gì</th><th>Tổng</th><th>Mã hợp nhất</th><th>Còn trả</th></tr>
<tr><td>2</td><td>2 Freeze L (69K)</td><td>138K</td><td>-30K</td><td>108K</td></tr>
<tr><td>3</td><td>3 Trà L (65K)</td><td>195K</td><td>-40K</td><td>155K</td></tr>
<tr><td>3</td><td>3 Freeze L</td><td>207K</td><td>-50K</td><td>157K</td></tr>
<tr><td>4</td><td>4 Trà L</td><td>260K</td><td>-65K</td><td>195K</td></tr></table></div>
<p>Giá từng món xem ở <a href="/menu-highlands-coffee/">menu Highland Coffee kèm giá</a>. Trả bằng thẻ ngân hàng thì xem thêm <a href="/khuyen-mai-highlands/">ưu đãi thẻ đang chạy</a>.</p>
<h2>3 bước lấy và dùng mã</h2><ol><li>Bấm "Lấy mã qua Zalo", mini app Highlands mở ra, chọn mã và bấm nhận.</li>
<li>Ra quầy gọi món trước, sau đó đưa mã cho nhân viên quét rồi mới trả tiền.</li>
<li>Có app HighlandsĐI thì đưa thêm mã thành viên để tích điểm.</li></ol>
<figure class="vid"><video controls preload="none" playsinline width="1080" height="1920" poster="/video/huong-dan-lay-ma.jpg"><source src="/video/huong-dan-lay-ma.mp4" type="video/mp4"></video><figcaption>Video 30 giây: cách lấy mã và dùng tại quầy</figcaption></figure>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"VideoObject","name":"Cách lấy voucher Highlands miễn phí qua Zalo","description":"Hướng dẫn 30 giây: chọn mã hợp hóa đơn, bấm Lấy mã ngay, nhận mã trong Zalo và đưa nhân viên quét tại quầy.","thumbnailUrl":S["domain"]+"/video/huong-dan-lay-ma.jpg","contentUrl":S["domain"]+"/video/huong-dan-lay-ma.mp4","uploadDate":"2026-11-26","duration":"PT30S"},ensure_ascii=False)}</script>
<p class="src">Nguồn: Zalo mini app Highlands, đối chiếu {D['checked']}.</p>"""
    faqs = RULES + [("Voucher Highland hôm nay có những mã nào?", f"Hôm nay có {n} mã Highlands còn hạn đến {D['expires']}: {money_codes()}, Mua 2 tặng 1 và giảm đến 20% cho đơn từ 500K. Tất cả lấy miễn phí trong Zalo mini app Highlands."), ("Bao giờ có mã tháng mới?", "Mã tháng mới thường lên đầu tháng. Trang này cập nhật ngay khi có.")]
    urls.append(page("", f"Voucher Highland Hôm Nay {dd}: {n} Mã Highlands Coffee Còn Dùng",
                     f"Voucher Highland hôm nay {dd}: mã Highlands giảm 30K–65K theo hóa đơn, Mua 2 tặng 1, giảm 20% đơn 500K. Ghi rõ ngưỡng, hạn dùng và ngày kiểm tra.",
                     f"Voucher Highland hôm nay: {n} mã còn dùng được", body, faqs, None, True,
                     f"Hôm nay {dd} có {n} mã Highlands Coffee còn dùng được đến {D['expires']}: {money_codes()}, 1 mã Mua 2 tặng 1 và 1 mã giảm đến 20% cho đơn từ 500K. Mã lấy miễn phí trong Zalo mini app Highlands, dùng tại quầy, mỗi hóa đơn 1 mã.",
                     [offers_list()]))
    # 2. Mã giảm giá
    rows = "".join(f"<tr><td>{v['min']//1000}K</td><td>{v['off']//1000}K</td><td>~{round(v['off']*100/v['min'])}%</td><td>{D['expires'][:5]}</td></tr>"
                   for v in D["vouchers"] if v["off"])
    body = f"""<span class="stamp">Bảng mã tháng {month} · kiểm tra {D['checked']}</span>
<div class="tldr">Mã giảm giá Highlands Coffee xếp theo <b>mức hóa đơn</b>, để biết gọi thêm gì cho đủ ngưỡng và vì sao mã đôi khi bị quầy từ chối.</div>
<h2>Bảng mã theo hóa đơn</h2><div class="tbl"><table><tr><th>Hóa đơn từ</th><th>Giảm</th><th>Tương đương</th><th>Hạn</th></tr>{rows}
<tr><td>500K</td><td>đến 20%</td><td>≤20%</td><td>{D['expires'][:5]}</td></tr></table></div>
<p>Ngoài ra có mã <a href="/highlands-mua-1-tang-1/">Highland mua 2 tặng 1</a>. Trả bằng thẻ ngân hàng thì xem thêm <a href="/khuyen-mai-highlands/">khuyến mãi Highlands theo thẻ</a>.</p>
<h2>Thiếu vài nghìn cho đủ ngưỡng thì gọi thêm gì</h2>
<p>Món rẻ nhất để bù là Bánh Mì Que Chấm Sữa 14K, Bánh Mì Que Pate 19K, hoặc nâng 1 ly lên cỡ lớn hơn (thường thêm 4–10K). Ví dụ 2 Trà cỡ M (110K) + 1 Bánh Chuối 29K = 139K, đủ dùng mã -30K.</p>
<h2>Lấy mã rồi mà quầy báo không dùng được</h2><div class="tbl"><table><tr><th>Nguyên nhân</th><th>Cách xử lý</th></tr>
<tr><td>Hóa đơn chưa đủ ngưỡng</td><td>Gọi thêm món nhỏ cho đủ</td></tr>
<tr><td>Cửa hàng sân bay, khu du lịch</td><td>Mã không áp dụng, giữ lại dùng ở cửa hàng khác</td></tr>
<tr><td>Có món mới theo mùa trong đơn</td><td>Tách món mới ra hóa đơn riêng</td></tr>
<tr><td>Đặt qua ShopeeFood, GrabFood</td><td>Mã Zalo chỉ dùng tại quầy</td></tr>
<tr><td>Muốn dùng 2 mã 1 hóa đơn</td><td>Tách thành 2 hóa đơn</td></tr>
<tr><td>Mã hết hạn</td><td>Mã tháng thường hết vào ngày cuối tháng</td></tr></table></div>
<h2>Mã đang có</h2>{cards('ma-giam-gia')}
<p class="src">Nguồn: Zalo mini app Highlands, đối chiếu {D['checked']}. Giá món theo order.highlandscoffee.com.vn, kiểm {D['menu_checked']}.</p>"""
    urls.append(page("ma-giam-gia-highlands-coffee/", f"Mã Giảm Giá Highland Coffee {month} – Bảng Mã Theo Hóa Đơn",
                     f"Bảng mã giảm giá Highlands Coffee tháng {month} theo mức hóa đơn 135K–500K, cách gom món cho đủ ngưỡng và lý do mã bị từ chối.",
                     f"Mã giảm giá Highland Coffee tháng {month}", body, RULES + [("Mã giảm giá Highlands lấy ở đâu?", "Trong Zalo mini app Highlands, miễn phí. Không cần mua mã của ai."), ("Mã Highland nào lời nhất?", "Tính theo phần trăm thì mã giảm 65K cho hóa đơn từ 249K lời nhất, khoảng 26%. Đi 1–2 người thì mã giảm 30K cho đơn từ 135K dễ dùng hơn."), ("Có mã Highlands cho ShopeeFood, GrabFood không?", "Mã Zalo không dùng khi đặt giao hàng. Đặt qua ứng dụng thì dùng mã của chính ứng dụng đó.")], "Mã giảm giá", True,
                     f"Tháng {month} Highlands Coffee có các mã giảm tiền theo hóa đơn: {money_codes()}, cộng mã giảm đến 20% cho đơn từ 500K. Ngưỡng tính trên tổng tiền trước giảm, mỗi hóa đơn 1 mã, hạn {D['expires']}, chỉ dùng tại quầy, không dùng ở sân bay hay khi đặt ShopeeFood, GrabFood.",
                     [offers_list()]))
    # 3. Mua 1 tặng 1
    body = f"""<span class="stamp">Tình trạng {dd}: Mua 2 tặng 1 đang có · Mua 1 tặng 1 chưa có đợt mới</span>
<h2>Mua 2 tặng 1 tháng {month}</h2><ul><li>Mua 2 ly Trà, Freeze hoặc MatchaĐI cỡ L</li><li>Tặng 1 ly PhinĐi, Phin Đen Đá hoặc Bạc Xỉu cỡ S</li><li>Hạn {D['expires']}, dùng tại quầy, 1 mã mỗi hóa đơn</li></ul>
<p>Mẹo: đi 3 người thì 2 người gọi trà hoặc Freeze cỡ L, người thứ ba nhận ly cà phê tặng. Ví dụ 2 Trà Thạch Đào L (130K) là có thêm 1 Phin Đen Đá S (29K).</p>
<a class="btn" data-src="2t1" href="{aff('2t1', 'mua-1-tang-1')}" rel="nofollow sponsored">Lấy mã Mua 2 tặng 1</a>
<h2>Highlands có mua 1 tặng 1 không?</h2><p>Tháng {month} chưa thấy mã Mua 1 tặng 1 trong Zalo. Những đợt trước mã này lên bất chợt và hết rất nhanh. Các bài cũ trên mạng ghi "thứ 3, thứ 5" hay "thứ 3, thứ 6", nhưng Highlands không công bố lịch cố định nào.</p>
<p>Muốn biết ngay khi có đợt mới, theo dõi trang Facebook "Voucher Highlands Hôm Nay", bài cập nhật mỗi sáng.</p>
<h2>Ghi lại theo tháng</h2><div class="tbl"><table><tr><th>Tháng</th><th>Mua 1 tặng 1</th><th>Mua 2 tặng 1</th></tr><tr><td>{month}</td><td>Chưa có</td><td>Có (Trà/Freeze/MatchaĐI L → cà phê S)</td></tr></table></div>
<p class="src">Nguồn: Zalo mini app Highlands, đối chiếu {D['checked']}.</p>"""
    urls.append(page("highlands-mua-1-tang-1/", f"Highland Mua 1 Tặng 1, Mua 2 Tặng 1 Tháng {month} – Có Không?",
                     f"Highlands mua 1 tặng 1 tháng {month} có không, mua 2 tặng 1 áp dụng món nào, ly tặng cỡ gì và cách biết khi có đợt mới.",
                     "Highlands mua 1 tặng 1 và mua 2 tặng 1", body,
                     [("Ly tặng có đổi size được không?", "Ly tặng là cỡ S theo điều kiện mã. Muốn lớn hơn thì hỏi quầy có cho bù tiền không."),
                      ("Mua 2 tặng 1 có dùng chung mã giảm tiền được không?", "Không, mỗi hóa đơn chỉ 1 mã.")], "Mua 1 tặng 1", False,
                     f"Tháng {month} Highlands chưa có mã Mua 1 tặng 1. Đang có mã Mua 2 tặng 1: mua 2 ly Trà, Freeze hoặc MatchaĐI cỡ L, tặng 1 ly PhinĐi, Phin Đen Đá hoặc Bạc Xỉu cỡ S. Mã miễn phí trong Zalo mini app Highlands, hạn {D['expires']}, dùng tại quầy, mỗi hóa đơn 1 mã."))
    # 4. Menu
    def slugify(t):
        import unicodedata, re as _re
        t = unicodedata.normalize("NFD", t.replace("Đ", "D").replace("đ", "d"))
        t = "".join(c for c in t if unicodedata.category(c) != "Mn").lower()
        return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    tabs, toc, quick, sections = "", "", "", []
    for g in D["menu"]:
        gid = slugify(g["group"])
        r = "".join(f"<tr id='{slugify(n)}'><td>{E(n)}</td><td>{k(s)}</td><td>{k(m)}</td><td>{k(l)}</td></tr>" for n, s, m, l in g["items"])
        tabs += f"<h2 id='{gid}'>{E(g['group'])} Highlands</h2><div class='tbl'><table><tr><th>Món</th><th>S</th><th>M</th><th>L</th></tr>{r}</table></div>"
        toc += f'<a href="#{gid}">{E(g["group"])}</a>'
        ps = [x for it in g["items"] for x in it[1:] if x]
        quick += f"<tr><td><a href='#{gid}'>{E(g['group'])}</a></td><td>{len(g['items'])}</td><td>{min(ps)}K – {max(ps)}K</td></tr>"
        sections.append({"@type": "MenuSection", "name": g["group"], "hasMenuItem": [
            {"@type": "MenuItem", "name": n, "offers": [
                {"@type": "Offer", "name": f"Cỡ {sz}", "price": v * 1000, "priceCurrency": "VND"}
                for sz, v in (("S", s), ("M", m), ("L", l)) if v]} for n, s, m, l in g["items"]]})
    cp = [c[1] for c in D["cakes"]]
    quick += f"<tr><td><a href='#banh'>Bánh</a></td><td>{len(cp)}</td><td>{min(cp)}K – {max(cp)}K</td></tr>"
    toc += '<a href="#banh">Bánh</a><a href="#goi-gi-cho-re">Gọi gì cho rẻ</a>'
    sections.append({"@type": "MenuSection", "name": "Bánh", "hasMenuItem": [
        {"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": p * 1000, "priceCurrency": "VND"}} for n, p in D["cakes"]]})
    menu_ld = {"@type": "Menu", "@id": S["domain"] + "/menu-highlands-coffee/#menu", "name": f"Menu Highlands Coffee {month}",
               "inLanguage": "vi", "description": f"Giá đồ uống và bánh Highlands Coffee tại quầy, kiểm {D['menu_checked']} trên order.highlandscoffee.com.vn",
               "hasMenuSection": sections}
    allit = {n: (s, m, l) for g in D["menu"] for n, s, m, l in g["items"]}
    def pr(n):
        s, m, l = allit[n]
        return ", ".join(f"{v}K cỡ {z}" for z, v in (("S", s), ("M", m), ("L", l)) if v)
    hot_names = [n for n in ["Trà Sen Vàng Cốm Non", "MatchaĐI Latte Dâu Tây", "Americano Đào", "PhinĐI Kem Sữa", "Phin Sữa Đá", "MatchaĐI Latte", "Freeze Trà Xanh"] if n in allit]
    hot = "<ul>" + "".join(f"<li><a href='#{slugify(n)}'>{E(n)}</a>: {pr(n)}.</li>" for n in hot_names) + "</ul>"
    item_faqs = [(f"{n} Highland giá bao nhiêu?", f"{n} giá {pr(n)} tại quầy (kiểm {D['menu_checked']}).") for n in hot_names[:4]]
    nitems = sum(len(g["items"]) for g in D["menu"])
    cr = "".join(f"<tr><td>{E(n)}</td><td>{p}K</td></tr>" for n, p in D["cakes"])
    body = f"""<span class="stamp">Giá kiểm {D['menu_checked']} trên order.highlandscoffee.com.vn</span>
<div class="tldr">Menu Highlands Coffee {month}: cà phê phin rẻ nhất 29K (cỡ S), PhinĐI 45–55K, trà 45–65K, Freeze 55–69K, MatchaĐI 59–75K, bánh từ 14K. Giá tại quầy, có thể chênh nhẹ ở sân bay và khu du lịch.</div>
<div class="toc" role="navigation" aria-label="Mục lục menu">{toc}</div>
<h2 id="tom-tat">Thực đơn Highlands theo nhóm món</h2><div class="tbl"><table><tr><th>Nhóm</th><th>Số món</th><th>Giá</th></tr>{quick}</table></div>
<p>Bảng dưới có {nitems} đồ uống và {len(cp)} loại bánh. Mỗi đồ uống ghi giá cỡ S, M, L; dấu – là cỡ đó không bán. Cỡ lớn hơn thường đắt thêm 4K – 10K.</p>
{tabs}<h2 id="banh">Bánh Highlands</h2><div class="tbl"><table><tr><th>Bánh</th><th>Giá</th></tr>{cr}</table></div>
<h2 id="hoi-nhieu">Giá các món hay được hỏi</h2>{hot}
<h2 id="goi-gi-cho-re">Gọi gì cho rẻ</h2><ul><li>Rẻ nhất: Phin Sữa Đá, Phin Đen Đá, Bạc Xỉu cỡ S, đều 29K.</li><li>Ăn sáng nhanh: Phin Sữa Đá S + Bánh Mì Que Pate = 48K.</li><li>Đi nhóm: gom đủ 135K / 169K / 199K / 249K rồi dùng <a href="/ma-giam-gia-highlands-coffee/">mã giảm theo hóa đơn</a>. Xem <a href="/">mã còn dùng được hôm nay</a>.</li><li>Mua 2 ly Trà, Freeze hoặc MatchaĐI cỡ L: xem <a href="/highlands-mua-1-tang-1/">mã Mua 2 tặng 1</a> trước khi gọi.</li></ul>
<p>Đi muộn thì xem <a href="/gio-mo-cua-highlands/">giờ đóng cửa Highlands</a> trước.</p>
<p class="src">Nguồn giá: order.highlandscoffee.com.vn, kiểm {D['menu_checked']}.</p>"""
    urls.append(page("menu-highlands-coffee/", f"Menu Highland Coffee {month} – Bảng Giá Highlands Từng Món S/M/L",
                     f"Menu Highlands {month}: giá từng món cỡ S, M, L (cà phê từ 29K, trà, Freeze, MatchaĐI, bánh từ 14K), kèm cách gom món dùng mã giảm giá.",
                     "Menu Highland Coffee và bảng giá Highlands mới nhất", body,
                     [("Món rẻ nhất ở Highlands là gì?", "Đồ uống: Phin Sữa Đá, Phin Đen Đá, Bạc Xỉu cỡ S 29K. Đồ ăn: Bánh Mì Que Chấm Sữa 14K."),
                      ("Món đắt nhất là gì?", "MatchaĐI Dừa Mây cỡ L 75K."),
                      ("Cà phê sữa Highlands giá bao nhiêu?", "Phin Sữa Đá 29K cỡ S, 39K cỡ M, 45K cỡ L. Bạc Xỉu Đá cùng giá."),
                      ("Trà Highlands giá bao nhiêu?", "Trà Thạch Đào, Trà Thanh Đào, Trà Thạch Vải, Trà Sen Vàng, Trà Xanh Đậu Đỏ đều 45K cỡ S, 55K cỡ M, 65K cỡ L. Trà Sen Vàng Cốm Non chỉ có cỡ M 55K và L 65K."),
                      ("Highlands có những cỡ ly nào?", "Đa số đồ uống có 3 cỡ S, M, L. Một số món chỉ bán cỡ M hoặc M và L, bảng ghi dấu – ở cỡ không bán."),
                      *item_faqs,
                      ("Menu Highland ở sân bay có khác không?", "Cửa hàng sân bay và khu du lịch có thể bán giá cao hơn bảng này và không nhận mã giảm giá Zalo."),
                      ("Dùng mã giảm giá cho món nào trong menu?", "Mã giảm theo tổng hóa đơn nên áp dụng cho mọi món tại quầy khi đủ ngưỡng, mỗi hóa đơn 1 mã. Mã Mua 2 tặng 1 chỉ cho nhóm món ghi trong điều kiện mã.")],
                     "Menu & giá", extra=[menu_ld]))
    # 5. Giờ mở cửa
    body = """<span class="stamp">Theo trang cửa hàng chính thức, đối chiếu 21/11/2026</span>
<div class="tldr">Phần lớn cửa hàng Highlands mặt phố mở <b>7:00 – 23:00</b> mỗi ngày. Có nơi mở sớm từ 6:00, cửa hàng trong tòa văn phòng đóng 22:00, vài điểm ở sân bay Tân Sơn Nhất mở cả ngày đêm.</div>
""" + f"""<p class="ans">Trước khi đi: hôm nay có <b>{n} mã Highlands</b> còn dùng được đến {D['expires']}. <a href="/#ma" data-src="gio-mo-cua-box">Xem mã hôm nay</a> · <a href="/menu-highlands-coffee/">Menu và giá từng món</a></p>
""" + """<h2>Highlands mấy giờ đóng cửa?</h2><p>Cửa hàng mặt phố thường đóng lúc <b>23:00</b>, cửa hàng trong tòa văn phòng đóng 22:00, cửa hàng phục vụ giờ hành chính đóng 18:00. Đi muộn thì xem giờ của đúng cửa hàng theo cách ở dưới.</p>
<h2>Theo loại cửa hàng</h2><div class="tbl"><table><tr><th>Loại</th><th>Giờ thường gặp</th></tr>
<tr><td>Mặt phố</td><td>7:00 – 23:00</td></tr><tr><td>Mở sớm (vd. phố đi bộ Nguyễn Huệ)</td><td>6:00 hoặc 6:30 – 23:00</td></tr>
<tr><td>Trong tòa văn phòng</td><td>7:00 – 22:00</td></tr><tr><td>Phục vụ giờ hành chính</td><td>7:00 – 18:00, có nơi nghỉ Chủ nhật</td></tr>
<tr><td>Sân bay Tân Sơn Nhất</td><td>Một số điểm 24/24</td></tr></table></div>
<p>Trong mẫu 26 cửa hàng ở Quận 1 và Tân Bình (không tính sân bay), 21 cửa hàng mở 7:00 – 23:00.</p>
<h2>Cách xem giờ của đúng cửa hàng gần bạn</h2><ol><li>Mở trang hệ thống cửa hàng trên highlandscoffee.com.vn.</li><li>Chọn tỉnh và quận.</li><li>Mỗi cửa hàng ghi giờ mở và đóng cửa.</li></ol>
<p>Lưu ý: mã giảm giá Zalo không dùng ở cửa hàng sân bay, nên nếu định dùng mã thì chọn cửa hàng mặt phố.</p>
<p class="src">Nguồn: highlandscoffee.com.vn, mục hệ thống cửa hàng, đối chiếu 21/11/2026.</p>"""
    urls.append(page("gio-mo-cua-highlands/", "Highlands Mấy Giờ Mở Cửa, Mấy Giờ Đóng Cửa? Đa Số 7h–23h (2026)",
                     "Highlands Coffee mở cửa mấy giờ: đa số 7:00–23:00, có nơi từ 6:00, tòa văn phòng đóng 22:00, sân bay 24/24. Số liệu từ trang cửa hàng chính thức.",
                     "Highlands mấy giờ mở cửa, mấy giờ đóng cửa?", body,
                     [("Highlands mấy giờ đóng cửa?", "Đa số cửa hàng mặt phố đóng lúc 23:00, trong tòa văn phòng 22:00, cửa hàng giờ hành chính 18:00. Vài điểm ở sân bay Tân Sơn Nhất mở 24/24."),
                      ("Highlands mở cửa từ mấy giờ?", "Đa số mở từ 7:00, một số cửa hàng mở sớm từ 6:00 hoặc 6:30."),
                      ("Highlands có mở 24/24 không?", "Chỉ một số điểm trong sân bay Tân Sơn Nhất. Cửa hàng mặt phố thường đóng lúc 23:00."),
                      ("Chủ nhật Highlands có mở không?", "Có, đa số mở cả tuần. Một số cửa hàng trong khu văn phòng nghỉ Chủ nhật.")], "Giờ mở cửa"))
    # 5b. Khuyến mãi ngân hàng, ví, chương trình có thời hạn (bot thêm vào data.json "promos")
    tday = iso(D["today"])
    live = [p for p in D.get("promos", []) if p["start"] <= tday <= p["end"]]
    done = [p for p in D.get("promos", []) if p["end"] < tday]
    def dm(x):
        return x[8:10] + "/" + x[5:7] + "/" + x[:4]
    secs, rows, plist = "", "", []
    for p in live:
        rows += f"<tr><td><a href='#{p['id']}'>{E(p['short'])}</a></td><td>{E(p['name'].split(': ', 1)[-1])}</td><td>{dm(p['end'])}</td></tr>"
        lis = "".join(f"<li>{E(x)}</li>" for x in p["points"])
        bud = " hoặc đến khi hết ngân sách" if p.get("or_budget") else ""
        secs += (f"<h2 id='{p['id']}'>{E(p['name'])}</h2><p><b>Thời gian:</b> {dm(p['start'])} – {dm(p['end'])}{bud}. <b>Dành cho:</b> {E(p['who'])}</p>"
                 f"<ul>{lis}</ul><p><b>Tính thử:</b> {E(p['tip'])}</p>"
                 f"<p class='src'>Nguồn: <a href='{E(p['source'])}' rel='nofollow noopener' target='_blank'>{E(p['source_name'])}</a>, đối chiếu {p['checked']}.</p>")
        plist.append({"@type": "Offer", "name": p["name"], "url": S["domain"] + "/khuyen-mai-highlands/#" + p["id"],
                      "validFrom": p["start"], "validThrough": p["end"] + "T23:59:59+07:00",
                      "offeredBy": {"@type": "Organization", "name": "Highlands Coffee"}})
    if not live:
        secs = "<p>Hiện chưa có ưu đãi thẻ ngân hàng hay ví nào còn hạn mà trang xác minh được từ nguồn chính thức. Mã giảm giá Zalo vẫn dùng bình thường.</p>"
    old = "".join(f"<li>{E(p['name'])} ({dm(p['start'])} – {dm(p['end'])})</li>" for p in done[-8:])
    names_live = ", ".join(p["short"] for p in live) or "chưa có chương trình nào"
    body = f"""<span class="stamp">{len(live)} ưu đãi thẻ còn hạn · đối chiếu nguồn ngân hàng</span>
<div class="tldr">Ngoài <a href="/#ma">mã Zalo hôm nay</a>, một số ngân hàng có ưu đãi riêng khi trả tiền ở Highlands bằng thẻ. Trang này chỉ ghi chương trình có trang chính thức của ngân hàng hoặc ví, kèm hạn và điều kiện thẻ.</div>
{('<h2>Đang chạy</h2><div class="tbl"><table><tr><th>Thẻ / ví</th><th>Ưu đãi</th><th>Đến</th></tr>' + rows + '</table></div>') if live else ''}
{secs}
<h2>Dùng chung với mã Zalo được không?</h2><p>Các trang thể lệ ở trên không ghi rõ. Mã Zalo vẫn theo luật mỗi hóa đơn 1 mã. Muốn cộng cả hai, hỏi nhân viên trước khi quét mã, vì nhiều chương trình thẻ chỉ tính trên hóa đơn chưa giảm.</p>
<h2>Không có thẻ ở trên thì sao</h2><p>Dùng <a href="/ma-giam-gia-highlands-coffee/">mã giảm theo hóa đơn</a> (giảm 30K–65K) hoặc <a href="/highlands-mua-1-tang-1/">Mua 2 tặng 1</a>, lấy miễn phí qua Zalo, không cần thẻ ngân hàng nào.</p>
{('<h2>Đã kết thúc</h2><ul>' + old + '</ul>') if old else ''}"""
    urls.append(page("khuyen-mai-highlands/", f"Khuyến Mãi Highland {month} – Ưu Đãi Thẻ Ngân Hàng Còn Hạn",
                     f"Khuyến mãi Highlands Coffee tháng {month} khi trả bằng thẻ: {names_live}. Ghi rõ mức giảm, thẻ nào được dùng, cửa hàng không áp dụng, hạn.",
                     f"Khuyến mãi Highlands tháng {month}: ưu đãi thẻ ngân hàng", body,
                     [("Highlands có giảm giá khi trả bằng thẻ ngân hàng không?", f"Có, tháng {month} đang có: {names_live}. Mỗi chương trình có điều kiện thẻ riêng, xem từng mục trên trang."),
                      ("Ưu đãi thẻ có dùng khi đặt ShopeeFood, GrabFood không?", "Các chương trình ở đây tính khi thanh toán tại quầy Highlands. Đặt qua ứng dụng giao đồ ăn thì theo khuyến mãi của ứng dụng đó."),
                      ("Làm sao biết thẻ Sacombank của mình có được không?", "Xem 6 số đầu trên thẻ, nếu nằm trong danh sách ở mục Sacombank là được.")] if live else None,
                     "Khuyến mãi", False,
                     (f"Tháng {month} có {len(live)} ưu đãi Highlands khi trả bằng thẻ: " + "; ".join(p["name"] + " (đến " + dm(p["end"]) + ")" for p in live) + ". Mã giảm giá Zalo vẫn dùng riêng, mỗi hóa đơn 1 mã.") if live else "",
                     [{"@type": "ItemList", "name": f"Ưu đãi thẻ Highlands tháng {month}", "itemListElement": [{"@type": "ListItem", "position": i, "item": o} for i, o in enumerate(plist, 1)]}] if plist else None))
    # 6. Giới thiệu
    body = f"""<p>Voucher Highlands Hôm Nay là trang tổng hợp độc lập, không thuộc Highlands Coffee. Mỗi sáng trang mở Zalo mini app Highlands, ghi lại mã đang có, ngưỡng hóa đơn và hạn dùng, rồi gỡ mã đã hết.</p>
<h2>Cách kiểm tra</h2><ul><li>Mã: đối chiếu trực tiếp trong Zalo mini app Highlands, ghi ngày kiểm ở mỗi mã.</li><li>Giá món: đối chiếu trên order.highlandscoffee.com.vn.</li><li>Giờ mở cửa: theo trang hệ thống cửa hàng chính thức.</li><li>Thông tin chỉ thấy ở 1 nguồn thì ghi rõ "chưa chắc" hoặc không đăng.</li></ul>
<h2>Liên hệ</h2><p>Báo mã sai hoặc hết hạn qua <a href="{S['fb_page']}" rel="nofollow">trang Facebook</a>.</p>
<h2>Liên kết tiếp thị</h2><p>Một số nút "Lấy mã" là liên kết tiếp thị. Bạn không trả thêm đồng nào, mã vẫn miễn phí.</p>"""
    urls.append(page("gioi-thieu/", "Giới Thiệu – Voucher Highlands Hôm Nay", "Ai làm trang Voucher Highlands Hôm Nay, cách kiểm tra mã mỗi sáng và liên hệ.",
                     "Giới thiệu", body, None, "Giới thiệu"))
    import shutil
    shutil.copytree(os.path.join(HERE, "img"), os.path.join(OUT, "img"), dirs_exist_ok=True)
    shutil.copytree(os.path.join(HERE, "video"), os.path.join(OUT, "video"), dirs_exist_ok=True)
    shutil.copytree(os.path.join(HERE, "static"), OUT, dirs_exist_ok=True)
    # sitemap, robots, favicon, 404
    lm = iso(D["today"])
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{lm}</lastmod></url>" for u in urls)
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    rb = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Bingbot"]) + f"User-agent: *\nAllow: /\n\nSitemap: {S['domain']}/sitemap.xml\n" if S["allow_index"] else "User-agent: *\nDisallow: /\n"
    open(os.path.join(OUT, "robots.txt"), "w").write(rb)
    names = {"": "Voucher Highlands hôm nay: mã còn dùng được, ngưỡng hóa đơn, hạn dùng",
             "ma-giam-gia-highlands-coffee/": "Bảng mã giảm giá Highlands theo hóa đơn, cách gom món đủ ngưỡng, lý do mã bị từ chối",
             "highlands-mua-1-tang-1/": "Highlands mua 1 tặng 1 / mua 2 tặng 1: tháng này có không, món áp dụng",
             "khuyen-mai-highlands/": "Khuyến mãi Highlands khi trả bằng thẻ ngân hàng/ví: chương trình còn hạn, điều kiện thẻ",
             "menu-highlands-coffee/": "Menu Highlands Coffee kèm giá từng món cỡ S/M/L và bánh",
             "gio-mo-cua-highlands/": "Giờ mở cửa, đóng cửa Highlands theo loại cửa hàng",
             "gioi-thieu/": "Ai làm trang, cách kiểm tra mã, liên hệ"}
    codes = "\n".join(f"- {v['title']} (hạn {D['expires']})" for v in D["vouchers"])
    llms = f"""# {S['name']}

> Trang tổng hợp độc lập mã giảm giá Highlands Coffee tại Việt Nam, không thuộc Highlands Coffee. Mã lấy miễn phí trong Zalo mini app Highlands, dùng tại quầy, mỗi hóa đơn 1 mã. Cập nhật {D['today']}; mã đối chiếu {D['checked']}; giá món kiểm {D['menu_checked']}.

## Mã đang có tháng {D['month']}
{codes}

## Trang chính
""" + "\n".join(f"- [{names[s]}]({S['domain']}/{s})" for s in names) + f"""

## Nguồn dữ liệu
- Mã: Zalo mini app Highlands (kiểm trực tiếp)
- Giá món: order.highlandscoffee.com.vn
- Giờ mở cửa: highlandscoffee.com.vn, mục hệ thống cửa hàng
"""
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(llms)
    open(os.path.join(OUT, "ban-dung.txt"), "w").write(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime("build %d/%m/%Y %H:%M") + "\n")
    open(os.path.join(OUT, "favicon.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" xmlns:c2pa="http://c2pa.org/manifest"><rect width="64" height="64" rx="16" fill="#fff"/><path d="M14 24h32l-3 24a6 6 0 0 1-6 5H23a6 6 0 0 1-6-5z" fill="#a3241c"/><path d="M46 28h3a6 6 0 0 1 0 12h-4" stroke="#a3241c" stroke-width="4" fill="none"/><path d="M24 10c-3 3 3 5 0 9M32 10c-3 3 3 5 0 9" stroke="#e0a23a" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="25" cy="32" r="3.2" fill="#fff"/><circle cx="35" cy="43" r="3.2" fill="#fff"/><path d="M37 30L23 45" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/><metadata><c2pa:manifest>AAAWgmp1bWIAAAAeanVtZGMycGEAEQAQgAAAqgA4m3EDYzJwYQAAABZcanVtYgAAAEdqdW1kYzJtYQARABCAAACqADibcQN1cm46YzJwYTplMzU0ODdhZS0zZDkwLTQyODEtYTdkZS02MGJiNTQ2MWQzODQAAAADl2p1bWIAAAApanVtZGMyYXMAEQAQgAAAqgA4m3EDYzJwYS5hc3NlcnRpb25zAAAAALxqdW1iAAAARGp1bWRjYm9yABEAEIAAAKoAOJtxE2MycGEuaW5ncmVkaWVudC52MwAAAAAYYzJzaIrumTqcRetMyDnwg/8BIUkAAABwY2JvcqNpZGM6Zm9ybWF0bWltYWdlL3N2Zyt4bWxqaW5zdGFuY2VJRHgseG1wOmlpZDoxNWQ5MzA4ZS0zYjZlLTQ0OTktYWQxZC0zNmU5NWQyM2VhZjBscmVsYXRpb25zaGlwaHBhcmVudE9mAAAB4mp1bWIAAABBanVtZGNib3IAEQAQgAAAqgA4m3ETYzJwYS5hY3Rpb25zLnYyAAAAABhjMnNowbTPmytv0Rt4W57eeiLVuwAAAZljYm9yomdhY3Rpb25zgqJmYWN0aW9ua2MycGEub3BlbmVkanBhcmFtZXRlcnOha2luZ3JlZGllbnRzgaJjdXJseC1zZWxmI2p1bWJmPWMycGEuYXNzZXJ0aW9ucy9jMnBhLmluZ3JlZGllbnQudjNkaGFzaFggr1V/TMmx78NdJU4y+c1T38AOts+N+foM0plO4l2C9vukZmFjdGlvbngdY29tLmFudGhyb3BpYy5jbGF1ZGUucHJvdmlkZWRqcGFyYW1ldGVyc6F4H2NvbS5hbnRocm9waWMub3JpZ2luLWNvbmZpZGVuY2VndW5rbm93bmtkZXNjcmlwdGlvbnhmQ2xhdWRlIHByb3ZpZGVkIHRoaXMgZmlsZSBhdCB0aGUgcmVxdWVzdCBvZiBhIHVzZXIgYW5kIG1heSBoYXZlIGNyZWF0ZWQgb3IgbW9kaWZpZWQgdGhlIGZpbGUgY29udGVudHMubXNvZnR3YXJlQWdlbnShZG5hbWVmQ2xhdWRlcmFsbEFjdGlvbnNJbmNsdWRlZPUAAADIanVtYgAAAEBqdW1kY2JvcgARABCAAACqADibcRNjMnBhLmhhc2guZGF0YQAAAAAYYzJzaAAiwtJ3B8bPrZFeHiugiV8AAACAY2JvcqVjYWxnZnNoYTI1NmNwYWRMAAAAAAAAAAAAAAAAZGhhc2hYIGbRIyUqc3+jSOfeT2y6UWD4ss7I62fx5kV8pZx7MLHWZG5hbWVuanVtYmYgbWFuaWZlc3RqZXhjbHVzaW9uc4GiZXN0YXJ0GQJsZmxlbmd0aBkeBAAAAj5qdW1iAAAAJ2p1bWRjMmNsABEAEIAAAKoAOJtxA2MycGEuY2xhaW0udjIAAAACD2Nib3KlY2FsZ2ZzaGEyNTZpc2lnbmF0dXJleE1zZWxmI2p1bWJmPS9jMnBhL3VybjpjMnBhOmUzNTQ4N2FlLTNkOTAtNDI4MS1hN2RlLTYwYmI1NDYxZDM4NC9jMnBhLnNpZ25hdHVyZWppbnN0YW5jZUlEeCx4bXA6aWlkOjdmYzVjMGJjLWU2MDctNGNhZC1iNjJjLWE5NzU0MDE2MTM4MnJjcmVhdGVkX2Fzc2VydGlvbnODomN1cmx4LXNlbGYjanVtYmY9YzJwYS5hc3NlcnRpb25zL2MycGEuaW5ncmVkaWVudC52M2RoYXNoWCCvVX9MybHvw10lTjL5zVPfwA62z435+gzSmU7iXYL2+6JjdXJseCpzZWxmI2p1bWJmPWMycGEuYXNzZXJ0aW9ucy9jMnBhLmFjdGlvbnMudjJkaGFzaFggrYJnMF4PRkmXaHqsgfHyCWMCIgo2YwtTTMg8ykjmYCOiY3VybHgpc2VsZiNqdW1iZj1jMnBhLmFzc2VydGlvbnMvYzJwYS5oYXNoLmRhdGFkaGFzaFggnV+gZBFnYDqLv8ABU6WsURYWVs4O0INV0w05m37mxHp0Y2xhaW1fZ2VuZXJhdG9yX2luZm+jZG5hbWVvQW50aHJvcGljIEZpbGVzZ3ZlcnNpb25lMS4wLjBrc3BlY1ZlcnNpb25lMi40LjAAABA4anVtYgAAAChqdW1kYzJjcwARABCAAACqADibcQNjMnBhLnNpZ25hdHVyZQAAABAIY2JvctKEWQISogEmGCFZAgowggIGMIIBjaADAgECAhRA5aAK7sI50L64g/oGQgU9Z1UTADAKBggqhkjOPQQDAzBJMRcwFQYDVQQKEw5BbnRocm9waWMsIFBCQzEuMCwGA1UEAxMlQW50aHJvcGljIENvbnRlbnQgQ3JlZGVudGlhbHMgUm9vdCBDQTAeFw0yNjA4MDcxODQzNTZaFw0yODA4MDYxOTQzNTZaMEQxFzAVBgNVBAoTDkFudGhyb3BpYywgUEJDMSkwJwYDVQQDEyBBbnRocm9waWMgQ2xhdWRlIENvbnRlbnQgU2lnbmluZzBZMBMGByqGSM49AgEGCCqGSM49AwEHA0IABJh6CmvLUBgFFNU0vUKlOVtE6djd17L5SuwX0LemFisBM3dkd/3cyjxFA3Qo5S46fX0/ihY0VZ7mfb9KF703t5OjWDBWMA4GA1UdDwEB/wQEAwIHgDAVBgNVHSUEDjAMBgorBgEEAYPoXgIBMAwGA1UdEwEB/wQCMAAwHwYDVR0jBBgwFoAUzlHiBIFOZFsj+OPEz5o+nMHXXMIwCgYIKoZIzj0EAwMDZwAwZAIwMXMdFJ4BetLLVY7ORuE9noqbbAZOZn/aArXyTwFAZfKrPzxF2vPoJNf1+UCdg1XGAjBwX1zd9WGqYkqmL5SFqw1QySjr1zJfpJM9+1rdDwSPLMOPOjKuiXjoU/pUUeG9RwmhY3BhZFkNngAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAPZYQGvt3B6yDhVmC2libePHqHF8hEVg1viCTLTPkWcWvFfdVw7D6RmUfoQdM/Gqnb0uuEw4PFliQIK6me8SVieM1wc=</c2pa:manifest></metadata></svg>')
    return urls


if __name__ == "__main__":
    for u in build():
        print(u)
