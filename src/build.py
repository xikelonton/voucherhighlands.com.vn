#!/usr/bin/env python3
"""Site tĩnh voucherhighlands.com.vn. Sửa data.json rồi chạy: python3 build.py -> ../dist/"""
import json, os, re, html, datetime
from art import SPRITE, use, voucher_art, GROUP_ART

# Ảnh đại diện mỗi nhóm món (ảnh thật, khác nhau giữa các nhóm)
GROUP_PIC = {"Cà phê phin": "Bạc Xỉu Đá", "PhinĐI": "PhinĐI Kem Sữa", "Cà phê máy": "Latte", "Trà": "Trà Sen Vàng",
             "Freeze": "Cookies & Cream", "Đồ uống khác": "Chanh Đá Xay"}
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "dist")
D = json.load(open(os.path.join(HERE, "data.json"), encoding="utf-8"))
if os.environ.get("VHN_TODAY"):  # chạy thử ngày khác: VHN_TODAY=31/12/2026 VHN_OUT=/tmp/thu python3 src/build.py
    D["today"] = os.environ["VHN_TODAY"]
OUT = os.environ.get("VHN_OUT", OUT)
S = D["site"]
E = html.escape

# 26/12/2026: hết hạn mà chưa có mã tháng mới -> giữ đủ vé và nút Lấy mã, ghi hạn thật + "đang chờ cập nhật hạn mới" (Long: voucher không ngắt quãng), không xuất Offer. Thay vouchers/month/expires trong data.json là tự về bình thường.
_T = "-".join(reversed(D["today"].split("/")))
HET = _T > D["expires_iso"]
_m, _y = int(D["month"].split("/")[0]), int(D["month"].split("/")[1])
OLD_M = str(_m)  # tháng của mã đã hết
_nx = max((_y + _m // 12, _m % 12 + 1), (int(_T[:4]), int(_T[5:7])))
NEXT_M = f"{_nx[1]}/{_nx[0]}"  # tháng đang chờ mã
CHO = "đang chờ cập nhật hạn mới"
HSD_CU = f"hạn {D['expires']}, {CHO}"  # câu dùng khi mã đã qua hạn mà chưa có mã tháng mới
# 01/01/2027: mã tháng mới có ngày bắt đầu (starts_iso) sau hôm nay -> ghi "áp dụng từ dd/mm", không ghi "còn dùng được hôm nay".
CHUA = bool(D.get("starts_iso")) and _T < D["starts_iso"]
TU = D.get("starts", "")[:5]


def chua_fix(t):
    if not CHUA:
        return t
    t = re.sub(r"(?:mã )?còn dùng được hôm nay|dùng được hôm nay", lambda m: ("mã " if m.group(0).startswith("mã ") else "") + f"áp dụng từ {TU}", t)
    t = t.replace("còn dùng được đến ", f"áp dụng từ {TU} đến ")
    t = re.sub(r"còn dùng được(?!\s*không)", f"áp dụng từ {TU}", t)
    t = re.sub(r"Còn Dùng(?: Được)?(?: Hôm Nay)?(?! Được)(?!\s*Không)|Dùng Được Hôm Nay", f"Áp Dụng Từ {TU}", t).replace("dùng được đến ", f"áp dụng từ {TU} đến ")
    t = t.replace("còn hạn đến ", f"áp dụng từ {TU} đến ").replace(f"(hạn {D['expires']})", f"(áp dụng {TU}–{D['expires']})")
    return t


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


# Gắn nguồn đơn AccessTrade (26/12/2026). Link gốc vẫn là shorten.asia (dự phòng khi JS tắt);
# script đổi sang deep link cùng đích, kèm sub1–3 và utm_* để báo cáo "Report utm" tách được site/kênh/chiến dịch.
AFF_JS = """<script>(function(){var B=%s,K="vhn_src",T=2592e6,q=new URLSearchParams(location.search),r="",o=null;
function g(k){return(q.get(k)||"").replace(/[^\\w.-]/g,"").slice(0,60)}
try{r=document.referrer?new URL(document.referrer).hostname:""}catch(e){}
var m="",c=g("utm_campaign")||g("gad_campaignid");
if(q.has("gclid")||q.has("gbraid")||q.has("wbraid")||q.has("gad_source"))m="google_ads";
else if(g("utm_source"))m=g("utm_source");
else if(r&&r!==location.hostname)m=/(^|\\.)google\\./.test(r)?"google_seo":/bing\\./.test(r)?"bing_seo":/facebook|fb\\./.test(r)?"facebook":/zalo/.test(r)?"zalo":/tiktok/.test(r)?"tiktok":/chatgpt|openai|perplexity|gemini/.test(r)?"ai":"ref_"+r.slice(0,40);
try{if(m)localStorage.setItem(K,JSON.stringify({m:m,c:c,t:Date.now()}));o=JSON.parse(localStorage.getItem(K)||"null")}catch(e){o=m?{m:m,c:c,t:Date.now()}:null}
if(!o||Date.now()-o.t>T)o={m:"direct",c:""};
var pg=location.pathname.replace(/^\\/|\\/$/g,"").replace(/\\//g,"_")||"trang-chu";
function f(a){if(!a||!/shorten\\.asia\\/Wrdb63MD/.test(a.href))return;var s=a.dataset.src||"nut",e=encodeURIComponent;
a.href=B+"&sub1="+e("vhn_"+s)+"&sub2="+e(pg)+"&sub3="+e(o.m+(o.c?"_"+o.c:""))+"&utm_source=voucherhighlands&utm_medium="+e(o.m)+"&utm_campaign="+e(o.c||"khong")+"&utm_content="+e(pg+"_"+s)}
function all(){document.querySelectorAll("a[href*=shorten]").forEach(f)}
document.addEventListener("click",function(e){f(e.target.closest&&e.target.closest("a[href*=shorten]"))},true);
document.readyState==="loading"?document.addEventListener("DOMContentLoaded",all):all()})();</script>""" % json.dumps(S.get("aff_deep", "")) if S.get("aff_deep") else ""


CSS = """
:root{--bg:#fbf7f2;--card:#fff;--ink:#2a1d17;--mute:#6f625b;--brand:#a3241c;--brand2:#7a1a14;--ok:#1f7a4d;--line:#eadfd5}
*{box-sizing:border-box}.upd{margin:-6px 0 10px;color:var(--mute);font-size:13px}html{-webkit-text-size-adjust:100%}#ma{scroll-margin-top:110px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
a{color:var(--brand)}html{scroll-behavior:smooth}
.nle{background:#fff0c2;color:#3a1c14;border-bottom:1px solid #f0d48a;text-align:center;font-size:15px;line-height:1.5}.nle .wrap{padding-top:10px;padding-bottom:10px}
header{position:sticky;top:0;z-index:30;background:linear-gradient(135deg,#b52a20,#8a1d16);color:#fff;transition:box-shadow .25s}
header.sc{box-shadow:0 6px 18px rgba(80,20,10,.28)}
.wrap{max-width:760px;margin:0 auto;padding:0 16px}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0 8px;transition:padding .25s}
header.sc .top{padding:7px 0 5px}
.logo{display:flex;align-items:center;gap:9px;color:#fff;font-weight:800;text-decoration:none;font-size:17px;letter-spacing:-.2px}
.logo i{display:grid;place-items:center;width:32px;height:32px;border-radius:10px;background:#fff;color:var(--brand);font-style:normal;font-size:17px;box-shadow:0 2px 6px rgba(0,0,0,.18);transition:width .25s,height .25s}
header.sc .logo i{width:28px;height:28px}
.logo i{padding:2px}.logo i svg{width:100%;height:100%;display:block}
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

/* 12/2026 giao diện mobile: thẻ mã dạng vé, hình minh họa tự vẽ */
.slo{margin:0 0 4px;font-size:18px;line-height:1.3;font-weight:800;color:var(--brand)}
.hero .gia{margin:8px 0 0}
.ph{display:flex;align-items:center;gap:12px;margin:14px 0 4px}.ph>div{flex:1;min-width:0}.ph h1{margin:0 0 4px}.ph .upd{margin:0}
.ph-art{flex:0 0 auto;width:84px;height:84px;padding:8px;border-radius:22px;background:radial-gradient(circle at 30% 30%,#fff,#f6e6d8);box-shadow:inset 0 0 0 1px var(--line)}
@media(min-width:640px){.ph-art{width:110px;height:110px}}
.hero{background:linear-gradient(135deg,#fff4e0,#ffe3d6);border:1px solid #f3d2bf;border-radius:16px;padding:10px 12px;margin:8px 0 12px}
.hero .stamp{background:#1f7a4d;color:#fff;font-size:14px;padding:4px 10px}
.hero p{margin:6px 0 8px;font-size:14px;line-height:1.45}
.pick{display:flex;gap:6px;align-items:center;overflow-x:auto;scrollbar-width:none;margin:0 -12px;padding:0 12px 2px}.pick::-webkit-scrollbar{display:none}.pick b{flex:0 0 auto;font-size:13px}
.pick button{flex:0 0 auto;font:inherit;font-size:13px;font-weight:700;border:1.5px solid #e0a11b;background:#fff;color:var(--ink);padding:6px 11px;border-radius:999px;cursor:pointer;min-height:36px;white-space:nowrap}
.pick button.on{background:#e0a11b;color:#2a1d17}
.tks{display:grid;gap:12px;margin:12px 0}
@media(min-width:640px){.tks{grid-template-columns:1fr 1fr}}
.tk{--c:#c0392b;position:relative;display:flex;background:#fff;border-radius:16px;box-shadow:0 3px 14px rgba(90,30,20,.10);border:1px solid var(--line);transition:transform .15s,box-shadow .15s;scroll-margin-top:120px}
.tk:nth-child(6n+2){--c:#d35400}.tk:nth-child(6n+3){--c:#1f7a4d}.tk:nth-child(6n+4){--c:#2a6f9e}.tk:nth-child(6n+5){--c:#8e3fa8}.tk:nth-child(6n+6){--c:#7a4a2a}
.tk.best{border:2px solid #e0a11b;box-shadow:0 6px 20px rgba(224,161,27,.30)}
.tk.hl{animation:hl 1.6s 2}@keyframes hl{50%{box-shadow:0 0 0 6px rgba(224,161,27,.55)}}
.cu{color:var(--mute)}.cho .btn{padding:11px 16px;font-size:16px;border-radius:12px}.dk{font-size:12.5px;line-height:1.45;margin:0 0 8px;padding:6px 8px;border-radius:8px;background:#fff4e0;clear:both}
.tk-l{position:relative;flex:0 0 104px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:10px 6px;color:#fff;text-decoration:none;border-radius:15px 0 0 15px;background:var(--c);background:linear-gradient(160deg,var(--c),color-mix(in srgb,var(--c) 70%,#000));text-align:center}
.tk-l:after{content:"";position:absolute;right:-1px;top:8px;bottom:8px;border-right:2px dashed rgba(255,255,255,.75)}
.tk-l svg{width:52px;height:52px;filter:drop-shadow(0 2px 3px rgba(0,0,0,.25))}
.tk-l .v{font-size:25px;font-weight:900;line-height:1;letter-spacing:-.5px}.tk-l small{font-size:11px;font-weight:700;opacity:.9;text-transform:uppercase;letter-spacing:.5px}
.tk-r{flex:1;min-width:0;padding:10px 12px 12px;display:flex;flex-direction:column}
.tk-r:before,.tk-r:after{content:"";position:absolute;left:96px;width:16px;height:16px;border-radius:50%;background:var(--bg)}
.tk-r:before{top:-9px;box-shadow:inset 0 -1px 0 var(--line)}.tk-r:after{bottom:-9px;box-shadow:inset 0 1px 0 var(--line)}
.tk-p{float:right;width:88px;margin:0 0 6px 10px;text-align:center}.tk-p img{display:block;width:88px;height:132px;object-fit:cover;border-radius:10px;box-shadow:0 2px 8px rgba(0,0,0,.15);background:#f1e4da}.tk-p figcaption{font-size:10px;line-height:1.3;color:var(--mute);margin-top:3px}.tk-r{display:block}.tk .meta,.tk .btn{clear:both}.tk h3{font-size:17px;margin:0;line-height:1.3}.tk h3 span{display:block;font-size:14px;color:var(--mute);font-weight:600}
.tk .rib{position:static;align-self:flex-start;margin:0 0 4px;font-size:11px;padding:2px 8px}
.tk .note{font-size:13px;line-height:1.45;margin:4px 0 6px}
.tk .meta{margin:0 0 8px;font-size:12px}.tk .meta span{white-space:nowrap}.tk .sv{color:var(--c);font-weight:800}
.tk .btn{display:flex;align-items:center;justify-content:center;gap:6px;margin:0;min-height:44px;font-size:16px;border-radius:12px;background:linear-gradient(180deg,#d9432f,var(--brand2));box-shadow:0 3px 0 #5b120e;animation:pulse 2.4s infinite}
.tk .btn:active{transform:translateY(2px);box-shadow:0 1px 0 #5b120e}
@media(prefers-reduced-motion:reduce){.tk .btn,.tk.hl{animation:none}}
.vstrip{display:flex;gap:8px;overflow-x:auto;padding:4px 2px 10px;margin:10px -16px 6px;padding-left:16px;scrollbar-width:none;scroll-snap-type:x proximity}.vstrip::-webkit-scrollbar{display:none}
.vs{flex:0 0 auto;scroll-snap-align:start;display:flex;align-items:center;gap:8px;min-width:150px;padding:8px 12px 8px 8px;border-radius:14px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);box-shadow:0 2px 8px rgba(90,30,20,.08)}
.vs svg{width:36px;height:36px;flex:0 0 auto}.vs b{display:block;color:var(--brand);font-size:15px;line-height:1.2}.vs small{display:block;font-size:12px;color:var(--mute)}
.vs-h{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-top:14px;font-weight:800;font-size:15px}.vs-h a{flex:0 0 auto;font-size:13px;font-weight:700}
.steps{display:grid;gap:10px;margin:12px 0;padding:0;list-style:none;counter-reset:st}
@media(min-width:640px){.steps{grid-template-columns:repeat(3,1fr)}}
.steps li{counter-increment:st;position:relative;display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px}
.steps li svg{flex:0 0 52px;width:52px;height:52px}
.steps li:before{content:counter(st);position:absolute;top:-8px;left:-6px;width:24px;height:24px;border-radius:50%;background:var(--brand);color:#fff;font-weight:800;font-size:13px;display:grid;place-items:center}
.gcards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:12px 0}
@media(min-width:640px){.gcards{grid-template-columns:repeat(4,minmax(0,1fr))}}
.gcards a{display:flex;flex-direction:column;align-items:center;text-align:center;gap:2px;padding:12px 8px;background:#fff;border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink);box-shadow:0 2px 8px rgba(90,30,20,.06)}
.gcards svg{width:46px;height:46px}.gcards b{font-size:15px}.gcards span{font-size:13px;color:var(--mute)}.gcards i{font-style:normal;font-weight:800;color:var(--brand);font-size:14px}
h2 .hi{width:30px;height:30px;vertical-align:-7px;margin-right:6px}
.combo{display:grid;gap:10px;margin:12px 0}@media(min-width:640px){.combo{grid-template-columns:1fr 1fr}}
.combo div{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-left:4px solid #e0a11b;border-radius:12px;padding:10px 12px;font-size:15px}
.combo svg{flex:0 0 46px;width:46px;height:46px}
.hrs{list-style:none;padding:0;margin:12px 0;display:grid;gap:10px}
.hrs li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.hrs .lb{display:flex;justify-content:space-between;gap:8px;font-size:14px;font-weight:700}.hrs .lb span{color:var(--brand);white-space:nowrap}
.bar{position:relative;height:12px;margin-top:6px;border-radius:6px;background:repeating-linear-gradient(90deg,#f1e4da 0 calc(25% - 1px),#e6d3c4 calc(25% - 1px) 25%)}
.bar i{position:absolute;top:0;bottom:0;border-radius:6px;background:linear-gradient(90deg,#e0a11b,#c0392b)}
.bar-x{display:flex;justify-content:space-between;font-size:11px;color:var(--mute);padding:0 13px;margin-top:10px}.bar-x+.hrs{margin-top:4px}
.eq{display:flex;align-items:center;justify-content:center;gap:6px;flex-wrap:wrap;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 8px;margin:12px 0;text-align:center;font-size:13px;color:var(--mute)}
.eq figure{margin:0;display:flex;flex-direction:column;align-items:center}.eq svg{width:58px;height:58px}.eq .op{font-size:26px;font-weight:900;color:var(--brand)}
.eq figcaption b{display:block;color:var(--ink);font-size:14px}
.lad{display:grid;gap:8px;margin:12px 0}.lad div{display:flex;align-items:center;gap:8px;font-size:14px}
.lad span{flex:0 0 64px;font-weight:700;text-align:right}.lad i{display:block;height:30px;border-radius:8px;background:linear-gradient(90deg,#ffd166,#e0a11b);color:#2a1d17;font-style:normal;font-weight:800;font-size:13px;line-height:30px;padding:0 10px;white-space:nowrap;min-width:max-content}
.fixes{display:grid;gap:8px;margin:12px 0}@media(min-width:640px){.fixes{grid-template-columns:1fr 1fr}}
.fixes div{display:flex;gap:10px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;font-size:14px}
.fixes svg{flex:0 0 36px;width:36px;height:36px}.fixes b{display:block;font-size:15px}
.pcard{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px;margin:12px 0;box-shadow:0 2px 10px rgba(90,30,20,.06)}
.pcard h2{margin-top:0;display:flex;gap:10px;align-items:center}.pcard h2 svg{flex:0 0 44px;width:44px;height:44px}
.feat{display:grid;gap:10px;margin:12px 0;padding:0;list-style:none}@media(min-width:640px){.feat{grid-template-columns:1fr 1fr}}
.feat li{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px}.feat svg{flex:0 0 42px;width:42px;height:42px}
.tbl table{border-radius:12px;overflow:hidden;border:1px solid var(--line)}th{background:#a3241c;color:#fff;border-color:#a3241c}tr:nth-child(even) td{background:#fdf8f3}
details{border-radius:12px}details[open]{box-shadow:0 2px 10px rgba(90,30,20,.08)}summary{list-style:none;display:flex;justify-content:space-between;gap:8px}summary::-webkit-details-marker{display:none}summary:after{content:"+";color:var(--brand);font-size:20px;line-height:1}details[open] summary:after{content:"–"}
.tldr{border-radius:12px;box-shadow:0 2px 8px rgba(90,30,20,.05)}

.mtoc{position:sticky;top:96px;z-index:15;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:10px -16px;padding:8px 16px;background:rgba(251,247,242,.94);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}.mtoc::-webkit-scrollbar{display:none}
.mtoc a{flex:0 0 auto;white-space:nowrap;font-weight:700;padding:6px 12px;transition:background .2s,color .2s}.mtoc a.on{background:var(--brand);color:#fff;border-color:var(--brand)}
.mg h2{scroll-margin-top:170px}.mi{scroll-margin-top:170px}
.szpick{display:flex;align-items:center;gap:6px;margin:12px 0;font-size:14px;font-weight:700}.szpick button{font:inherit;min-width:44px;min-height:36px;border:1.5px solid var(--line);background:#fff;border-radius:10px;cursor:pointer;padding:4px 10px}.szpick button.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.mlist,.cakes,.hot{list-style:none;padding:0;margin:10px 0;display:grid;gap:6px}
@media(min-width:640px){.mlist{grid-template-columns:1fr 1fr}.cakes{grid-template-columns:repeat(3,1fr)}}
.mi{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px 10px;box-shadow:0 1px 6px rgba(90,30,20,.05)}
.mi>svg{flex:0 0 40px;width:40px;height:40px;background:#fbf1e8;border-radius:12px;padding:4px}.mi>div{flex:1;min-width:0}.mi b{display:block;font-size:15px;line-height:1.3;margin-bottom:4px}
.szs{display:flex;gap:6px}.sz{display:inline-flex;align-items:center;gap:5px;font-weight:800;font-size:14px;color:var(--brand);background:#fdf0e6;border-radius:8px;padding:3px 8px 3px 4px;transition:opacity .2s,transform .2s}
.sz i{font-style:normal;font-size:11px;font-weight:800;color:#fff;background:var(--brand);border-radius:5px;width:18px;height:18px;display:grid;place-items:center}
.sz.no{color:#b9aca3;background:#f4efea;font-weight:600}.sz.no i{background:#cfc4bb}
body[data-z=S] .sz:not([data-z=S]),body[data-z=M] .sz:not([data-z=M]),body[data-z=L] .sz:not([data-z=L]){opacity:.25}
body[data-z=S] .sz[data-z=S],body[data-z=M] .sz[data-z=M],body[data-z=L] .sz[data-z=L]{transform:scale(1.12)}
.dimg{object-fit:cover;border-radius:12px;background:#fff;display:block}.mi>.dimg{flex:0 0 56px;width:56px;height:56px}.cakes .dimg{width:72px;height:72px}.gcards .dimg{width:52px;height:52px}.combo .dimg{flex:0 0 52px;width:52px;height:52px}.eq .dimg{width:64px;height:64px}h2 .dimg.hi{display:inline-block;width:34px;height:34px;vertical-align:-9px;margin-right:8px;border-radius:9px}.vs .vimg{flex:0 0 auto;width:30px;height:44px;object-fit:cover;border-radius:6px}
.mi:target{outline:3px solid #e0a11b;outline-offset:2px}
.vlink{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px;text-decoration:none;color:inherit;margin:14px 0}.vlink img{width:60px;height:107px;object-fit:cover;border-radius:10px}.vlink b{color:var(--brand)}.watch video{display:block;width:100%;max-width:360px;height:auto;margin:6px auto 0;border-radius:16px;background:#000}
.cakes{grid-template-columns:1fr 1fr}.cakes li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:2px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 8px}
.cakes svg{width:42px;height:42px}.cakes b{font-size:14px;line-height:1.3}.cakes i{font-style:normal;font-weight:800;color:var(--brand)}
.mcta{display:flex;align-items:center;gap:12px;margin:18px 0;padding:12px 14px;border-radius:16px;background:linear-gradient(135deg,#fff4e0,#ffe3d6);border:1px solid #f3d2bf}
.mcta>svg{flex:0 0 48px;width:48px;height:48px}.mcta div{flex:1;font-size:13px;color:var(--mute)}.mcta b{display:block;color:var(--ink);font-size:15px}.mcta .btn{margin:0;flex:0 0 auto;padding:10px 14px;border-radius:10px}
.hot li{background:#fff;border:1px solid var(--line);border-left:4px solid var(--brand);border-radius:10px;padding:8px 12px;font-size:15px}.hot a{font-weight:700;text-decoration:none}

/* 12/2026 menu trên cùng: gọn, thanh tab gạch chân, icon tự vẽ, nút ☰ mở bảng tất cả trang */
header{background:linear-gradient(120deg,#b8261d,#8a1a14 70%,#6e140f)}
.top{padding:8px 0 4px;gap:8px}header.sc .top{padding:6px 0 2px}
.logo{font-size:16px;gap:8px;min-width:0}.logo span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.logo i{width:30px;height:30px;border-radius:9px}
.hact{display:flex;align-items:center;gap:6px;flex:0 0 auto}
.cta{display:inline-flex;align-items:center;gap:5px;padding:8px 12px;font-size:14px}.cta svg{width:20px;height:20px}
.mbtn{width:40px;height:40px;border:0;border-radius:12px;background:rgba(255,255,255,.14);display:grid;place-content:center;gap:4px;cursor:pointer;padding:0}
.mbtn i{display:block;width:18px;height:2px;border-radius:2px;background:#fff}.mbtn:active{transform:scale(.94)}
nav{gap:2px;padding:0;margin:0 -16px;padding:0 12px;mask-image:linear-gradient(90deg,#000 calc(100% - 28px),transparent);-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 28px),transparent)}
nav a{position:relative;gap:6px;font-size:14px;font-weight:600;padding:9px 10px 11px;border-radius:0;background:none;color:rgba(255,255,255,.82)}
nav a svg{width:20px;height:20px;padding:2px;border-radius:6px;background:rgba(255,255,255,.92)}
nav a:hover{background:none;color:#fff}
nav a.on{background:none;color:#fff;box-shadow:none;font-weight:800}nav a.on:after{content:"";position:absolute;left:10px;right:10px;bottom:0;height:3px;border-radius:3px 3px 0 0;background:#ffd166}
.mnav{position:fixed;inset:0;z-index:60;background:rgba(30,10,6,.5);display:flex;align-items:flex-start;justify-content:center;padding:10px}.mnav[hidden]{display:none}
.mnav-in{width:100%;max-width:520px;background:var(--bg);border-radius:20px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.35);animation:dn .18s ease-out}
@keyframes dn{from{transform:translateY(-12px);opacity:0}}
.mnav-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;font-size:17px}.mnav-x{width:40px;height:40px;border:0;border-radius:12px;background:#f1e4da;font-size:26px;line-height:1;cursor:pointer;color:var(--ink)}
.mnav-g{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.mnav-g a{display:grid;grid-template-columns:36px 1fr;column-gap:8px;align-items:center;padding:10px;border-radius:14px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink)}
.mnav-g a.on{border:2px solid var(--brand)}.mnav-g svg{grid-row:1/3;width:36px;height:36px}.mnav-g b{font-size:14px;line-height:1.2}.mnav-g span{font-size:12px;color:var(--mute);line-height:1.3}
.mnav-cta{display:block;text-align:center;margin-top:12px;padding:12px;font-size:16px;border-radius:12px}
html.lock{overflow:hidden}
@media(min-width:760px){.mbtn{display:none}nav{mask-image:none;-webkit-mask-image:none;margin:0}}
@media(prefers-reduced-motion:reduce){.mnav-in{animation:none}}
.mtoc{top:92px}

/* 12/2026 máy tính: khung rộng, menu 1 hàng, cột mã bên phải */
.side{display:none}
@media(min-width:1024px){
.wrap{max-width:1160px;padding:0 24px}
header .wrap{display:flex;align-items:center;gap:20px}.top{display:contents}.logo{order:0;flex:0 0 auto}nav{order:1;flex:0 1 auto;margin:0 0 0 auto;padding:0;justify-content:flex-start}.hact{order:2}
nav a{padding:20px 7px;font-size:14px;gap:5px}nav a svg{width:18px;height:18px}nav a.on:after{left:7px;right:7px}header.sc nav a{padding:14px 7px}
.logo small{display:none}
main.wrap{display:block}main.two{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:40px;align-items:start}
.col{max-width:780px}main:not(.two) .col{max-width:none}
.two .vstrip,.two .vs-h{display:none}
.side{display:block;position:sticky;top:92px;margin-top:22px}
.side-in{background:#fff;border:1px solid var(--line);border-radius:20px;padding:16px;box-shadow:0 8px 28px rgba(90,30,20,.10)}
.side-h{margin:0;font-weight:800;font-size:17px}.side-s{margin:2px 0 10px;font-size:13px;color:var(--ok);font-weight:600}
.side .vs{min-width:0;margin:0 0 8px;box-shadow:none;transition:border-color .15s,transform .15s}.side .vs:hover{border-color:var(--brand);transform:translateX(2px)}
.side .vs span{flex:1}.side .vs i{font-style:normal;font-size:13px;font-weight:800;color:#fff;background:var(--brand);padding:6px 10px;border-radius:8px;white-space:nowrap}
.side-all{display:block;text-align:center;font-weight:700;font-size:14px;margin-top:6px}
h1{font-size:34px}.ph-art{width:120px;height:120px}
.hero{display:flex;align-items:center;gap:20px;flex-wrap:wrap;padding:16px 20px}.hero p{margin:0;flex:1;min-width:260px}.pick{flex:0 0 100%;margin:0;padding:0}
.tks{grid-template-columns:repeat(3,1fr);gap:16px}
.steps{grid-template-columns:repeat(3,1fr)}.gcards{grid-template-columns:repeat(4,1fr)}.mlist{grid-template-columns:1fr 1fr}.cakes{grid-template-columns:repeat(4,1fr)}
.mtoc{top:66px;margin:10px 0;padding:8px 0;border-radius:0}
footer .wrap{max-width:1160px}
footer .fl{display:block;margin-top:10px;line-height:2}footer .fl a{color:inherit;white-space:nowrap}.tw{overflow-x:auto}.ht caption{text-align:left;font-size:13px;color:var(--mute);padding:6px 0}.ht th,.ht td{padding:8px 10px;text-align:left;border-top:1px solid var(--line)}.ht td{font-variant-numeric:tabular-nums}
}
@media(min-width:1024px) and (max-width:1199px){nav a svg{display:none}}
.gcards a{display:grid;grid-template-columns:40px 1fr;column-gap:8px;align-items:center;text-align:left;padding:8px 10px;gap:0 8px}.gcards a svg,.gcards a .dimg{grid-row:1/4;width:40px;height:40px}.gcards b{font-size:14px;line-height:1.25}.gcards span{font-size:12px}.gcards i{font-size:13px}
"""
# 11/12/2026: giống site cũ. Máy tính: bấm "Lấy mã" hiện mã QR (mã nằm trong Zalo mini app, chỉ mở trên điện thoại).
# Điện thoại: chuyển thẳng sang link lấy mã như cũ.
# Khối "Lần tới lấy mã nhanh hơn": chỉ hiện trên điện thoại khi khách đã bấm lấy mã rồi quay lại trang.
# Đóng thì 7 ngày không hiện. Trình duyệt trong Zalo/Facebook không thêm được vào màn hình chính nên bỏ qua.
# Có link nhóm Zalo thì điền "zalo_group" trong SITE để hiện thêm nút. Sự kiện GA4 trùng tên với 2ly.vn.
QUAY_LAI = ("""<div id="ql" class="ql" role="region" aria-labelledby="qlT" hidden><button type="button" class="ql-x" aria-label="Đóng">×</button>
<p id="qlT" class="ql-t">Lần tới lấy mã nhanh hơn</p>
<p>%s</p>
<p id="qlI" hidden>Bấm nút <b>Chia sẻ</b> của trình duyệt, chọn <b>Thêm vào MH chính</b>.</p><p id="qlO" hidden>Mở menu <b>⋮</b> của trình duyệt, chọn <b>Thêm vào màn hình chính</b>.</p>
<div class="ql-a"><button type="button" class="btn" id="qlB" hidden>Thêm vào màn hình chính</button>%s</div></div>
<style>.ql{position:fixed;left:12px;right:12px;bottom:calc(84px + env(safe-area-inset-bottom));z-index:25;max-width:480px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;box-shadow:0 12px 34px rgba(60,20,10,.24)}.ql[hidden],.ql [hidden]{display:none}
.ql p{margin:0 0 6px;font-size:14px;line-height:1.5}.ql .ql-t{font-size:16px;font-weight:800;color:var(--brand);padding-right:36px}.ql-x{position:absolute;top:0;right:2px;width:44px;height:44px;border:0;background:none;font-size:26px;line-height:1;color:#666;cursor:pointer}
.ql-a{display:flex;flex-wrap:wrap;gap:8px}.ql-a .btn{margin:4px 0 0;padding:11px 16px;font-size:15px;border:0;cursor:pointer;font-family:inherit}</style>
<script>(function(){var U=navigator.userAgent,b=document.getElementById("ql"),K="vhn_ql_dong",F="vhn_da_lay",bip=null,ios=/iPhone|iPad|iPod/i.test(U);
if(!/Android|iPhone|iPad|iPod/i.test(U)||/FBAN|FBAV|FB_IAB|Zalo|Instagram|TikTok|musical_ly|Bytedance|; wv\\)|Line\\//i.test(U)||matchMedia("(display-mode: standalone)").matches||navigator.standalone===true)return;
function ga(n,p){if(typeof gtag==="function")gtag("event",n,Object.assign({page_path:location.pathname},p||{}))}
function $(i){return document.getElementById(i)}
function nghi(){try{return Date.now()-(+localStorage.getItem(K)||0)<6048e5}catch(e){return false}}
function dong(){b.hidden=true;try{localStorage.setItem(K,Date.now())}catch(e){}}
function ve(){$("qlB").hidden=!bip;$("qlI").hidden=!!bip||!ios;$("qlO").hidden=!!bip||ios}
function hien(){var t=0;try{t=+sessionStorage.getItem(F)||0}catch(e){}if(!t||document.visibilityState!=="visible"||Date.now()-t<1500)return;
try{sessionStorage.removeItem(F)}catch(e){}if(nghi()||!b.hidden)return;ve();b.hidden=false;ga("pwa_prompt_shown",{source:"after_code",kind:bip?"android":ios?"ios":"other"})}
addEventListener("beforeinstallprompt",function(e){e.preventDefault();bip=e;ve()});
addEventListener("appinstalled",function(){dong();ga("pwa_installed")});
document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("a[href*=shorten],a[href*=isclix]"))try{sessionStorage.setItem(F,Date.now())}catch(x){}},true);
document.addEventListener("visibilitychange",hien);addEventListener("pageshow",hien);
b.addEventListener("click",function(e){if(e.target.closest(".ql-x")){dong();ga("pwa_prompt_dismissed")}else if(e.target.closest(".ql-z"))ga("join_group",{placement:"quay_lai"})});
$("qlB").addEventListener("click",function(){if(!bip)return;var p=bip;bip=null;p.prompt();p.userChoice.then(function(c){ga("pwa_prompt_choice",{outcome:c.outcome});dong()})})})();</script>""".replace("\\\\", "\\")
            .replace("%s", f"Mã hiện tại ghi hạn {D['expires'][:5]}. Mã tháng {NEXT_M} thường có trong những ngày đầu tháng, trang cập nhật mỗi sáng.", 1)
            .replace("%s", f'<a class="btn ql-z" href="{S["zalo_group"]}" target="_blank" rel="noopener">Vào nhóm Zalo nhận mã</a>' if S.get("zalo_group") else "", 1))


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
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href*=shorten],a[href*=isclix]");
if(!a||a.hasAttribute("data-direct")||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();
var u=a.href,src=a.dataset.src||"";d.href=u;c.innerHTML="";m.hidden=false;
load(function(){c.innerHTML="";new QRCode(c,{text:u,width:220,height:220,correctLevel:QRCode.CorrectLevel.M})});
if(typeof gtag==="function")gtag("event","voucher_qr_shown",{placement:src,page_path:location.pathname})})})();</script>"""


NAV_ART = {"": "i-tk", "ma-giam-gia-highlands-coffee/": "i-bill", "highlands-mua-1-tang-1/": "i-gift", "khuyen-mai-highlands/": "i-card",
           "menu-highlands-coffee/": "d-pd", "gio-mo-cua-highlands/": "i-clock", "ban-do-highlands/": "i-store", "gioi-thieu/": "i-shield"}
NAV_SUB = {"": "Tình trạng mã" if HET else "Mã còn dùng được", "ma-giam-gia-highlands-coffee/": "Theo mức hóa đơn", "highlands-mua-1-tang-1/": "Tháng này có không",
           "khuyen-mai-highlands/": "Thẻ ngân hàng, ví", "menu-highlands-coffee/": "Giá từng món S/M/L", "gio-mo-cua-highlands/": "Mở, đóng cửa mấy giờ", "ban-do-highlands/": "Quán gần bạn",
           "gioi-thieu/": "Cách kiểm tra mã"}
# Logo R2 (Long chốt 14/12/2026): hạt cà phê nâu thành dấu %, mặt trời vàng mọc trên cao nguyên.
# Tự vẽ, không dùng logo/chữ của Highlands Coffee. PNG/ICO trong src/static (tạo bằng tools/xuat-logo.js).
LOGO_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><clipPath id="lgc"><rect width="512" height="512" rx="112"/></clipPath></defs><g clip-path="url(#lgc)"><rect width="512" height="512" fill="#A8232B"/><g stroke="#F2B544" stroke-width="16" stroke-linecap="round"><path d="M256 50V28M140 96l-18-18M372 96l18-18M110 196H84M402 196h26"/></g><circle cx="256" cy="190" r="112" fill="#F2B544"/><g transform="rotate(28 256 190)"><ellipse cx="256" cy="190" rx="66" ry="86" fill="#6B3A1F"/><path d="M256 116V264" stroke="#FFF1DA" stroke-width="18" stroke-linecap="round"/><circle cx="226" cy="158" r="16" fill="#FFF1DA"/><circle cx="286" cy="222" r="16" fill="#FFF1DA"/></g><path d="M-10 470 180 262l78 92 56-62 210 178Z" fill="#FFF1DA" opacity=".55"/><path d="M-10 520V420l150-80 120 90 90-50 172 70v70Z" fill="#FFF1DA"/></g></svg>'
LOGO_HD = LOGO_SVG.replace('<svg ', '<svg aria-hidden="true" width="28" height="28" ', 1)

PAGES = [  # slug, nav label, icon
    ("", "Hôm nay", "🎟️"),
    ("ma-giam-gia-highlands-coffee/", "Mã giảm giá", "💸"),
    ("highlands-mua-1-tang-1/", "Mua 1 tặng 1", "🎁"),
    ("khuyen-mai-highlands/", "Ưu đãi thẻ", "💳"),
    ("menu-highlands-coffee/", "Menu & giá", "☕"),
    ("gio-mo-cua-highlands/", "Giờ mở cửa", "🕖"),
    ("ban-do-highlands/", "Bản đồ quán", "📍"),
    ("gioi-thieu/", "Giới thiệu", "ℹ️"),
]


# 14/12: chân trang link tới mọi trang (trang video, UUDAI trước chỉ có 1 link nội bộ).
FOOT_LINKS = " · ".join(f'<a href="/{u}">{t}</a>' for u, t in [
    ("", "Voucher hôm nay"), ("ma-giam-gia-highlands-coffee/", "Mã giảm giá Highlands"), ("highlands-mua-1-tang-1/", "Mua 1 tặng 1"),
    ("khuyen-mai-highlands/", "Khuyến mãi thẻ"), ("menu-highlands-coffee/", "Menu Highlands"), ("gio-mo-cua-highlands/", "Giờ mở cửa Highlands"), ("ban-do-highlands/", "Bản đồ quán Highlands"),
    ("uudai3-uudai4-highlands/", "UUDAI3, UUDAI4"), ("video-cach-lay-ma-highlands/", "Video cách lấy mã"), ("gioi-thieu/", "Giới thiệu")])


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs):
    return "<h2>Câu hỏi thường gặp</h2>" + "".join(
        f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faqs)


SLOGAN = '<p class="slo">Khoan trả tiền, xem mã đã!</p>'  # câu dùng trong video Facebook/TikTok, chỉ hiện ở trang chủ


def thong_bao():
    """Thông báo ngày lễ đầu trang (data.json: thong_bao = {chu, het_ms}). Trình duyệt tự ẩn khi qua giờ het_ms."""
    t = D.get("thong_bao")
    if not t:
        return ""
    # Hết lễ (hôm nay từ 00:00 giờ VN đã qua het_ms) thì không ghi khung vào HTML nữa.
    dd, mm, yy = (int(x) for x in D["today"].split("/"))
    if int(datetime.datetime(yy, mm, dd, tzinfo=datetime.timezone(datetime.timedelta(hours=7))).timestamp() * 1000) >= int(t["het_ms"]):
        return ""
    return (f'<div id="nghi-le" class="nle" role="note" hidden><div class="wrap">{t["chu"]}</div></div>'
            f'<script>if(Date.now()<{int(t["het_ms"])})document.getElementById("nghi-le").hidden=false</script>')


def page(slug, title, desc, h1, body, faqs=None, crumb=None, stick=False, ans="", extra=None, art=None, top=""):
    url = S["domain"] + "/" + slug
    graph = [
        {"@type": "Organization", "@id": S["domain"] + "/#org", "name": S["name"], "url": S["domain"] + "/",
         "logo": S["domain"] + "/icon-512.png", "sameAs": [S["fb_page"]]},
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
    preload = ""  # 12/2026: thẻ mã là SVG nội tuyến, không còn ảnh cần preload
    robots = "index,follow,max-image-preview:large" if S["allow_index"] else "noindex,nofollow"
    nav = "".join(f'<a href="/{s}"{" class=on aria-current=page" if s == slug else ""}>{use(NAV_ART.get(s, "i-tk"))}{E(l)}</a>' for s, l, ic in PAGES)
    drawer = ('<div id="mnav" class="mnav" hidden><div class="mnav-in" role="dialog" aria-modal="true" aria-label="Tất cả trang">'
              '<div class="mnav-h"><b>Voucher Highlands</b><button type="button" class="mnav-x" aria-label="Đóng menu">×</button></div><div class="mnav-g">'
              + "".join(f'<a href="/{s}"{" class=on aria-current=page" if s == slug else ""}>{use(NAV_ART.get(s, "i-tk"))}<b>{E(l)}</b><span>{E(NAV_SUB.get(s, ""))}</span></a>' for s, l, ic in PAGES)
              + f'</div><a class="btn mnav-cta" href="/#ma" data-src="menu-drawer">🎟️ {f"Xem {len(D['vouchers'])} mã, {CHO}" if HET else f"Xem {len(D['vouchers'])} mã dùng được hôm nay"}</a></div></div>')
    ga = ""
    if S["ga4"]:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={S["ga4"]}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{S["ga4"]}");'
              'document.addEventListener("click",function(e){var a=e.target.closest("a[href*=shorten],a[href*=isclix]");if(a)gtag("event","click_voucher",{placement:a.dataset.src||"",page_path:location.pathname,device:(!/Android|iPhone|iPad|iPod|Mobile|Zalo|FBAN|FBAV|Instagram/i.test(navigator.userAgent)&&!(navigator.maxTouchPoints>1))?"desktop":"mobile",transport_type:"beacon"})});</script>')
    doc = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="{S["name"]}">
<meta property="og:image" content="{S["domain"]}/img/voucher-highlands-hom-nay-og.jpg"><meta name="twitter:card" content="summary_large_image">
{preload}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.json"><meta name="apple-mobile-web-app-title" content="Voucher HL"><meta name="theme-color" content="#a3241c">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>{AFF_JS}{ga}
</head><body{" class=has-sticky" if stick else ""}>{SPRITE}<header id="hd"><div class="wrap"><div class="top"><a class="logo" href="/"><i>{LOGO_HD}</i><span>Voucher Highlands<small>{f"Chờ hạn mới tháng {NEXT_M}" if HET else "Mã còn dùng được hôm nay"}</small></span></a><span class="hact"><a class="cta" href="/#ma" data-src="top-cta">{use("i-tk")}Lấy mã</a><button type="button" class="mbtn" aria-label="Mở menu" aria-controls="mnav" aria-expanded="false"><i></i><i></i><i></i></button></span></div><nav aria-label="Menu chính">{nav}</nav></div></header>{thong_bao()}{drawer}
<script>(function(){{var h=document.getElementById("hd"),t=0;function f(){{h.classList.toggle("sc",scrollY>24)}}addEventListener("scroll",function(){{if(!t){{t=1;requestAnimationFrame(function(){{f();t=0}})}}}},{{passive:true}});f();var a=h.querySelector("nav a.on");if(a&&a.scrollIntoView)a.parentNode.scrollLeft=a.offsetLeft-16;
var m=document.getElementById("mnav"),b=h.querySelector(".mbtn");function sh(o){{m.hidden=!o;b.setAttribute("aria-expanded",o);document.documentElement.classList.toggle("lock",o);if(o)m.querySelector(".mnav-x").focus()}}
b.addEventListener("click",function(){{sh(m.hidden)}});m.addEventListener("click",function(e){{if(e.target===m||e.target.closest(".mnav-x"))sh(false)}});
document.addEventListener("keydown",function(e){{if(e.key==="Escape"&&!m.hidden)sh(false)}})}})();</script>
<main class="wrap{' two' if slug else ''}"><div class="col"><div class="ph"><div>{"" if slug else SLOGAN}<h1>{E(h1)}</h1><p class="upd">Cập nhật {D["today"]}</p></div>{use(art, "ph-art") if art else ""}</div>{top}{('<p class="tldr ans">' + ans + "</p>") if ans else ""}{body}{faq_html(faqs) if faqs else ""}</div>{side(slug.strip("/") or "home") if slug else ""}</main>{sticky(slug or "home") if stick else ""}
<footer><div class="wrap">Trang tổng hợp độc lập, không thuộc Highlands Coffee. Mã lấy miễn phí trong Zalo mini app Highlands; một số nút là liên kết tiếp thị.
Theo dõi bài mỗi sáng trên <a href="{S["fb_page"]}" rel="me">Facebook</a>. Cập nhật {D["checked"]}.
<p class="fl">{FOOT_LINKS}</p></div></footer>{QR}{QUAY_LAI}</body></html>"""
    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
    open(os.path.join(OUT, slug, "index.html"), "w", encoding="utf-8").write(chua_fix(doc))
    return url


def live_promos():
    return [p for p in D.get("promos", []) if p["start"] <= _T <= p["end"]]


def offers_list():
    items = []
    for i, v in enumerate(D["vouchers"], 1):
        o = {"@type": "Offer", "name": v["title"], "description": v.get("cond", "") + ". " + v.get("note", ""),
             "priceCurrency": "VND", "validThrough": D["expires_iso"] + "T23:59:59+07:00", **({"validFrom": D["starts_iso"] + "T00:00:00+07:00"} if D.get("starts_iso") else {}), "url": S["domain"] + "/#ma",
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


def save_txt(v):
    if v["id"] == "20pt":
        return "Tiết kiệm 20%"
    if v["off"] and v["min"]:
        return f"Tiết kiệm ~{round(v['off'] * 100 / v['min'])}%"
    return "Miễn phí 1 ly"


def _slug(t):
    import unicodedata
    t = unicodedata.normalize("NFD", t.replace("Đ", "D").replace("đ", "d"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


MON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "mon")


def dish(name, fallback, cls="", size=160):
    # 14/12 (Long): ảnh món thật từ highlandscoffee.com.vn (src/img/mon/<slug>.webp). Món chưa có ảnh thì dùng hình tự vẽ.
    f = _slug(name) + ".webp"
    if os.path.exists(os.path.join(MON_DIR, f)):
        c = f' class="dimg {cls}"' if cls else ' class="dimg"'
        return f'<img{c} src="/img/mon/{f}" width="{size}" height="{size}" loading="lazy" decoding="async" alt="{E(name)} Highlands Coffee">'
    return use(fallback, cls)


def small(src):
    # 14/12: ảnh mã hiển thị 88px (dải mã 30px) nhưng file gốc 400x600 → dùng bản -nho (176x264) nếu có.
    s2 = src.replace(".webp", "-nho.webp")
    return s2 if os.path.exists(os.path.join(HERE, s2.lstrip("/"))) else src


def photo(v, href, eager):
    # 13/12 (Long): ảnh khuyến mãi thật của từng mã (ảnh Highlands, ghi nguồn), bấm ảnh cũng lấy mã.
    if not v.get("img"):
        return ""
    lz = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="tk-p"><a href="{href}" data-src="{v["id"]}-anh" rel="nofollow sponsored">'
            f'<img src="{small(v["img"])}" width="176" height="264" {lz} decoding="async" alt="Ảnh khuyến mãi Highlands: {E(v["title"])}"></a>'
            f'<figcaption>Ảnh: Highlands Coffee</figcaption></figure>')


def dk(v):
    # Mã hay bị quầy từ chối: ghi thẳng điều kiện để khách dùng được (đơn AccessTrade chỉ được duyệt khi mã đã dùng).
    return f'<p class="dk"><b>Để quầy nhận mã:</b> {E(v["dk"])} Dùng tại quầy, hết ngày {D["expires"][:5]}, không dùng ngày Lễ, Tết.</p>' if v.get("dk") else ""


def cards(page_id, eager=2):
    # 12/2026: thẻ mã dạng vé, 1 cột trên điện thoại, hình đồ uống tự vẽ (không dùng ảnh có logo Highlands).
    out = []
    for i, v in enumerate(D["vouchers"]):
        best = '<span class="rib">🔥 Lời nhất</span>' if v.get("best") else ""
        href = aff(v['id'], page_id)
        big = v["badge"].lstrip("-")
        lab = "Giảm" if v["badge"].startswith("-") else "Ưu đãi"
        out.append(f"""<article class="tk{' best' if v.get('best') else ''}" id="v-{v['id']}" data-min="{v['min']}">
<a class="tk-l" href="{href}" data-src="{v['id']}-img" rel="nofollow sponsored" aria-label="Lấy mã {E(v['short'])} {E(v['cond'])}">{use(voucher_art(v))}<small>{lab}</small><span class="v">{E(big)}</span></a>
<div class="tk-r">{photo(v, href, i < eager)}{best}<h3>{E(v['short'])} <span>{E(v['cond'])}</span></h3>
<p class="full">{E(v['title'])}</p><p class="note">{E(v['note'])}</p>{dk(v)}
<p class="meta"><span class="sv">{save_txt(v)}</span> <span class="ok">✓ Kiểm {v.get('checked', D['checked'])[:5]}</span> <span class="left" data-exp="{D['expires_iso']}" data-hsd="{D['expires'][:5]}"{f' data-from="{D["starts_iso"]}" data-tu="{TU}"' if CHUA else ""}>{f"Áp dụng từ {TU}, " if CHUA else ""}HSD {D['expires'][:5]}{", " + CHO if HET else ""}</span></p>
<a class="btn" data-src="{v['id']}" href="{href}" rel="nofollow sponsored">Lấy mã ngay <span aria-hidden="true">→</span></a></div></article>""")
    js = ("<script>(function(){var n=new Date();document.querySelectorAll('.left[data-exp]').forEach(function(e){"
          "if(e.dataset.from&&n<new Date(e.dataset.from+'T00:00:00+07:00')){e.textContent='Áp dụng từ '+e.dataset.tu+', HSD '+e.dataset.hsd;return}"
          "var x=new Date(e.dataset.exp+'T23:59:59+07:00')-n,d=x<0?-1:Math.ceil(x/864e5);"
          "if(d<0)e.textContent='HSD '+e.dataset.hsd+', đang chờ cập nhật hạn mới';"
          "else if(d<=3){e.textContent='⏰ Còn '+(d||'<1')+' ngày';e.classList.add('hot')}"
          "else e.textContent='Còn '+d+' ngày'})})();</script>")
    return '<div class="tks">' + "".join(out) + "</div>" + js


def vthumb(v):
    # Ảnh nhỏ = ảnh khuyến mãi thật của chính mã đó (mỗi mã một ảnh), chưa có ảnh thì dùng hình tự vẽ.
    if v.get("img"):
        return f'<img class="vimg" src="{small(v["img"])}" width="72" height="108" loading="lazy" decoding="async" alt="">'
    return use(voucher_art(v))


def side(page_id):
    # Máy tính: cột phải dính theo khi cuộn, luôn có danh sách mã để lấy ngay.
    items = "".join(
        f'<a class="vs" href="{aff(v["id"], page_id)}" data-src="{v["id"]}-side" rel="nofollow sponsored">{vthumb(v)}'
        f'<span><b>{E(v["short"])}</b><small>{E(v["cond"])}</small></span><i>Lấy mã</i></a>' for v in D["vouchers"])
    return (f'<aside class="side" aria-label="Mã Highlands"><div class="side-in"><p class="side-h">🎟️ {len(D["vouchers"])} mã {f"tháng {OLD_M}" if HET else "dùng được hôm nay"}</p>'
            f'<p class="side-s">Hạn {D["expires"]}{", " + CHO if HET else ""} · kiểm {D["checked"][:5]}</p>{items}<a class="side-all" href="/#ma">Xem chi tiết từng mã →</a></div></aside>')


def vstrip(page_id, title="Mã dùng được hôm nay", first=()):
    # Dải mã nhỏ cuộn ngang cho các trang nội dung: bấm là lấy mã ngay, không phải quay về trang chủ.
    # first: id mã đưa lên đầu (vd. mã hợp 1–2 người).
    if HET:
        title = f"Mã tháng {OLD_M}, {CHO}"
    vs = sorted(D["vouchers"], key=lambda v: first.index(v["id"]) if v["id"] in first else len(first))
    items = "".join(
        f'<a class="vs" href="{aff(v["id"], page_id)}" data-src="{v["id"]}-strip" rel="nofollow sponsored">{vthumb(v)}'
        f'<span><b>{E(v["short"])}</b><small>{E(v["cond"])}</small></span></a>' for v in vs)
    return (f'<div class="vs-h"><span>🎟️ {E(title)}</span><a href="/#ma">Xem tất cả</a></div>'
            f'<div class="vstrip" aria-label="Mã giảm giá đang có">{items}</div>')


def sticky(page_id):
    v = next((x for x in D["vouchers"] if x.get("best")), D["vouchers"][0])
    tu = min(x["min"] for x in D["vouchers"] if x["min"])  # câu trung tính: số mã + ngưỡng hóa đơn thấp nhất
    return (f'<div class="sticky"><div><b>{len(D["vouchers"])} mã</b>, đơn từ {tu // 1000}K<small>Miễn phí qua Zalo</small></div>'
            f'<a class="btn" data-src="sticky" href="{aff(v["id"], page_id)}" rel="nofollow sponsored">Lấy mã →</a></div>')


HOURS = [("Mặt phố (64% số quán)", "7:00 – 23:00", 7, 23), ("Mở sớm (vd. phố đi bộ Nguyễn Huệ)", "6:00 hoặc 6:30 – 22:00/23:00", 6.5, 23),
         ("Trong TTTM (Vincom, AEON, Lotte…)", "7:00 hoặc 8:00 – 22:00", 8, 22), ("Trong tòa văn phòng", "7:00 – 22:00", 7, 22),
         ("Phục vụ giờ hành chính", "7:00 – 18:00, có nơi nghỉ Chủ nhật", 7, 18),
         ("Sân bay Tân Sơn Nhất", "3 điểm mở 24/24", 0, 24)]

# 15/12/2026: đếm trên danh sách đầy đủ 1222 quán của trang hệ thống cửa hàng highlandscoffee.com.vn (999 quán ghi giờ rõ).
# Cột: vùng, số quán, mở 7:00, đóng 23:00, đóng 22:00. Đếm lại khi sửa (xem tools/dem-gio-cua-hang.md).
HOURS_STAT = {"checked": "15/12/2026", "listed": 1222, "n": 999, "open7": 882, "open_early": 56, "c23": 712, "c22": 206, "c_early": 62,
              "rows": [("Cả nước", 999, 882, 712, 206), ("TP.HCM", 322, 288, 217, 82), ("Hà Nội", 196, 182, 161, 16),
                       ("Tỉnh, thành khác", 481, 412, 334, 108), ("Trong TTTM", 97, 65, 39, 58)]}


def pct(a, b):
    return f"{round(a * 100 / b)}%"


def hours_table():
    H = HOURS_STAT
    tr = "".join(f"<tr><th scope=row>{E(r)}</th><td>{n}</td><td>{pct(o, n)}</td><td>{pct(c3, n)}</td><td>{pct(c2, n)}</td></tr>" for r, n, o, c3, c2 in H["rows"])
    return (f'<div class="tw"><table class="ht"><caption>Giờ mở, đóng cửa của {H["n"]} quán Highlands, kiểm {H["checked"]}</caption>'
            f'<thead><tr><th scope=col>Khu vực</th><th scope=col>Số quán</th><th scope=col>Mở 7:00</th><th scope=col>Đóng 23:00</th><th scope=col>Đóng 22:00</th></tr></thead>'
            f'<tbody>{tr}</tbody></table></div>')


def hours_bars():
    li = "".join(f'<li><div class="lb">{E(n)}<span>{E(t)}</span></div><div class="bar"><i style="left:{a*100/24:.1f}%;width:{(b-a)*100/24:.1f}%"></i></div></li>'
                 for n, t, a, b in HOURS)
    return f'<div class="bar-x" aria-hidden="true"><span>0h</span><span>6h</span><span>12h</span><span>18h</span><span>24h</span></div><ul class="hrs">{li}</ul>'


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
    have = {v["id"] for v in D["vouchers"]}
    b11 = [v for v in D["vouchers"] if v["id"].startswith("1t1")]  # mã Mua 1 tặng 1 của tháng, có thể trống
    t11 = f", {len(b11)} mã Mua 1 tặng 1" if b11 else ""
    picks = "".join(f'<button type="button" data-p="{i}">{t}</button>' for i, t in
                    (("1t1", "Mua 1 ly"), ("30k", "2 người"), ("40k", "3 người"), ("65k", "4 người"), ("20pt", "Nhóm 6+"), ("2t1", "Mua 3 ly")) if i in have)
    # hom_nay: câu "hôm nay có N mã" dùng ở các trang nội dung
    hom_nay = (f"Có <b>{n} mã</b> tháng {OLD_M}, {HSD_CU}." if HET else f"Hôm nay có <b>{n} mã</b> còn dùng được đến {D['expires']}.")
    ld = [] if HET else [offers_list()]
    ans_home = f"Hôm nay {dd} có {n} mã Highlands Coffee còn dùng được đến {D['expires']}: {money_codes()}{t11}, 1 mã Mua 2 tặng 1 và 1 mã giảm 20% cho đơn từ 500K (14h–17h). Mã lấy miễn phí trong Zalo mini app Highlands, dùng tại quầy, mỗi hóa đơn 1 mã."
    mon = {m[0]: m for g in (D["menu"].values() if isinstance(D["menu"], dict) else D["menu"]) for m in (g["items"] if isinstance(g, dict) else g)}
    gia = (f"{'Đang chờ mã tháng ' + NEXT_M + '. ' if HET else ''}Giá món: Phin Sữa Đá từ {mon['Phin Sữa Đá'][1]}K, Trà Thạch Đào L {mon['Trà Thạch Đào'][3]}K, "
           f"Freeze Trà Xanh L {mon['Freeze Trà Xanh'][3]}K. <a href=\"/menu-highlands-coffee/\">Xem giá đủ món</a>")
    hero = f"""<div class="hero" id="ma"><span class="stamp">{f"{n} mã tháng {OLD_M}, {HSD_CU}" if HET else f'✓ Hôm nay <span id="dd">{dd}</span>: {n} mã còn dùng được'}</span><script>(function(){{var d=new Date(),e=document.getElementById("dd");if(!e)return;if(d<=new Date("{D['expires_iso']}T23:59:59+07:00"))e.textContent=("0"+d.getDate()).slice(-2)+"/"+("0"+(d.getMonth()+1)).slice(-2);else e.parentNode.textContent="{n} mã tháng {OLD_M}, {HSD_CU}"}})();</script>
<p class="lead">Bấm <b>Lấy mã ngay</b>, Zalo mở ra, nhận mã và đưa nhân viên quét tại quầy. Miễn phí, mỗi hóa đơn 1 mã.</p>
{('<div class="pick" role="group" aria-label="Chọn mã theo số người"><b>Đi mấy người?</b>' + picks + '</div>') if picks else ''}
<p class="gia">{gia}</p></div>
<script>(function(){{var g=document.querySelector(".pick");if(!g)return;g.addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;
g.querySelectorAll("button").forEach(function(x){{x.classList.toggle("on",x===b)}});var c=document.getElementById("v-"+b.dataset.p);if(!c)return;
document.querySelectorAll(".tk.hl").forEach(function(x){{x.classList.remove("hl")}});c.scrollIntoView({{behavior:"smooth",block:"center"}});void c.offsetWidth;c.classList.add("hl");
if(typeof gtag==="function")gtag("event","voucher_pick",{{pick:b.dataset.p}})}})}})();</script>"""
    if HET:
        ans_home = f"Trang đang ghi {n} mã Highlands Coffee tháng {OLD_M} ({HSD_CU}): {money_codes()}{t11}, 1 mã Mua 2 tặng 1 và 1 mã giảm 20% cho đơn từ 500K (14h–17h). Bấm Lấy mã để xem mã đang có trong Zalo mini app Highlands, dùng tại quầy, mỗi hóa đơn 1 mã."
    body = f"""{hero}
{cards('home')}
<p class="tldr ans">{ans_home}</p>
<h2>Voucher Highland là gì, lấy ở đâu?</h2>
<p>Voucher Highland (nhiều người gõ thiếu chữ s) là mã giảm giá của Highlands Coffee, dạng mã quét trên điện thoại. Có loại giảm thẳng vào hóa đơn khi đủ mức tối thiểu, có loại mua nước được tặng thêm ly. Bạn lấy mã miễn phí trong Zalo mini app Highlands, không phải mua lại của ai. Đến quán, gọi món xong thì đưa mã cho nhân viên quét rồi mới trả tiền. Mỗi hóa đơn dùng 1 mã, đi đông có thể tách hóa đơn. Mã không dùng ở quán trong sân bay và khi đặt ShopeeFood, GrabFood.</p>
<h2>Đi mấy người thì dùng mã nào</h2><div class="tbl"><table><tr><th>Số người</th><th>Gọi gì</th><th>Tổng</th><th>Mã hợp nhất</th><th>Còn trả</th></tr>
<tr><td>2</td><td>2 Freeze L (69K)</td><td>138K</td><td>-30K</td><td>108K</td></tr>
<tr><td>3</td><td>3 Trà L (65K)</td><td>195K</td><td>-40K</td><td>155K</td></tr>
<tr><td>3</td><td>3 Freeze L</td><td>207K</td><td>-50K</td><td>157K</td></tr>
<tr><td>4</td><td>4 Trà L</td><td>260K</td><td>-65K</td><td>195K</td></tr></table></div>
<p>Giá từng món xem ở <a href="/menu-highlands-coffee/">menu Highland Coffee kèm giá</a>. Trả bằng thẻ ngân hàng thì xem thêm <a href="/khuyen-mai-highlands/">ưu đãi thẻ đang chạy</a>.</p>
<h2>3 bước lấy và dùng mã</h2><ol class="steps"><li>{use("i-phone")}<span>Bấm "Lấy mã ngay", mini app Highlands trong Zalo mở ra, chọn mã và bấm nhận.</span></li>
<li>{use("i-scan")}<span>Ra quầy gọi món trước, sau đó đưa mã cho nhân viên quét rồi mới trả tiền.</span></li>
<li>{use("i-star")}<span>Có app HighlandsĐI thì đưa thêm mã thành viên để tích điểm.</span></li></ol>
<a class="vlink" href="/video-cach-lay-ma-highlands/"><img src="/video/huong-dan-lay-ma.jpg" width="120" height="213" loading="lazy" alt="Video cách lấy mã Highlands"><span><b>Xem video 30 giây</b> cách lấy mã trong Zalo và dùng tại quầy</span></a>
<p class="src">Nguồn: Zalo mini app Highlands, đối chiếu {D['checked']}.</p>"""
    faqs = RULES + [("Voucher Highland hôm nay có những mã nào?", f"Hôm nay có {n} mã Highlands còn hạn đến {D['expires']}: {money_codes()}{t11}, Mua 2 tặng 1 và giảm 20% cho đơn từ 500K (14h–17h). Tất cả lấy miễn phí trong Zalo mini app Highlands."), ("Bao giờ có mã tháng mới?", "Mã tháng mới thường lên đầu tháng. Trang này cập nhật ngay khi có.")]
    if HET:
        faqs = RULES + [("Voucher Highland hôm nay có những mã nào?", ans_home), ("Bao giờ có mã tháng mới?", "Mã tháng mới thường lên đầu tháng. Trang này cập nhật ngay khi có.")]
    urls.append(page("", f"Voucher Highland {dd}: {n} Mã Highlands Coffee, Chờ Hạn Tháng {NEXT_M}",
                     f"Voucher Highland hôm nay {dd}: {n} mã giảm 30K–65K, {'Mua 1 tặng 1, ' if b11 else ''}Mua 2 tặng 1 của tháng {OLD_M}, {HSD_CU}. Ghi rõ ngưỡng và ngày kiểm tra.",
                     f"Voucher Highlands: {n} mã, {CHO}", body, faqs, None, True) if HET else
                page("", f"Voucher Highland Hôm Nay {dd}: {n} Mã Highlands Coffee Còn Dùng",
                     f"Voucher Highland hôm nay {dd}: mã Highlands giảm 30K–65K theo hóa đơn, {'Mua 1 tặng 1, ' if b11 else ''}Mua 2 tặng 1, giảm 20% đơn 500K. Ghi rõ ngưỡng, hạn dùng và ngày kiểm tra.",
                     f"Voucher Highlands hôm nay: {n} mã còn dùng được", body, faqs, None, True, "", ld))
    # 2. Mã giảm giá
    mx = max(v["min"] for v in D["vouchers"]) or 1
    ladder = '<div class="lad" aria-hidden="true">' + "".join(
        f'<div><span>{v["min"]//1000}K</span><i style="width:{max(30, round(v["min"]*100/mx))}%">{E(v["badge"])} · {save_txt(v)}</i></div>'
        for v in sorted(D["vouchers"], key=lambda x: x["min"]) if v["min"]) + "</div>"
    han = D["expires"][:5] + (" (chờ hạn mới)" if HET else "")
    rows = "".join(f"<tr><td>{v['min']//1000}K</td><td>{v['off']//1000}K</td><td>~{round(v['off']*100/v['min'])}%</td><td>{han}</td></tr>"
                   for v in D["vouchers"] if v["off"])
    body = f"""<span class="stamp">Bảng mã tháng {month} · kiểm tra {D['checked']}</span>
<div class="tldr">Mã giảm giá Highlands Coffee xếp theo <b>mức hóa đơn</b>, để biết gọi thêm gì cho đủ ngưỡng và vì sao mã đôi khi bị quầy từ chối.</div>
<h2>Bảng mã theo hóa đơn{f" (tháng {OLD_M}, {CHO})" if HET else ""}</h2>{ladder}<div class="tbl"><table><tr><th>Hóa đơn từ</th><th>Giảm</th><th>Tương đương</th><th>Hạn</th></tr>{rows}
<tr><td>500K (14h–17h)</td><td>20%</td><td>20%</td><td>{han}</td></tr></table></div>
<p>Ngoài ra có mã <a href="/highlands-mua-1-tang-1/">Highland {'mua 1 tặng 1, ' if b11 else ''}mua 2 tặng 1</a>. Trả bằng thẻ ngân hàng thì xem thêm <a href="/khuyen-mai-highlands/">khuyến mãi Highlands theo thẻ</a>.</p>
<h2>Thiếu vài nghìn cho đủ ngưỡng thì gọi thêm gì</h2>
<p>Món rẻ nhất để bù là Bánh Mì Que Chấm Sữa 14K, Bánh Mì Que Pate 19K, hoặc nâng 1 ly lên cỡ lớn hơn (thường thêm 4–10K). Ví dụ 2 Trà cỡ M (110K) + 1 Bánh Chuối 29K = 139K, đủ dùng mã -30K.</p>
<h2>Lấy mã rồi mà quầy báo không dùng được</h2><div class="tbl"><table><tr><th>Nguyên nhân</th><th>Cách xử lý</th></tr>
<tr><td>Hóa đơn chưa đủ ngưỡng</td><td>Gọi thêm món nhỏ cho đủ</td></tr>
<tr><td>Cửa hàng sân bay, khu du lịch</td><td>Mã không áp dụng, giữ lại dùng ở cửa hàng khác</td></tr>
<tr><td>Có món mới theo mùa trong đơn</td><td>Tách món mới ra hóa đơn riêng</td></tr>
<tr><td>Đặt qua ShopeeFood, GrabFood</td><td>Mã Zalo chỉ dùng tại quầy</td></tr>
<tr><td>Muốn dùng 2 mã 1 hóa đơn</td><td>Tách thành 2 hóa đơn</td></tr>
<tr><td>Mã 20% đưa ngoài khung 14h–17h, hoặc đơn dưới 500K</td><td>Gọi món và quét mã trong khung 14h–17h, gom đủ 500K trước khi giảm</td></tr>
<tr><td>Mã Mua 2 tặng 1 nhưng gọi cỡ S, M hoặc món ngoài nhóm Trà, Freeze, MatchaĐI</td><td>Gọi đủ 2 ly cỡ L đúng nhóm món trong 1 hóa đơn</td></tr>
<tr><td>Mã dành cho khách mới nhưng bạn là khách cũ</td><td>Dùng mã khác, ví dụ Mua 1 tặng 1 PhinĐI</td></tr>
<tr><td>Dùng vào ngày Lễ, Tết</td><td>Dùng mã vào ngày thường, trước hạn</td></tr>
<tr><td>Mã hết hạn</td><td>Mã tháng thường hết vào ngày cuối tháng</td></tr></table></div>
<h2>{f"Mã tháng {OLD_M}" if HET else "Mã đang có"}</h2>{cards('ma-giam-gia')}
<p>Tìm mã UUDAI3, UUDAI4? Xem <a href="/uudai3-uudai4-highlands/">UUDAI3, UUDAI4 Highlands còn dùng được không</a>.</p>
<p class="src">Nguồn: Zalo mini app Highlands, đối chiếu {D['checked']}. Giá món theo order.highlandscoffee.com.vn, kiểm {D['menu_checked']}.</p>"""
    urls.append(page("ma-giam-gia-highlands-coffee/", f"Mã Giảm Giá Highland Coffee {NEXT_M}: Bảng Mã, Chờ Hạn Mới" if HET else f"Mã Giảm Giá Highland Coffee {month} – Bảng Mã Theo Hóa Đơn",
                     f"Mã giảm giá Highlands Coffee tháng {OLD_M} theo mức hóa đơn, {HSD_CU}. Cách gom món cho đủ ngưỡng và lý do mã bị từ chối." if HET else f"Bảng mã giảm giá Highlands Coffee tháng {month} theo mức hóa đơn 135K–500K, cách gom món cho đủ ngưỡng và lý do mã bị từ chối.",
                     f"Mã giảm giá Highland Coffee: mã tháng {OLD_M}, {CHO}" if HET else f"Mã giảm giá Highland Coffee tháng {month}", body, RULES + [("Mã giảm giá Highlands lấy ở đâu?", "Trong Zalo mini app Highlands, miễn phí. Không cần mua mã của ai."), ("Mã Highland nào lời nhất?", (f"Theo mã tháng {OLD_M} ({HSD_CU}): t" if HET else "T") + "ính theo phần trăm thì mã giảm 65K cho hóa đơn từ 249K lời nhất, khoảng 26%. Đi 1–2 người thì mã giảm 30K cho đơn từ 135K dễ dùng hơn."), ("Có mã Highlands cho ShopeeFood, GrabFood không?", "Mã Zalo không dùng khi đặt giao hàng. Đặt qua ứng dụng thì dùng mã của chính ứng dụng đó.")], "Mã giảm giá", True, art="i-tk", top=vstrip("ma-giam-gia"), ans=
                     f"Mã giảm giá Highlands Coffee tháng {OLD_M} ({HSD_CU}): {money_codes()}, cộng mã giảm 20% cho đơn từ 500K trong khung 14h–17h. Mỗi hóa đơn 1 mã, chỉ dùng tại quầy." if HET else f"Tháng {month} Highlands Coffee có các mã giảm tiền theo hóa đơn: {money_codes()}, cộng mã giảm 20% cho đơn từ 500K trong khung 14h–17h. Ngưỡng tính trên tổng tiền trước giảm, mỗi hóa đơn 1 mã, hạn {D['expires']}, chỉ dùng tại quầy, không dùng ở sân bay hay khi đặt ShopeeFood, GrabFood.",
                     extra=ld))
    # 3. Mua 1 tặng 1
    if b11:
        st11 = f"Mua 1 tặng 1 đang có ({len(b11)} mã) · Mua 2 tặng 1 đang có"
        sec11 = f'<h2>Mua 1 tặng 1 tháng {month}</h2>' + "".join(
            f'<h3>{"Dành cho khách mới" if v["id"] == "1t1moi" else "Ai cũng dùng được"}</h3><ul><li>{E(v["title"])}</li><li>{E(v["note"])}</li>'
            f'<li>Hạn {D["expires"]}, dùng tại quầy, 1 mã mỗi hóa đơn, không dùng ngày Lễ, Tết</li></ul>'
            f'<p><a class="btn" data-src="{v["id"]}" href="{aff(v["id"], "mua-1-tang-1")}" rel="nofollow sponsored">Lấy mã {"khách mới" if v["id"] == "1t1moi" else "Mua 1 tặng 1"}</a></p>' for v in b11)
        qa11 = f"Có. Tháng {month} có {len(b11)} mã Mua 1 tặng 1 trong Zalo mini app Highlands, hạn {D['expires']}."
        cell11 = "Có: " + "; ".join(E(v["title"]) for v in b11)
        ans11 = (f"Có. Tháng {month} Highlands có {len(b11)} mã Mua 1 tặng 1: " + "; ".join(v["title"][0].lower() + v["title"][1:] for v in b11)
                 + f". Ngoài ra có mã Mua 2 tặng 1 cho Trà, Freeze, MatchaĐI cỡ L. Mã miễn phí trong Zalo mini app Highlands, hạn {D['expires']}, dùng tại quầy, mỗi hóa đơn 1 mã.")
        src11 = f" Điều kiện mã Mua 1 tặng 1: đọc bảng chương trình tháng {month} ngày {b11[0].get('checked', D['checked'])}, chưa thử tại quầy."
    else:
        st11, sec11, cell11, src11 = "Mua 2 tặng 1 đang có · Mua 1 tặng 1 chưa có đợt mới", "", "Chưa có", ""
        qa11 = f"Tháng {month} chưa thấy mã Mua 1 tặng 1 trong Zalo."
        ans11 = f"Tháng {month} Highlands chưa có mã Mua 1 tặng 1. Đang có mã Mua 2 tặng 1: mua 2 ly Trà, Freeze hoặc MatchaĐI cỡ L, tặng 1 ly PhinĐi, Phin Đen Đá hoặc Bạc Xỉu cỡ S. Mã miễn phí trong Zalo mini app Highlands, hạn {D['expires']}, dùng tại quầy, mỗi hóa đơn 1 mã."
    if HET:
        st11 = f"mã tháng {OLD_M}, {HSD_CU}"
        sec11 = sec11.replace(f"Hạn {D['expires']}", HSD_CU[0].upper() + HSD_CU[1:])
        qa11 = f"Tháng {OLD_M} có {len(b11)} mã Mua 1 tặng 1 ({HSD_CU})." if b11 else f"Tháng {OLD_M} chưa thấy mã Mua 1 tặng 1, {CHO}."
        ans11 = f"Mã Mua 1 tặng 1 và Mua 2 tặng 1 tháng {OLD_M} của Highlands ghi {HSD_CU}. Bên dưới là điều kiện từng mã; bấm Lấy mã để xem mã đang có trong Zalo mini app Highlands."
    btn21 = f"""<a class="btn" data-src="2t1" href="{aff('2t1', 'mua-1-tang-1')}" rel="nofollow sponsored">Lấy mã Mua 2 tặng 1</a>"""
    body = f"""<span class="stamp">Tình trạng {dd}: {st11}</span>
{sec11}
<h2>Mua 2 tặng 1 tháng {month}</h2>
<div class="eq" aria-hidden="true"><figure>{dish("Trà Thạch Đào", "d-tra")}<figcaption><b>Ly L</b>Trà/Freeze/MatchaĐI</figcaption></figure><span class="op">+</span><figure>{dish("Freeze Trà Xanh", "d-mt")}<figcaption><b>Ly L</b>Trà/Freeze/MatchaĐI</figcaption></figure><span class="op">=</span><figure>{dish("Phin Đen Đá", "d-phin")}<figcaption><b>Tặng ly S</b>cà phê</figcaption></figure></div><ul><li>Mua 2 ly Trà, Freeze hoặc MatchaĐI cỡ L</li><li>Tặng 1 ly PhinĐi, Phin Đen Đá hoặc Bạc Xỉu cỡ S</li><li>Hạn {D['expires']}{", " + CHO if HET else ""}, dùng tại quầy, 1 mã mỗi hóa đơn</li></ul>
<p>Mẹo: đi 3 người thì 2 người gọi trà hoặc Freeze cỡ L, người thứ ba nhận ly cà phê tặng. Ví dụ 2 Trà Thạch Đào L (130K) là có thêm 1 Phin Đen Đá S (29K).</p>
{btn21}
<h2>Highlands có mua 1 tặng 1 không?</h2><p>{qa11} Các bài cũ trên mạng ghi "thứ 3, thứ 5" hay "thứ 3, thứ 6", nhưng Highlands không công bố lịch cố định nào.</p>
<p>Muốn biết ngay khi có đợt mới, theo dõi trang Facebook "Voucher Highlands Hôm Nay", bài cập nhật mỗi sáng.</p>
<h2>Ghi lại theo tháng</h2><div class="tbl"><table><tr><th>Tháng</th><th>Mua 1 tặng 1</th><th>Mua 2 tặng 1</th></tr><tr><td>{month}</td><td>{cell11}</td><td>Có (Trà/Freeze/MatchaĐI L → cà phê S)</td></tr></table></div>
<p class="src">Nguồn: Zalo mini app Highlands, đối chiếu {D['checked']}.{src11}</p>"""
    urls.append(page("highlands-mua-1-tang-1/", f"Highland Mua 1 Tặng 1, Mua 2 Tặng 1 Tháng {NEXT_M if HET else month} – {'Chờ Hạn Mới' if HET else 'Đang Có' if b11 else 'Có Không?'}",
                     f"Highlands mua 1 tặng 1 tháng {NEXT_M if HET else month} có không, mua 2 tặng 1 áp dụng món nào, ly tặng cỡ gì và cách biết khi có đợt mới.",
                     "Highlands mua 1 tặng 1 và mua 2 tặng 1", body,
                     [("Ly tặng có đổi size được không?", "Ly tặng là cỡ S theo điều kiện mã. Muốn lớn hơn thì hỏi quầy có cho bù tiền không."),
                      ("Mua 2 tặng 1 có dùng chung mã giảm tiền được không?", "Không, mỗi hóa đơn chỉ 1 mã.")], "Mua 1 tặng 1", False, art="i-gift", top=vstrip("mua-1-tang-1", first=("1t1", "1t1moi", "2t1")), ans=ans11))
    # 4. Menu
    def slugify(t):
        import unicodedata, re as _re
        t = unicodedata.normalize("NFD", t.replace("Đ", "D").replace("đ", "d"))
        t = "".join(c for c in t if unicodedata.category(c) != "Mn").lower()
        return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    tabs, toc, quick, sections = "", "", "", []
    for g in D["menu"]:
        gid = slugify(g["group"])
        ga = GROUP_ART.get(g['group'], 'd-hot')
        r = "".join(f"<li class='mi' id='{slugify(n)}'>{dish(n, ga)}<div><b>{E(n)}</b><span class='szs'>" + "".join(
            f"<span class='sz{'' if v else ' no'}' data-z='{z}'><i>{z}</i>{k(v)}</span>" for z, v in (("S", s), ("M", m), ("L", l))) + "</span></div></li>"
            for n, s, m, l in g["items"])
        tabs += f"<section class='mg' aria-labelledby='{gid}'><h2 id='{gid}'>{dish(GROUP_PIC.get(g['group'], ''), ga, 'hi')}{E(g['group'])} Highlands</h2><ul class='mlist'>{r}</ul></section>"
        toc += f'<a href="#{gid}">{E(g["group"])}</a>'
        ps = [x for it in g["items"] for x in it[1:] if x]
        quick += f"<a href='#{gid}'>{dish(GROUP_PIC.get(g['group'], ''), ga)}<b>{E(g['group'])}</b><span>{len(g['items'])} món</span><i>{min(ps)}K – {max(ps)}K</i></a>"
        sections.append({"@type": "MenuSection", "name": g["group"], "hasMenuItem": [
            {"@type": "MenuItem", "name": n, "offers": [
                {"@type": "Offer", "name": f"Cỡ {sz}", "price": v * 1000, "priceCurrency": "VND"}
                for sz, v in (("S", s), ("M", m), ("L", l)) if v]} for n, s, m, l in g["items"]]})
    cp = [c[1] for c in D["cakes"]]
    quick += f"<a href='#banh'>{dish('Tiramisu', 'd-banh')}<b>Bánh</b><span>{len(cp)} loại</span><i>{min(cp)}K – {max(cp)}K</i></a>"
    toc = ('<a href="#mon-moi">Món mới</a>' if D.get("menu_new") else "") + toc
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
    hot = "<ul class='hot'>" + "".join(f"<li><a href='#{slugify(n)}'>{E(n)}</a>: {pr(n)}.</li>" for n in hot_names) + "</ul>"
    item_faqs = [(f"{n} Highland giá bao nhiêu?", f"{n} giá {pr(n)} tại quầy (kiểm {D['menu_checked']}).") for n in hot_names[:4]]
    nitems = sum(len(g["items"]) for g in D["menu"])
    cr = "".join(f"<li>{dish(n, 'd-banh')}<b>{E(n)}</b><i>{p}K</i></li>" for n, p in D["cakes"])
    # 14/12 (Long duyệt kế hoạch bài): mục món mới, lấy từ order.highlandscoffee.com.vn
    cake_p = dict(D["cakes"])
    def from_p(n):
        return f"{cake_p[n]}K" if n in cake_p else pr(n)
    newl = [n for n in D.get("menu_new", []) if n in cake_p or n in allit]
    mon_moi = ("<h2 id=\"mon-moi\">Món mới ở Highlands tháng " + D["month"].split("/")[0] + "</h2><ul class='hot'>" +
               "".join(f"<li><a href='#{'banh' if n in cake_p else slugify(n)}'>{E(n)}</a>: {from_p(n)}.</li>" for n in newl) +
               f"</ul><p>Đây là các món đang bán trên trang đặt hàng chính thức của Highlands mà menu tháng trước chưa có, kiểm {D['menu_checked']}. Món nào chỉ ghi một giá là trang đặt hàng chỉ bán một cỡ.</p>") if newl else ""
    body = f"""<span class="stamp">Giá kiểm {D['menu_checked']} trên order.highlandscoffee.com.vn</span>
<div class="tldr">Menu Highlands Coffee {month} (nhiều người gọi tắt là 2Land): cà phê phin rẻ nhất 29K (cỡ S), PhinĐI 45–55K, trà 45–65K, Freeze 55–69K, MatchaĐI 59–75K, bánh từ 14K. Giá tại quầy, có thể chênh nhẹ ở sân bay và khu du lịch.</div>
<div class="toc mtoc" role="navigation" aria-label="Mục lục menu">{toc}</div>
{mon_moi}<h2 id="tom-tat">Thực đơn Highlands theo nhóm món</h2><div class="gcards">{quick}</div>
<p>Bảng dưới có {nitems} đồ uống và {len(cp)} loại bánh. Mỗi đồ uống ghi giá cỡ S, M, L; dấu – là cỡ đó không bán. Ảnh món: Highlands Coffee (highlandscoffee.com.vn). Cỡ lớn hơn thường đắt thêm 4K – 10K.</p>
<div class="szpick" role="group" aria-label="Xem giá theo cỡ ly"><span>Xem giá cỡ:</span><button type="button" class="on" data-z="">Tất cả</button><button type="button" data-z="S">S</button><button type="button" data-z="M">M</button><button type="button" data-z="L">L</button></div>
{tabs}<section class="mg" aria-labelledby="banh"><h2 id="banh">{dish("Croissant", "d-banh", "hi")}Bánh Highlands giá bao nhiêu</h2><ul class="cakes">{cr}</ul></section>
<div class="mcta">{use("i-tk")}<div><b>{"Gọi đủ 135K là giảm 30K"}</b><span>{f"Mã tháng {OLD_M}, {HSD_CU}." if HET else "Lấy mã miễn phí qua Zalo trước khi ra quầy."}</span></div><a class="btn" href="/#ma" data-src="menu-cta">Xem mã</a></div>
<h2 id="hoi-nhieu">Giá các món hay được hỏi</h2>{hot}
<script>(function(){{var t=document.querySelector(".mtoc"),h=document.getElementById("hd");if(!t||!h)return;
function top(){{t.style.top=h.offsetHeight+"px"}}top();addEventListener("resize",top);addEventListener("scroll",function(){{top()}},{{passive:true}});
var ls=[].slice.call(t.querySelectorAll("a")),ss=ls.map(function(a){{return document.querySelector(a.getAttribute("href"))}});
if("IntersectionObserver" in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var i=ss.indexOf(e.target);ls.forEach(function(a,j){{a.classList.toggle("on",i===j)}});var a=ls[i];if(a)t.scrollTo({{left:a.offsetLeft-16,behavior:"smooth"}})}}}})}},{{rootMargin:"-45% 0px -50% 0px"}});ss.forEach(function(x){{x&&io.observe(x)}})}}
var p=document.querySelector(".szpick");p&&p.addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;p.querySelectorAll("button").forEach(function(x){{x.classList.toggle("on",x===b)}});document.body.dataset.z=b.dataset.z}})}})();</script>
<h2 id="goi-gi-cho-re">Gọi gì cho rẻ</h2><div class="combo"><div>{dish("Phin Sữa Đá", "d-phin")}<span>Rẻ nhất: Phin Sữa Đá, Phin Đen Đá, Bạc Xỉu cỡ S, đều 29K.</span></div><div>{dish("Bánh Mì Que Pate", "d-banh")}<span>Ăn sáng nhanh: Phin Sữa Đá S + Bánh Mì Que Pate = 48K.</span></div><div>{use("i-people")}<span>Đi nhóm: gom đủ 135K / 169K / 199K / 249K rồi dùng <a href="/ma-giam-gia-highlands-coffee/">mã giảm theo hóa đơn</a>. Xem <a href="/">{"tình trạng mã hôm nay" if HET else "mã còn dùng được hôm nay"}</a>.</span></div><div>{use("i-gift")}<span>Mua 2 ly Trà, Freeze hoặc MatchaĐI cỡ L: xem <a href="/highlands-mua-1-tang-1/">mã Mua 2 tặng 1</a> trước khi gọi.</span></div></div>
<p>Đi muộn thì xem <a href="/gio-mo-cua-highlands/">giờ đóng cửa Highlands</a> trước.</p>
<p>Mua cà phê về nhà: xem <a href="/ca-phe-lon-highlands/">giá cà phê lon, cà phê gói Highlands</a>.</p>
<p class="src">Nguồn giá: order.highlandscoffee.com.vn, kiểm {D['menu_checked']}.</p>"""
    urls.append(page("menu-highlands-coffee/", f"Menu Highland Coffee {month} – Bảng Giá Highlands Từng Món S/M/L",
                     f"Menu Highlands {month}: giá từng món cỡ S, M, L (cà phê từ 29K, trà, Freeze, MatchaĐI, bánh từ 14K), kèm cách gom món dùng mã giảm giá.",
                     "Menu Highland Coffee và bảng giá Highlands mới nhất", body,
                     [("Bánh Highlands giá bao nhiêu?", f"Bánh ở Highlands từ {min(cp)}K đến {max(cp)}K: " + ", ".join(f"{n} {p}K" for n, p in D["cakes"][:4]) + f"; bánh kem từ {max(cp)}K (kiểm {D['menu_checked']})."),
                      ("2Land là gì?", "2Land là cách gọi tắt Highlands Coffee của giới trẻ (đọc gần giống \"Highland\"). Menu 2Land chính là menu Highlands ở trang này."),
                      ("Món rẻ nhất ở Highlands là gì?", "Đồ uống: Phin Sữa Đá, Phin Đen Đá, Bạc Xỉu cỡ S 29K. Đồ ăn: Bánh Mì Que Chấm Sữa 14K."),
                      ("Món đắt nhất là gì?", "MatchaĐI Dừa Mây cỡ L 75K."),
                      ("Cà phê sữa Highlands giá bao nhiêu?", "Phin Sữa Đá 29K cỡ S, 39K cỡ M, 45K cỡ L. Bạc Xỉu Đá cùng giá."),
                      ("Trà Highlands giá bao nhiêu?", "Trà Thạch Đào, Trà Thanh Đào, Trà Thạch Vải, Trà Sen Vàng, Trà Xanh Đậu Đỏ đều 45K cỡ S, 55K cỡ M, 65K cỡ L. Trà Sen Vàng Cốm Non chỉ có cỡ M 55K và L 65K."),
                      ("Highlands có những cỡ ly nào?", "Đa số đồ uống có 3 cỡ S, M, L. Một số món chỉ bán cỡ M hoặc M và L, bảng ghi dấu – ở cỡ không bán."),
                      *item_faqs,
                      ("Menu Highland ở sân bay có khác không?", "Cửa hàng sân bay và khu du lịch có thể bán giá cao hơn bảng này và không nhận mã giảm giá Zalo."),
                      ("Dùng mã giảm giá cho món nào trong menu?", "Mã giảm theo tổng hóa đơn nên áp dụng cho mọi món tại quầy khi đủ ngưỡng, mỗi hóa đơn 1 mã. Mã Mua 2 tặng 1 chỉ cho nhóm món ghi trong điều kiện mã.")],
                     "Menu & giá", extra=[menu_ld], art="d-pd", top=vstrip("menu", "Đi 1–2 người, lấy mã này trước", first=("30k", "1t1", "1t1moi", "2t1"))))
    # 5. Giờ mở cửa (14/12: số liệu đếm cả nước, tiêu đề nêu "thống kê" để tăng CTR khi Google đã trả lời sẵn giờ)
    HS = HOURS_STAT
    body = """""" + f"""<span class="stamp">Đếm {HS['n']} quán trên trang cửa hàng chính thức, kiểm {HS['checked']}</span>
<div class="tldr">Highlands mở cửa lúc <b>7:00</b> ({pct(HS['open7'], HS['n'])} số quán) và đóng cửa lúc <b>23:00</b> ({pct(HS['c23'], HS['n'])}) hoặc <b>22:00</b> ({pct(HS['c22'], HS['n'])}). Quán trong trung tâm thương mại thường đóng 22:00, quán trong tòa văn phòng có thể đóng 18:00, 3 điểm ở sân bay Tân Sơn Nhất mở 24/24.</div>
{vstrip("gio-mo-cua", "Đi 1–2 người, lấy mã này trước", first=("30k", "1t1", "1t1moi", "2t1"))}
<p class="ans">{hom_nay if HET else f"Trước khi đi: hôm nay có <b>{n} mã Highlands</b> còn dùng được đến {D['expires']}."} <a href="/#ma" data-src="gio-mo-cua-box">{"Xem tình trạng mã" if HET else "Xem mã hôm nay"}</a> · <a href="/menu-highlands-coffee/">Menu và giá từng món</a></p>
""" + """<h2>Highlands mấy giờ đóng cửa?</h2><p>Quán mặt phố thường đóng lúc <b>23:00</b>. Khoảng 1/4 số quán đóng sớm hơn lúc 22:00, nhiều nhất là quán trong trung tâm thương mại và tòa văn phòng. Quán phục vụ giờ hành chính đóng 17:00 – 18:00. Đi muộn thì xem giờ của đúng quán theo cách ở dưới.</p>
<h2>Highlands mấy giờ mở cửa?</h2><p>Đa số mở lúc <b>7:00</b>. Có """ + str(HS['open_early']) + """ quán mở sớm 6:00 – 6:30, quán trong trung tâm thương mại thường mở 8:00 vì theo giờ của tòa nhà.</p>
<h2>Theo loại cửa hàng</h2>""" + hours_bars() + """
<h2>Hà Nội, TP.HCM và các tỉnh</h2>""" + hours_table() + """
<p>Hà Nội có tỷ lệ quán mở đến 23:00 cao nhất. Ở các tỉnh, khoảng 1/5 số quán đóng 22:00. Số liệu đếm trên """ + str(HS['listed']) + """ quán đang hiện trên trang hệ thống cửa hàng, bỏ qua quán không ghi giờ rõ.</p>
<h2>Cách xem giờ của đúng cửa hàng gần bạn</h2><ol><li>Mở trang hệ thống cửa hàng trên highlandscoffee.com.vn.</li><li>Chọn tỉnh và quận.</li><li>Mỗi cửa hàng ghi giờ mở và đóng cửa.</li></ol>
<p>Lưu ý: mã giảm giá Zalo không dùng ở cửa hàng sân bay, nên nếu định dùng mã thì chọn cửa hàng mặt phố. Điều kiện từng mã xem ở trang <a href="/">voucher Highland</a>.</p>
<p class="src">Nguồn: highlandscoffee.com.vn, mục hệ thống cửa hàng, đếm """ + HS['checked'] + """ (lần đối chiếu trước 14/12/2026).</p>"""
    urls.append(page("gio-mo-cua-highlands/", f"Highlands Mở Cửa 7:00, Đóng Cửa 22:00–23:00 ({HS['checked'][3:]})",
                     f"Highlands mấy giờ mở cửa, đóng cửa: đa số mở 7:00, đóng 23:00; trong Vincom, AEON đóng 22:00; sân bay Tân Sơn Nhất 24/24. Đếm {HS['n']} quán, kèm giờ ở Hà Nội, TP.HCM.",
                     "Highlands mấy giờ mở cửa, mấy giờ đóng cửa?", body,
                     [("Highlands mấy giờ đóng cửa?", f"{pct(HS['c23'], HS['n'])} số quán đóng lúc 23:00, {pct(HS['c22'], HS['n'])} đóng lúc 22:00 (nhiều nhất trong trung tâm thương mại, tòa văn phòng), quán giờ hành chính đóng 17:00 – 18:00. 3 điểm ở sân bay Tân Sơn Nhất mở 24/24."),
                      ("Highlands mở cửa từ mấy giờ?", f"{pct(HS['open7'], HS['n'])} số quán mở lúc 7:00, một số quán mở sớm 6:00 hoặc 6:30, quán trong trung tâm thương mại thường mở 8:00."),
                      ("Highlands Hà Nội mấy giờ đóng cửa?", "Đa số đóng 23:00: 161 trên 196 quán ở Hà Nội có ghi giờ (82%). 16 quán đóng 22:00, vài quán trong tòa văn phòng đóng sớm hơn."),
                      ("Highlands TP.HCM mấy giờ đóng cửa?", "217 trên 322 quán (67%) đóng 23:00, 82 quán (25%) đóng 22:00. Quán trong tòa văn phòng, bệnh viện có thể đóng 17:00 – 19:00."),
                      ("Highlands trong Vincom, AEON mấy giờ đóng cửa?", "Thường đóng 22:00 theo giờ trung tâm thương mại: 58 trên 97 quán trong TTTM. Nhiều quán mở 8:00, có nơi 10:00."),
                      ("Highlands sân bay mở đến mấy giờ?", "Ở Tân Sơn Nhất có 3 điểm mở 24/24 (ga quốc tế và 2 kiosk). Quán ở các sân bay khác đa số 7:00 – 23:00. Mã Zalo không dùng được ở sân bay."),
                      ("2Land mấy giờ đóng cửa?", "2Land là cách gọi tắt Highlands Coffee, giờ giống hệt: đa số đóng 23:00, tòa văn phòng 22:00."),
                      ("Highlands có mở 24/24 hay qua đêm không?", "Chỉ 3 điểm trong sân bay Tân Sơn Nhất. Quán ngoài sân bay đóng muộn nhất lúc 23:00."),
                      ("Chủ nhật Highlands có mở không?", "Có, đa số mở cả tuần. Một số cửa hàng trong khu văn phòng nghỉ Chủ nhật.")], "Giờ mở cửa", art="i-clock"))
    # 5b. Khuyến mãi ngân hàng, ví, chương trình có thời hạn (bot thêm vào data.json "promos")
    tday = iso(D["today"])
    live = live_promos()
    month = f"{int(_T[5:7]):02d}/{_T[:4]}" if HET else month  # hết mã thì ghi theo tháng hiện tại, không theo tháng của mã cũ
    done = [p for p in D.get("promos", []) if p["end"] < tday]
    def dm(x):
        return x[8:10] + "/" + x[5:7] + "/" + x[:4]
    secs, rows, plist = "", "", []
    for p in live:
        rows += f"<tr><td><a href='#{p['id']}'>{E(p['short'])}</a></td><td>{E(p['name'].split(': ', 1)[-1])}</td><td>{dm(p['end'])}</td></tr>"
        lis = "".join(f"<li>{E(x)}</li>" for x in p["points"])
        bud = " hoặc đến khi hết ngân sách" if p.get("or_budget") else ""
        secs += (f"<section class='pcard'><h2 id='{p['id']}'>{use('i-card')}<span>{E(p['name'])}</span></h2><p><b>Thời gian:</b> {dm(p['start'])} – {dm(p['end'])}{bud}. <b>Dành cho:</b> {E(p['who'])}</p>"
                 f"<ul>{lis}</ul><p><b>Tính thử:</b> {E(p['tip'])}</p>"
                 f"<p class='src'>Nguồn: <a href='{E(p['source'])}' rel='nofollow noopener' target='_blank'>{E(p['source_name'])}</a>, đối chiếu {p['checked']}.</p></section>")
        plist.append({"@type": "Offer", "name": p["name"], "url": S["domain"] + "/khuyen-mai-highlands/#" + p["id"],
                      "validFrom": p["start"], "validThrough": p["end"] + "T23:59:59+07:00",
                      "offeredBy": {"@type": "Organization", "name": "Highlands Coffee"}})
    if not live:
        secs = "<p>Hiện chưa có ưu đãi thẻ ngân hàng hay ví nào còn hạn mà trang xác minh được từ nguồn chính thức. " + (f"Mã Zalo tháng {OLD_M} {CHO}." if HET else "Mã giảm giá Zalo vẫn dùng bình thường.") + "</p>"
    old = "".join(f"<li>{E(p['name'])} ({dm(p['start'])} – {dm(p['end'])})</li>" for p in done[-8:])
    names_live = ", ".join(p["short"] for p in live) or "chưa có chương trình nào"
    body = f"""<span class="stamp">{len(live)} ưu đãi thẻ còn hạn · đối chiếu nguồn ngân hàng</span>
<div class="tldr">Ngoài <a href="/#ma">mã Zalo hôm nay</a>, một số ngân hàng có ưu đãi riêng khi trả tiền ở Highlands bằng thẻ. Trang này chỉ ghi chương trình có trang chính thức của ngân hàng hoặc ví, kèm hạn và điều kiện thẻ.</div>
{('<h2>Đang chạy</h2><div class="tbl"><table><tr><th>Thẻ / ví</th><th>Ưu đãi</th><th>Đến</th></tr>' + rows + '</table></div>') if live else ''}
{secs}
<h2>Dùng chung với mã Zalo được không?</h2><p>Các trang thể lệ ở trên không ghi rõ. Mã Zalo vẫn theo luật mỗi hóa đơn 1 mã. Muốn cộng cả hai, hỏi nhân viên trước khi quét mã, vì nhiều chương trình thẻ chỉ tính trên hóa đơn chưa giảm.</p>
<h2>Không có thẻ ở trên thì sao</h2><p>{hom_nay + ' <a href="/#ma">Xem tình trạng mã</a>.' if HET else 'Dùng <a href="/ma-giam-gia-highlands-coffee/">mã giảm theo hóa đơn</a> (giảm 30K–65K) hoặc <a href="/highlands-mua-1-tang-1/">Mua 2 tặng 1</a>, lấy miễn phí qua Zalo, không cần thẻ ngân hàng nào.'}</p>
{('<h2>Đã kết thúc</h2><ul>' + old + '</ul>') if old else ''}"""
    urls.append(page("khuyen-mai-highlands/", f"Khuyến Mãi Highland {month} – {'Ưu Đãi Thẻ Ngân Hàng Còn Hạn' if live else 'Ưu Đãi Thẻ Ngân Hàng'}",
                     f"Khuyến mãi Highlands Coffee tháng {month} khi trả bằng thẻ: {names_live}. Mức giảm, thẻ nào được dùng, hạn.",
                     f"Khuyến mãi Highlands tháng {month}: ưu đãi thẻ ngân hàng", body,
                     [("Highlands có giảm giá khi trả bằng thẻ ngân hàng không?", f"Có, tháng {month} đang có: {names_live}. Mỗi chương trình có điều kiện thẻ riêng, xem từng mục trên trang."),
                      ("Ưu đãi thẻ có dùng khi đặt ShopeeFood, GrabFood không?", "Các chương trình ở đây tính khi thanh toán tại quầy Highlands. Đặt qua ứng dụng giao đồ ăn thì theo khuyến mãi của ứng dụng đó."),
                      ("Làm sao biết thẻ Sacombank của mình có được không?", "Xem 6 số đầu trên thẻ, nếu nằm trong danh sách ở mục Sacombank là được.")] if live else None,
                     "Khuyến mãi", False, art="i-card", top=vstrip("khuyen-mai", "Không có thẻ? Dùng mã Zalo"), ans=
                     (f"Tháng {month} có {len(live)} ưu đãi Highlands khi trả bằng thẻ: " + "; ".join(p["name"] + " (đến " + dm(p["end"]) + ")" for p in live) + (f". {hom_nay}" if HET else ". Mã giảm giá Zalo vẫn dùng riêng, mỗi hóa đơn 1 mã.")) if live else "",
                     extra=[{"@type": "ItemList", "name": f"Ưu đãi thẻ Highlands tháng {month}", "itemListElement": [{"@type": "ListItem", "position": i, "item": o} for i, o in enumerate(plist, 1)]}] if plist else None))
    # 6. Giới thiệu
    # 29/12 (lịch bài đã duyệt 14/12): Highlands Coffee của nước nào. Số liệu có nguồn, ghi ngày.
    body = f"""<span class="stamp">Thông tin đối chiếu 29/12/2026</span>
<h2 id="tra-loi">Highlands Coffee là của Việt Nam</h2>
<p>Highlands Coffee ra đời năm 1999, do doanh nhân Việt kiều Mỹ <b>David Thái</b> sáng lập sau khi về Việt Nam năm 1995. Từ năm 2012 tập đoàn Jollibee (Philippines) góp vốn và có thời gian nắm 60%. Ngày 23/09/2026, Công ty cổ phần Quốc tế Việt Thái (VTI) của David Thái mua lại 11%, nên hiện <b>VTI giữ 51%, Jollibee 49%</b> mảng Highlands tại Việt Nam.</p>
<h2 id="moc-thoi-gian">Các mốc chính</h2><div class="tbl"><table><tr><th>Năm</th><th>Sự kiện</th></tr>
<tr><td>1995</td><td>David Thái về Việt Nam khởi nghiệp với cà phê</td></tr>
<tr><td>1999</td><td>Thương hiệu Highlands Coffee ra đời</td></tr>
<tr><td>2012</td><td>Jollibee đầu tư 25 triệu USD, nhận 49% mảng Việt Nam (lúc đó 56 cửa hàng). Cùng năm Starbucks đề nghị mua nhưng không thành</td></tr>
<tr><td>2017</td><td>Jollibee nâng sở hữu lên 60%</td></tr>
<tr><td>Cuối 2024</td><td>763 cửa hàng (theo Tiền Phong); David Thái khẳng định Highlands vẫn là doanh nghiệp Việt</td></tr>
<tr><td>03/2026</td><td>Jollibee công bố đánh giá IPO Highlands tại Việt Nam, mục tiêu xong trong quý 1/2027</td></tr>
<tr><td>Quý 2/2026</td><td>Khoảng 1.062 cửa hàng</td></tr>
<tr><td>23/09/2026</td><td>VTI mua lại 11% từ Jollibee với giá khoảng 2.300 tỷ đồng: VTI 51%, Jollibee 49%</td></tr></table></div>
<h2 id="philippines">Vậy Highlands có phải của Philippines không?</h2>
<p>Không. Jollibee là cổ đông lớn từ 2012 và từng nắm quyền chi phối (60%), nhưng thương hiệu được sáng lập và điều hành bởi người Việt. Theo VnExpress (04/2025), David Thái nói Jollibee đóng vai trò cố vấn chiến lược, không tham gia điều hành hằng ngày. Sau thương vụ tháng 9/2026, phía Việt Nam đã nắm lại đa số cổ phần.</p>
<h2 id="bao-nhieu-cua-hang">Highlands có bao nhiêu cửa hàng?</h2>
<p>Theo báo chí, Highlands có khoảng 1.062 cửa hàng vào cuối quý 2/2026, tăng từ 763 cửa hàng cuối năm 2024 (Tiền Phong, Vietnam News). Danh sách hệ thống cửa hàng trên highlandscoffee.com.vn ngày {HOURS_STAT['checked']} có {HOURS_STAT['listed']} quán. Con số thay đổi liên tục; muốn biết quán gần nhất và giờ mở cửa, xem <a href="/ban-do-highlands/">bản đồ quán Highlands</a> và <a href="/gio-mo-cua-highlands/">giờ mở cửa</a>.</p>
<p>Uống Highlands thì đừng quên mã: {f"có <b>{n} mã</b> tháng {OLD_M}, {HSD_CU}." if HET else f"hôm nay có <b>{n} mã</b> còn dùng được đến {D['expires']}."} <a href="/#ma" data-src="cua-nuoc-nao-box">{"Xem tình trạng mã" if HET else "Xem mã hôm nay"}</a> · <a href="/menu-highlands-coffee/">Menu kèm giá</a></p>
<h2 id="nguon">Nguồn</h2><ul><li>highlandscoffee.com.vn, bài "Highlands Coffee proudly born from the Viet's land since 1999" (năm 1999, David Thái về Việt Nam 1995).</li><li>Tiền Phong, 24/09/2026: "Cha đẻ người Việt chi 2.300 tỷ mua lại cổ phần Highlands Coffee".</li><li>Vietnam News: "Highlands Coffee founder spends over $88 million to buy back stake".</li><li>VnExpress International, 19/04/2025: "Highlands Coffee remains a Vietnamese brand despite foreign investment: CEO".</li><li>Manila Bulletin, 04/03/2026: kế hoạch IPO Highlands tại Việt Nam.</li><li>World Coffee Portal, 23/09/2026 (Jollibee nắm 60% từ 2017).</li></ul>
<p class="src">Trang này do Voucher Highlands Hôm Nay tổng hợp, không thuộc Highlands Coffee. Đối chiếu nguồn ngày 29/12/2026.</p>"""
    urls.append(page("highlands-coffee-cua-nuoc-nao/", "Highlands Coffee Của Nước Nào? Ai Là Chủ Sở Hữu (Cập Nhật 2026)",
                     "Highlands Coffee là thương hiệu Việt Nam do David Thái sáng lập năm 1999. Từ 23/09/2026 công ty VTI của ông giữ 51%, Jollibee (Philippines) 49%. Khoảng 1.062 cửa hàng.",
                     "Highlands Coffee của nước nào? Ai là chủ sở hữu?", body,
                     [("Highlands Coffee của nước nào?", "Của Việt Nam. Thương hiệu ra đời năm 1999, do David Thái, doanh nhân Việt kiều Mỹ, sáng lập."),
                      ("Ai là chủ của Highlands Coffee?", "Từ 23/09/2026, Công ty cổ phần Quốc tế Việt Thái (VTI) của David Thái giữ 51% mảng Highlands tại Việt Nam, tập đoàn Jollibee (Philippines) giữ 49%."),
                      ("Highlands có phải của Philippines không?", "Không. Jollibee là cổ đông lớn từ 2012, từng nắm 60%, nhưng thương hiệu do người Việt sáng lập và điều hành; từ 09/2026 phía Việt Nam nắm đa số."),
                      ("Highlands có bao nhiêu cửa hàng?", f"Báo chí ghi khoảng 1.062 cửa hàng cuối quý 2/2026 (763 cửa hàng cuối 2024). Danh sách trên highlandscoffee.com.vn ngày {HOURS_STAT['checked']} có {HOURS_STAT['listed']} quán.")],
                     "Highlands Coffee của nước nào",
                     ans="Highlands Coffee là thương hiệu Việt Nam, do David Thái sáng lập năm 1999. Tập đoàn Jollibee (Philippines) góp vốn từ 2012; từ 23/09/2026 công ty VTI của David Thái giữ 51%, Jollibee 49%."))
    # 22/12 (lịch bài đã duyệt 14/12): cà phê lon / gói Highlands, giá từ order.highlandscoffee.com.vn (data.json "dong_goi").
    DG = D.get("dong_goi")
    if DG:
        def dot(x):
            return f"{x:,.0f}".replace(",", ".")
        def vnd(k):
            return f"{dot(k * 1000)}đ" if k % 1 or k >= 1000 else f"{int(k)}K"
        def per(it, k=None, q=1):
            k = it["price"] if k is None else k
            if it.get("unit"):
                return f"{dot(k * 1000 / (it['unit'] * q))}đ/{it['unit_name']}"
            return f"{dot(k * 1000 / (it['grams'] * q) * 100)}đ/100g"
        dgi = {it["id"]: it for it in DG["items"]}
        rows = "".join(f"<tr><td>{E(it['name'])}</td><td>{E(it['kind'])}</td><td><b>{vnd(it['price'])}</b></td><td>{per(it)}</td></tr>" for it in DG["items"])
        brows = "".join(f"<tr><td>{E(it['name'])}</td>" + "".join(f"<td>{vnd(k)} ({per(it, k, q)})</td>" for q, k in it["bulk"]) + "</tr>" for it in DG["items"] if it.get("bulk"))
        lon, tt = dgi["lon"], dgi["tt-1kg"]
        lon_1 = dot(round(lon["price"] * 1000 / lon["unit"], -2))
        tt_ly = (dot(round(tt["price"] * 20, -2)), dot(round(tt["price"] * 25, -2)))
        pss = allit["Phin Sữa Đá"][0]
        body = f"""<span class="stamp">Giá kiểm {DG['checked']} trên order.highlandscoffee.com.vn</span>
<h2 id="lon">Cà phê lon Highlands giá bao nhiêu?</h2>
<p>Highlands bán cà phê sữa đóng lon theo <b>lốc 6 lon 185ml giá {vnd(lon['price'])}</b>, tức khoảng {lon_1}đ một lon. {E(lon['note'])}. Trên trang đặt hàng chính thức chỉ có một vị là cà phê sữa, không có lựa chọn mua lẻ từng lon.</p>
<h2 id="bang-gia">Bảng giá cà phê đóng gói Highlands</h2>
<div class="tbl"><table><tr><th>Sản phẩm</th><th>Loại</th><th>Giá</th><th>Quy ra</th></tr>{rows}</table></div>
<p>Moka 200g đang ghi "Liên hệ" nên không có trong bảng.</p>
<h2 id="mua-nhieu">Mua 2, mua 3 được giảm bao nhiêu?</h2>
<p>Gói hòa tan và rang xay đang có giá mua nhiều: mua 2 giảm 10%, mua 3 giảm 15% (trang đặt hàng tự tính). Lốc lon không có mức này.</p>
<div class="tbl"><table><tr><th>Sản phẩm</th><th>Mua 2</th><th>Mua 3</th></tr>{brows}</table></div>
<h2 id="chon-loai-nao">Nên chọn loại nào?</h2>
<ul class="hot"><li><b>Cần uống ngay, mang đi xa:</b> lon, khoảng {lon_1}đ/lon, không cần pha.</li><li><b>Pha nhanh ở văn phòng:</b> gói 3 trong 1, rẻ nhất khi lấy 3 hộp 50 gói ({per(dgi['3in1-50'], dgi['3in1-50']['bulk'][1][1], 3)}). {E(dgi['3in1-20']['note'])}.</li><li><b>Pha phin ở nhà:</b> rang xay Truyền Thống 1kg. Nếu mỗi ly dùng 20–25g bột (ước tính, tùy khẩu vị) thì tiền cà phê khoảng {tt_ly[0]}–{tt_ly[1]}đ/ly, so với Phin Sữa Đá cỡ S {pss}K tại quầy (chưa tính sữa, đường).</li></ul>
<h2 id="dung-ma">Có dùng mã giảm giá được không?</h2>
<p>Các mã BIGORDER trên trang đặt hàng ghi rõ <b>không áp dụng cho cà phê đóng gói</b> và bình giữ nhiệt. Mã tháng trong Zalo mini app là mã giảm theo hóa đơn tại quầy; muốn tiết kiệm khi uống tại quán thì xem <a href="/#ma" data-src="ca-phe-lon-box">{n} mã còn dùng hôm nay</a> và <a href="/menu-highlands-coffee/">menu kèm giá</a>.</p>
<h2 id="mua-o-dau">Mua ở đâu?</h2>
<p>Giá trên là giá ở trang đặt hàng chính thức order.highlandscoffee.com.vn (giao tận nơi, hotline 1900 1755). Lon và gói còn bán ở siêu thị, cửa hàng tiện lợi và sàn thương mại điện tử; giá mỗi nơi khác nhau, có thể so với bảng trên trước khi mua. Chúng tôi chưa kiểm giá ở các nơi đó.</p>
<p class="src">Nguồn: order.highlandscoffee.com.vn, mục Cà Phê Đóng Gói và CPG Sale Off, kiểm {DG['checked']}. Thành phần lon theo nhãn trên trang: cà phê cô đặc 3%, nước, đường, sữa gầy 4%, bột kem…</p>"""
        urls.append(page("ca-phe-lon-highlands/", f"Cà Phê Lon Highlands Giá Bao Nhiêu? Lon, Gói Hòa Tan, Rang Xay ({DG['checked'][3:]})",
                         f"Cà phê lon Highlands: lốc 6 lon 185ml {vnd(lon['price'])} (~{lon_1}đ/lon). Kèm giá cà phê gói 3 trong 1, rang xay Truyền Thống, Culi; mua 2 giảm 10%, mua 3 giảm 15%.",
                         "Cà phê lon Highlands giá bao nhiêu? Kèm giá cà phê gói, rang xay", body,
                         [("Cà phê lon Highlands giá bao nhiêu?", f"Lốc 6 lon 185ml giá {vnd(lon['price'])} trên trang đặt hàng chính thức, khoảng {lon_1}đ/lon (kiểm {DG['checked']})."),
                          ("Cà phê lon Highlands có mấy vị?", "Trang đặt hàng chính thức chỉ bán cà phê sữa đóng lon 185ml."),
                          ("Cà phê gói Highlands giá bao nhiêu?", f"Hòa tan 3 trong 1: hộp 20 gói {vnd(dgi['3in1-20']['price'])}, hộp 50 gói {vnd(dgi['3in1-50']['price'])}. Rang xay Truyền Thống 200g {vnd(dgi['tt-200']['price'])}, Culi 200g {vnd(dgi['culi']['price'])}."),
                          ("Mua cà phê đóng gói Highlands có dùng mã giảm giá được không?", "Mã BIGORDER trên trang đặt hàng không áp dụng cho cà phê đóng gói. Gói và rang xay có giá mua nhiều: 2 sản phẩm giảm 10%, 3 sản phẩm giảm 15%.")],
                         "Cà phê lon Highlands",
                         ans=f"Cà phê lon Highlands bán theo lốc 6 lon 185ml giá {vnd(lon['price'])}, khoảng {lon_1}đ/lon (kiểm {DG['checked']}). Gói hòa tan từ {vnd(dgi['3in1-20']['price'])}/20 gói, rang xay từ {vnd(dgi['tt-200']['price'])}/200g."))
    # 14/12 (Long): GSC báo "Video isn't on a watch page" cho video ở trang chủ → trang xem video riêng, video là nội dung chính.
    vld = {"@type": "VideoObject", "@id": S["domain"] + "/video-cach-lay-ma-highlands/#video", "name": "Cách lấy voucher Highlands miễn phí qua Zalo",
           "description": "Hướng dẫn 30 giây: chọn mã hợp hóa đơn, bấm Lấy mã ngay, nhận mã trong Zalo mini app Highlands và đưa nhân viên quét tại quầy.",
           "thumbnailUrl": [S["domain"] + "/video/huong-dan-lay-ma.jpg"], "contentUrl": S["domain"] + "/video/huong-dan-lay-ma.mp4",
           "uploadDate": "2026-11-26T08:00:00+07:00", "duration": "PT30S", "inLanguage": "vi"}
    body = f"""<figure class="watch"><video controls preload="metadata" playsinline width="1080" height="1920" poster="/video/huong-dan-lay-ma.jpg"><source src="/video/huong-dan-lay-ma.mp4" type="video/mp4"></video><figcaption>Video 30 giây · quay trên chính trang này</figcaption></figure>
<h2>Trong video có gì</h2><ol><li>Chọn mã hợp với tổng hóa đơn ({f"tháng {OLD_M}, {CHO}" if HET else "tháng này"}: {money_codes()}{t11}, Mua 2 tặng 1).</li><li>Bấm "Lấy mã ngay": Zalo mini app Highlands mở ra, bấm nhận mã. Miễn phí, không cần đăng ký thêm.</li><li>Ra quầy gọi món trước, đưa mã cho nhân viên quét rồi mới trả tiền. Mỗi hóa đơn dùng 1 mã.</li></ol>
<p>{hom_nay} <a href="/#ma" data-src="video-box">{"Xem tình trạng mã" if HET else "Xem mã hôm nay"}</a> · <a href="/ma-giam-gia-highlands-coffee/">Bảng mã theo hóa đơn</a></p>
<p class="src">Video do Voucher Highlands Hôm Nay quay ngày 26/11/2026. Mã: Zalo mini app Highlands, đối chiếu {D['checked']}.</p>"""
    urls.append(page("video-cach-lay-ma-highlands/", "Video Cách Lấy Mã Highlands Miễn Phí Qua Zalo (30 Giây)",
                     "Video 30 giây hướng dẫn lấy voucher Highlands miễn phí trong Zalo mini app và dùng mã tại quầy, mỗi hóa đơn 1 mã.",
                     "Video: cách lấy mã Highlands miễn phí qua Zalo", body,
                     [("Lấy mã Highlands có mất tiền không?", "Không. Mã lấy miễn phí trong Zalo mini app Highlands."),
                      ("Dùng mã Highlands ở đâu?", "Tại quầy cửa hàng Highlands mặt phố, không dùng ở sân bay hay khi đặt ShopeeFood, GrabFood.")],
                     "Video cách lấy mã", extra=[vld]))
    # 14/12 (Long): trang UUDAI3/UUDAI4 – 2 trang ưu đãi không thường xuyên của Highlands. Kiểm tay, ghi vào data.json "uudai".
    U = D.get("uudai", {}).get("log", [])
    if U:
        st = {"ket-thuc": "Đã kết thúc", "dang-chay": "Đang chạy"}
        last = U[-1]
        u3, u4 = st.get(last[1], last[1]), st.get(last[2], last[2])
        logr = "".join(f"<tr><td>{E(a)}</td><td>{st.get(b, b)}</td><td>{st.get(c, c)}</td></tr>" for a, b, c in reversed(U[-10:]))
        body = f"""<span class="stamp">Kiểm {last[0]}: UUDAI3 {u3.lower()} · UUDAI4 {u4.lower()}</span>
<h2>Tình trạng UUDAI3, UUDAI4 hôm nay</h2><div class="tbl"><table><tr><th>Trang</th><th>Từng là (theo trang tổng hợp)</th><th>Kiểm {last[0][:5]}</th></tr>
<tr><td>uudai3</td><td>Mua 2 ly trà cỡ lớn (hoặc 2 ly cỡ vừa cùng dòng) được tặng 1 bánh</td><td>{u3}</td></tr>
<tr><td>uudai4</td><td>Mua 3 được 4</td><td>{u4}</td></tr></table></div>
<p>Cột "từng là" theo mô tả trên trang tổng hợp roma.vn. Highlands đã gỡ thể lệ cũ nên chưa đối chiếu được với nguồn chính thức; khi có đợt mới, thể lệ ghi trên trang của Highlands mới là chuẩn.</p>
<h2>UUDAI3, UUDAI4 là gì?</h2>
<p>Đây không phải mã gõ ở quầy. "uudai3" và "uudai4" là đường dẫn của hai trang ưu đãi trên tên miền chính thức promo.highlandscoffee.com.vn. Highlands chỉ mở các trang này theo từng đợt, không định kỳ. Trong đợt, trang có nút nhận mã; nhận xong thì đưa mã cho thu ngân quét. Hết đợt, trang chuyển sang dòng "Chương trình khuyến mãi này đã kết thúc" và gợi ý đặt món qua đối tác giao hàng.</p>
<h2>Cách tự kiểm tra khi nghe tin có đợt mới</h2><ol><li>Mở promo.highlandscoffee.com.vn/uudai3 hoặc /uudai4 trên điện thoại.</li><li>Thấy dòng "đã kết thúc" là chưa có đợt mới.</li><li>Thấy nút nhận mã thì đọc kỹ thể lệ: món áp dụng, cỡ ly, ngày hết hạn.</li></ol>
<p>Cẩn thận trang giả: chỉ nhận mã trên tên miền highlandscoffee.com.vn hoặc Zalo mini app Highlands, không đưa số điện thoại hay mã OTP cho trang khác.</p>
<h2>{"Mã trong Zalo mini app" if HET else f"Trong lúc chờ: {n} mã dùng được hôm nay"}</h2>
<p>{"" if HET else f'''Các mã tháng {month} trong Zalo mini app Highlands vẫn còn hạn đến {D['expires']}, gồm cả <a href="/highlands-mua-1-tang-1/">Mua 2 tặng 1</a>. '''}Bảng theo mức hóa đơn ở trang <a href="/ma-giam-gia-highlands-coffee/">mã giảm giá Highlands</a>.</p>
{cards('uudai')}
<h2>Ghi lại các lần kiểm</h2><div class="tbl"><table><tr><th>Ngày</th><th>UUDAI3</th><th>UUDAI4</th></tr>{logr}</table></div>
<p class="src">Nguồn: promo.highlandscoffee.com.vn/uudai3 và /uudai4 (kiểm {last[0]}); mô tả đợt cũ: roma.vn; mã hiện có: Zalo mini app Highlands, đối chiếu {D['checked']}.</p>"""
        urls.append(page("uudai3-uudai4-highlands/", f"UUDAI3, UUDAI4 Highlands Là Gì? Còn Dùng Được Không ({last[0][:5]})",
                         f"uudai3, uudai4 là 2 trang ưu đãi không thường xuyên của Highlands. Kiểm {last[0]}: UUDAI3 {u3.lower()}, UUDAI4 {u4.lower()}. {CHO[0].upper() + CHO[1:] if HET else f'Kèm {n} mã còn dùng hôm nay'}.",
                         "UUDAI3, UUDAI4 Highlands là gì, còn dùng được không?", body,
                         [("UUDAI3 Highlands là gì?", f"Là trang ưu đãi promo.highlandscoffee.com.vn/uudai3 của Highlands, chỉ mở theo đợt. Kiểm {last[0]}: {u3.lower()}."),
                          ("UUDAI4 Highlands là gì?", f"Là trang ưu đãi promo.highlandscoffee.com.vn/uudai4, theo trang tổng hợp từng là ưu đãi mua 3 được 4. Kiểm {last[0]}: {u4.lower()}."),
                          ("Gõ UUDAI3 hay UUDAI4 ở quầy có được giảm không?", "Đây là tên trang ưu đãi, không phải mã nhập ở quầy. Mã chỉ có khi trang đang chạy đợt và bạn bấm nhận."),
                          ("Khi nào Highlands mở lại UUDAI3, UUDAI4?", "Highlands không công bố lịch. Trang này ghi lại tình trạng mỗi lần kiểm; trong lúc chờ có thể dùng mã tháng trong Zalo mini app.")],
                         "UUDAI3, UUDAI4 Highlands",
                         ans=f"Kiểm {last[0]}: cả hai trang UUDAI3 và UUDAI4 của Highlands đang báo đã kết thúc. " + (hom_nay if HET else f"Hôm nay vẫn có {n} mã khác trong Zalo mini app dùng được đến {D['expires']}.")))

    body = f"""<p>Voucher Highlands Hôm Nay là trang tổng hợp độc lập, không thuộc Highlands Coffee. Mỗi sáng trang mở Zalo mini app Highlands, ghi lại mã đang có, ngưỡng hóa đơn và hạn dùng. Mã qua hạn vẫn ghi đúng ngày hết hạn tới khi có mã mới thay.</p>
<h2>Cách kiểm tra</h2><ul class="feat"><li>{use("i-tk")}<span>Mã: đối chiếu trực tiếp trong Zalo mini app Highlands, ghi ngày kiểm ở mỗi mã.</span></li><li>{use("i-bill")}<span>Giá món: đối chiếu trên order.highlandscoffee.com.vn.</span></li><li>{use("i-store")}<span>Giờ mở cửa: theo trang hệ thống cửa hàng chính thức.</span></li><li>{use("i-shield")}<span>Thông tin chỉ thấy ở 1 nguồn thì ghi rõ "chưa chắc" hoặc không đăng.</span></li></ul>
<h2>Liên hệ</h2><p>Báo mã sai hoặc hết hạn qua <a href="{S['fb_page']}" rel="nofollow">trang Facebook</a>.</p>
<h2>Liên kết tiếp thị</h2><p>Một số nút "Lấy mã" là liên kết tiếp thị. Bạn không trả thêm đồng nào, mã vẫn miễn phí.</p>"""
    # 6. Bản đồ quán (15/12, src/quan.py; danh sách quán cập nhật hằng tuần theo tools/cap-nhat-quan.md)
    import quan
    QD = quan.load()
    QS = quan.summary(QD)
    quan.write_assets(OUT, QD, QS)
    nq = len(QD["stores"])
    urls.append(page(quan.SLUG, f"Bản Đồ {nq} Quán Highlands Coffee Toàn Quốc – Tìm Quán Gần Nhất",
                     f"Bản đồ {nq} quán Highlands Coffee cả nước (kiểm {QD['checked'][:5]}): tìm quán gần bạn, quanh một địa điểm, giờ mở cửa từng quán, 10 quán mới mở.",
                     "Bản đồ quán Highlands Coffee gần bạn", quan.body(QD, QS, vstrip("ban-do", "Lấy mã trước khi ra quán")),
                     [("Highlands Coffee có bao nhiêu quán?", f"Trang hệ thống cửa hàng của Highlands liệt kê {nq} quán (kiểm {QD['checked']}), nhiều nhất ở TP.HCM và Hà Nội."),
                      ("Làm sao tìm quán Highlands gần nhất?", "Bấm Quanh tôi trên bản đồ và cho phép lấy vị trí, trang hiện các quán trong bán kính bạn chọn, gần nhất lên đầu, kèm nút chỉ đường."),
                      ("Tìm quán Highlands quanh một địa điểm khác thế nào?", "Gõ tên đường, quận, trung tâm thương mại hoặc tỉnh vào ô tìm, hoặc chạm giữ một điểm trên bản đồ."),
                      ("Quán Highlands nào mới mở?", "Mục 10 quán mới mở ở trang này liệt kê quán mới nhất lên đầu, cập nhật mỗi tuần."),
                      ("Quán nào dùng được mã giảm giá Zalo?", "Đa số quán mặt phố và trong trung tâm thương mại. Quán ở sân bay không nhận mã Zalo.")],
                     "Bản đồ quán", art="i-store"))
    urls.append(page("gioi-thieu/", "Giới Thiệu – Voucher Highlands Hôm Nay", "Ai làm trang Voucher Highlands Hôm Nay, cách kiểm tra mã mỗi sáng và liên hệ.",
                     "Giới thiệu", body, None, "Giới thiệu", art="i-shield"))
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
    names = {"": f"Voucher Highlands hôm nay: {CHO}" if HET else "Voucher Highlands hôm nay: mã còn dùng được, ngưỡng hóa đơn, hạn dùng",
             "ma-giam-gia-highlands-coffee/": "Bảng mã giảm giá Highlands theo hóa đơn, cách gom món đủ ngưỡng, lý do mã bị từ chối",
             "highlands-mua-1-tang-1/": "Highlands mua 1 tặng 1 / mua 2 tặng 1: tháng này có không, món áp dụng",
             "khuyen-mai-highlands/": "Khuyến mãi Highlands khi trả bằng thẻ ngân hàng/ví: chương trình còn hạn, điều kiện thẻ",
             "menu-highlands-coffee/": "Menu Highlands Coffee kèm giá từng món cỡ S/M/L và bánh",
             "gio-mo-cua-highlands/": "Giờ mở cửa, đóng cửa Highlands theo loại cửa hàng",
             "ban-do-highlands/": "Bản đồ quán Highlands toàn quốc, tìm quán gần nhất, 10 quán mới mở",
             "uudai3-uudai4-highlands/": "UUDAI3, UUDAI4 Highlands là gì, tình trạng mỗi lần kiểm",
             "video-cach-lay-ma-highlands/": "Video 30 giây cách lấy mã Highlands qua Zalo",
             "highlands-coffee-cua-nuoc-nao/": "Highlands Coffee của nước nào, chủ sở hữu, các mốc chính, số cửa hàng",
             "ca-phe-lon-highlands/": "Giá cà phê lon, cà phê gói hòa tan, rang xay Highlands và mức giảm khi mua nhiều",
             "gioi-thieu/": "Ai làm trang, cách kiểm tra mã, liên hệ"}
    codes = "\n".join(f"- {v['title']} ({HSD_CU if HET else 'hạn ' + D['expires']})" for v in D["vouchers"])
    llms = f"""# {S['name']}

> Trang tổng hợp độc lập mã giảm giá Highlands Coffee tại Việt Nam, không thuộc Highlands Coffee. Mã lấy miễn phí trong Zalo mini app Highlands, dùng tại quầy, mỗi hóa đơn 1 mã. Cập nhật {D['today']}; mã đối chiếu {D['checked']}; giá món kiểm {D['menu_checked']}.

## {"Tình trạng mã" if HET else "Mã đang có tháng " + D['month']}
{codes}

## Trang chính
""" + "\n".join(f"- [{names[s]}]({S['domain']}/{s})" for s in names) + f"""

## Nguồn dữ liệu
- Mã: Zalo mini app Highlands (kiểm trực tiếp)
- Giá món: order.highlandscoffee.com.vn
- Giờ mở cửa: highlandscoffee.com.vn, mục hệ thống cửa hàng
"""
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(chua_fix(llms))
    open(os.path.join(OUT, "ban-dung.txt"), "w").write(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime("build %d/%m/%Y %H:%M") + "\n")
    open(os.path.join(OUT, "favicon.svg"), "w").write(LOGO_SVG)
    return urls


if __name__ == "__main__":
    for u in build():
        print(u)
