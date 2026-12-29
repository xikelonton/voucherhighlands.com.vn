"""Trang bản đồ quán Highlands (/ban-do-highlands/) + tài nguyên dùng chung cho site cũ.

Dữ liệu: src/quan/highlands-quan.json, gom từ trang hệ thống cửa hàng chính thức (cách làm: tools/cap-nhat-quan.md).
Ranh giới Việt Nam: src/quan/vn.json, từ Natural Earth 10m bản góc nhìn Việt Nam (có Hoàng Sa, Trường Sa), public domain,
nới rộng ~3 km (shapely buffer(0.03).simplify(0.004)) để quán ven biển/đảo không bị che.
Bản đồ: Leaflet 1.9.4 tự host (BSD-2), nền OpenStreetMap, phần ngoài Việt Nam bị che. Tìm địa điểm: Nominatim (OSM).
JS/CSS dùng chung 2 site: ban-do.js / ban-do.css đọc cấu hình window.HV_BD = {data, vn, ma}.
"""
import collections, datetime, json, os, re, shutil, unicodedata, html

E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = "ban-do-highlands/"


def load():
    d = json.load(open(os.path.join(HERE, "quan", "highlands-quan.json"), encoding="utf-8"))
    st = d["stores"]
    # Toạ độ "giữ chỗ": trang Highlands gán chung 1 điểm cho nhiều quán chưa có vị trí (vd 10.804867,106.642).
    cnt = collections.Counter((s[4], s[5]) for s in st)
    for s in st:
        if cnt[(s[4], s[5])] >= 5:
            s[4] = s[5] = None
    return d


def fold(t):
    t = unicodedata.normalize("NFD", t.replace("đ", "d").replace("Đ", "D"))
    return re.sub(r"[̀-ͯ]", "", t).lower()


# Tỉnh/thành theo địa chỉ ghi trên trang Highlands (tên cũ, trước sáp nhập 2025, vì địa chỉ cửa hàng vẫn ghi vậy).
PROV = [("TP.HCM", r"ho chi minh|hcm|tp\.? ?hcm|sai gon|saigon|thu duc|binh chanh|hoc mon|cu chi|nha be|hochiminh"),
        ("Hà Nội", r"ha noi|hanoi|\bhn\b|ha dong|long bien|cau giay|dong da|tay ho|gia lam|hoai duc|soc son|me linh"),
        ("Bình Dương", r"binh duong|thu dau mot|di an|thuan an"), ("Đồng Nai", r"dong nai|bien hoa|long thanh|nhon trach"),
        ("Đà Nẵng", r"da nang"), ("Hải Phòng", r"hai phong"), ("Cần Thơ", r"can tho"),
        ("Bà Rịa - Vũng Tàu", r"vung tau|ba ria|brvt"), ("Khánh Hòa", r"khanh hoa|nha trang|cam ranh"), ("Lâm Đồng", r"lam dong|da lat|bao loc|duc trong"),
        ("Quảng Ninh", r"quang ninh|ha long|cam pha|uong bi|mong cai"), ("Bắc Ninh", r"bac ninh|tu son"), ("Hải Dương", r"hai duong"),
        ("Hưng Yên", r"hung yen|van giang|van lam"), ("Thừa Thiên Huế", r"\bhue\b|thua thien"), ("Quảng Nam", r"quang nam|hoi an|tam ky"),
        ("Nghệ An", r"nghe an|\bvinh\b"), ("Thanh Hóa", r"thanh hoa|sam son"), ("Thái Nguyên", r"thai nguyen"), ("Vĩnh Phúc", r"vinh phuc|vinh yen|phuc yen"),
        ("Bắc Giang", r"bac giang"), ("Phú Thọ", r"phu tho|viet tri"), ("Nam Định", r"nam dinh"), ("Ninh Bình", r"ninh binh"), ("Thái Bình", r"thai binh"),
        ("Hà Nam", r"ha nam|phu ly"), ("Lào Cai", r"lao cai|sa pa"), ("Long An", r"long an|tan an"), ("Tây Ninh", r"tay ninh"), ("Bình Phước", r"binh phuoc|dong xoai"),
        ("Bình Thuận", r"binh thuan|phan thiet"), ("Bình Định", r"binh dinh|quy nhon"), ("Quảng Ngãi", r"quang ngai"), ("Gia Lai", r"gia lai|pleiku"),
        ("Đắk Lắk", r"dak lak|dac lac|buon ma thuot"), ("Kiên Giang", r"kien giang|rach gia|phu quoc"), ("An Giang", r"an giang|long xuyen|chau doc"),
        ("Tiền Giang", r"tien giang|my tho"), ("Vĩnh Long", r"vinh long"), ("Bến Tre", r"ben tre"), ("Đồng Tháp", r"dong thap|cao lanh|sa dec"),
        ("Cà Mau", r"ca mau"), ("Sóc Trăng", r"soc trang"), ("Bạc Liêu", r"bac lieu"), ("Trà Vinh", r"tra vinh"), ("Hậu Giang", r"hau giang|vi thanh"),
        ("Quảng Bình", r"quang binh|dong hoi"), ("Quảng Trị", r"quang tri|dong ha"), ("Hà Tĩnh", r"ha tinh"), ("Phú Yên", r"phu yen|tuy hoa"),
        ("Ninh Thuận", r"ninh thuan|phan rang"), ("Kon Tum", r"kon tum"), ("Đắk Nông", r"dak nong|gia nghia"), ("Sơn La", r"son la|mai son|moc chau"),
        ("Yên Bái", r"yen bai"), ("Hòa Bình", r"hoa binh"), ("Tuyên Quang", r"tuyen quang"), ("Lạng Sơn", r"lang son"), ("Hà Giang", r"ha giang"),
        ("Cao Bằng", r"cao bang"), ("Điện Biên", r"dien bien"), ("Lai Châu", r"lai chau"), ("Bắc Kạn", r"bac kan|bac can")]


def province(s):
    a = fold(s[2] + " | " + s[1])
    best, pos = "Khác", -1
    for name, rx in PROV:
        for m in re.finditer(rx, a):
            if m.start() > pos:  # tên tỉnh thường ở cuối địa chỉ
                best, pos = name, m.start()
    return best


def dmy(t):
    return datetime.date(int(t[6:10]), int(t[3:5]), int(t[0:2]))


def newest(stores, n=10):
    return sorted(stores, key=lambda s: (dmy(s[6]), s[0]), reverse=True)[:n]


def hours(g):
    """'7:00 – 23:00 * 7 ngày/ tuần' -> '7:00–23:00'; giữ nguyên nếu ghi kiểu khác."""
    g = (g or "").strip()
    if re.match(r"^24\b|^00:00\s*[–-]\s*24", g):
        return "Mở 24/24"
    m = re.match(r"^0?(\d{1,2}[:h]\d{2})\s*[–-]\s*0?(\d{1,2}[:h]\d{2})\s*(\*\s*7 ngày/ ?tuần|\(7 ngày.*\)|- 7 ngày/tuần)?$", g)
    return f"{m.group(1).replace('h', ':')}–{m.group(2).replace('h', ':')}" if m else g


def summary(d):
    """Số liệu dùng chung cho 2 site (site cũ đọc từ quan.json, không tự tính)."""
    st = d["stores"]
    by = collections.Counter(province(s) for s in st)
    ck = dmy(d["checked"])
    return {"n": len(st), "nmap": sum(1 for s in st if s[4] is not None),
            "new30": sum(1 for s in st if (ck - dmy(s[6])).days <= 30),
            "tinh": [[p, c] for p, c in by.most_common() if p != "Khác"],
            "moi": [[s[0], s[1], s[2], hours(s[3]), s[6], s[4] is not None] for s in newest(st)]}


def write_assets(out, d, sm):
    os.makedirs(os.path.join(out, "js"), exist_ok=True)
    for f in ("leaflet.js", "leaflet.css"):
        shutil.copy(os.path.join(HERE, "static_map", f), os.path.join(out, "js", f))
    open(os.path.join(out, "js", "ban-do.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(out, "js", "ban-do.css"), "w", encoding="utf-8").write(CSS)
    os.makedirs(os.path.join(out, SLUG), exist_ok=True)
    stores = [s[:3] + [hours(s[3])] + s[4:] for s in d["stores"]]
    json.dump({"checked": d["checked"], "tom_tat": sm, "stores": stores}, open(os.path.join(out, SLUG, "quan.json"), "w", encoding="utf-8"),
              ensure_ascii=False, separators=(",", ":"))
    shutil.copy(os.path.join(HERE, "quan", "vn.json"), os.path.join(out, SLUG, "vn.json"))


def tool_html(sm, km_label="Tìm quán gần tôi", ph="Gõ quận, đường, TTTM… vd: Quận 7"):
    """Khung công cụ (giống nhau 2 site, chữ truyền vào để site cũ dùng lời khác)."""
    tinh = dict(sm["tinh"])
    stats = "".join(f'<div><b>{v}</b><span>{E(t)}</span></div>' for v, t in [
        (sm["n"], "quán toàn quốc"), (tinh.get("TP.HCM", 0), "ở TP.HCM"), (tinh.get("Hà Nội", 0), "ở Hà Nội"), (sm["new30"], "quán mới 30 ngày")])
    return f"""<div class="bd"><div class="bd-stats">{stats}</div>
<div class="bd-box"><button type="button" class="bd-near" id="bdMe">📍 {E(km_label)}</button>
<form id="bdF" class="bd-f" role="search"><input id="bdQ" type="search" placeholder="{E(ph)}" aria-label="Tìm quán quanh địa điểm" autocomplete="off"><button type="submit" aria-label="Tìm">Tìm</button></form>
<a class="bd-gm" href="https://www.google.com/maps/search/Highlands+Coffee/" target="_blank" rel="noopener nofollow" data-src="ban-do-gmaps">Hoặc mở Google Maps tìm Highlands gần tôi ↗</a>
<div class="bd-km" role="group" aria-label="Bán kính"><span>Trong vòng</span><button type="button" data-km="1">1 km</button><button type="button" data-km="2" class="on">2 km</button><button type="button" data-km="5">5 km</button><button type="button" data-km="10">10 km</button></div></div>
<p class="bd-msg" id="bdMsg" aria-live="polite">Đang tải bản đồ…</p>
<div id="bdMap" class="bd-map" aria-label="Bản đồ quán Highlands Coffee tại Việt Nam"></div>
<ol class="bd-cards" id="bdList"></ol></div>"""


def new_html(sm, date_label="Mới"):
    li = []
    for i, ten, dc, gio, ngay, coloc in sm["moi"]:
        li.append(f'<li><div class="bd-ch"><b>{E(ten)}</b><em class="bd-new">{E(date_label)} {E(ngay[:5])}</em></div><p>{E(dc)}</p>'
                  f'<div class="bd-cf">{f"<span class=bd-h>{E(gio)}</span>" if gio else ""}'
                  + (f'<a class="bd-b2" href="#q{i}" data-q="{i}">Xem trên bản đồ</a>' if coloc else "") + "</div></li>")
    return '<ol class="bd-cards bd-newl">' + "".join(li) + "</ol>"


def prov_html(sm, n=16):
    return '<div class="bd-tinh">' + "".join(f"<span>{E(p)} <b>{c}</b></span>" for p, c in sm["tinh"][:n]) + "</div>"


def body(d, sm, vstrip_html):
    return f"""<div class="tldr">Highlands có <b>{sm['n']} quán</b> trên cả nước (kiểm {d['checked']}). Bấm <b>Tìm quán gần tôi</b> hoặc gõ một địa điểm để xem quán gần nhất, đang mở hay đóng và đường đi.</div>
{tool_html(sm)}
{vstrip_html}
<h2 id="quan-moi">10 quán Highlands mới mở</h2>
<p class="bd-sub">Mới nhất lên đầu, theo ngày quán có trên trang cửa hàng Highlands. Cập nhật mỗi tuần.</p>
{new_html(sm)}
<h2 id="so-quan">Số quán theo tỉnh, thành</h2>
{prov_html(sm)}
<p class="bd-sub">Đếm theo địa chỉ quán (tên tỉnh cũ). {sm['n'] - sm['nmap']} quán chưa có vị trí chính xác nên không hiện trên bản đồ, vẫn tìm được theo tên. Quán sân bay không nhận mã Zalo, quán khác xem mã ở trang <a href="/">voucher Highland</a>.</p>
<p class="src">Nguồn: highlandscoffee.com.vn, mục hệ thống cửa hàng, kiểm {d['checked']}. Bản đồ © OpenStreetMap, ranh giới Việt Nam theo Natural Earth.</p>
<link rel="stylesheet" href="/js/leaflet.css"><link rel="stylesheet" href="/js/ban-do.css">
<script>window.HV_BD={{data:"/ban-do-highlands/quan.json",vn:"/ban-do-highlands/vn.json",ma:"/#ma"}};</script>
<script src="/js/leaflet.js"></script><script src="/js/ban-do.js"></script>"""


CSS = r""".bd{--r:#b3261e;--ink:#2b1d14;--mute:#7a6a5a;--line:#eee2d4;--bg:#f6f0e8;margin:14px 0 22px}
.bd-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:12px}
.bd-stats div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 6px;text-align:center}
.bd-stats b{display:block;font-size:1.5em;line-height:1.1;color:var(--r)}.bd-stats span{font-size:.78em;color:var(--mute)}
.bd-box{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px;display:grid;gap:10px}
.bd-near{width:100%;background:var(--r);color:#fff;border:0;border-radius:12px;padding:14px;font:700 1.05em/1 system-ui,sans-serif;cursor:pointer}
.bd-near:hover{filter:brightness(.92)}.bd-gm{text-align:center;font-size:.9em;font-weight:600;color:#1a5fb4!important}
.bd-f{display:flex;gap:6px}.bd-f input{flex:1;min-width:0;padding:12px;border:1px solid #d8c9b8;border-radius:10px;font:inherit;font-size:16px}
.bd-f button{border:0;border-radius:10px;padding:0 16px;background:var(--ink);color:#fff;font-weight:700;cursor:pointer}
.bd-km{display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:.9em;color:var(--mute)}
.bd-km button{border:1px solid #d8c9b8;background:#fff;border-radius:99px;padding:5px 11px;font:inherit;color:var(--ink);cursor:pointer}
.bd-km button.on{background:var(--ink);border-color:var(--ink);color:#fff}
.bd-msg{margin:12px 2px 8px;font-weight:600;color:var(--ink)}.bd-msg small{display:block;font-weight:400;color:var(--mute);margin-top:2px}
.bd-map{height:min(60vh,520px);min-height:320px;border-radius:14px;overflow:hidden;background:var(--bg);border:1px solid var(--line);z-index:0}
.bd-cards{list-style:none;padding:0;margin:12px 0;display:grid;gap:8px}
.bd-cards li{display:block!important;margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.bd-cards li.top{border:2px solid var(--r)}
.bd-ch{display:flex;justify-content:space-between;gap:10px;align-items:baseline}.bd-ch b{font-size:1.05em;color:var(--ink)}
.bd-d{font-style:normal;font-weight:800;color:var(--r);white-space:nowrap}.bd-new{font-style:normal;font-size:.75em;font-weight:700;background:#fde8c8;color:#8a4b00;border-radius:99px;padding:2px 8px;white-space:nowrap}
.bd-cards p{margin:4px 0 8px;font-size:.9em;color:var(--mute);line-height:1.35}
.bd-cf{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:.88em}
.bd-h,.bd-o,.bd-c{border-radius:99px;padding:3px 9px;background:#f3ece3;color:var(--ink)}.bd-o{background:#e3f4e8;color:#1d6b35;font-weight:700}.bd-c{background:#fbe5e3;color:var(--r);font-weight:700}
.bd-b1,.bd-b2,.bd-b3{border-radius:99px;padding:4px 11px;text-decoration:none!important;font-weight:700}.bd-b1{background:var(--ink);color:#fff!important}.bd-b2{border:1px solid #d8c9b8;color:var(--ink)!important}.bd-b3{background:#fde8c8;color:#8a4b00!important}
.bd-act{display:flex;gap:6px;margin-top:8px;font-size:.88em}.bd-act a{flex:1;text-align:center;padding:8px 11px}
.bd-tinh{display:flex;flex-wrap:wrap;gap:6px}.bd-tinh span{background:#fff;border:1px solid var(--line);border-radius:99px;padding:5px 11px;font-size:.9em}.bd-tinh b{color:var(--r)}
.bd-sub{color:#7a6a5a;font-size:.92em}
.bd-lbl{background:none;border:0;box-shadow:none;color:#5b4636;font:600 11px system-ui,sans-serif;text-align:center}
.leaflet-popup-content{font:14px/1.4 system-ui,sans-serif;margin:12px 14px}.leaflet-popup-content .bd-cf{margin-top:6px}
@media(max-width:480px){.bd-stats{grid-template-columns:repeat(2,1fr)}}"""

JS = r"""(function(){var C=window.HV_BD||{},M=document.getElementById("bdMap"),msg=document.getElementById("bdMsg"),list=document.getElementById("bdList");
if(!M)return;if(!window.L){msg.textContent="Không tải được bản đồ, hãy tải lại trang.";return}
var VN=L.latLngBounds([7.3,101.8],[23.6,117.6]),KM=2;
var map=L.map(M,{preferCanvas:true,doubleClickZoom:false,minZoom:5,maxBounds:VN.pad(.05),maxBoundsViscosity:1}).setView([16.2,106.3],5);map.attributionControl.setPrefix(false);map.createPane("bdMask").style.zIndex=350;
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:19,minZoom:5,bounds:VN.pad(.3),attribution:'&copy; <a href="https://www.openstreetmap.org/copyright" rel="nofollow">OpenStreetMap</a>'}).addTo(map);
var S=[],mk={},here=null,ring=null,me=null,meAcc=null,VNP=null;
function ev(n,p){if(typeof gtag==="function")gtag("event",n,p||{})}
function fold(t){return(t||"").replace(/đ/g,"d").replace(/Đ/g,"D").normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase()}
function km(a,b,c,d){var r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2),h=x*x+Math.cos(a*r)*Math.cos(c*r)*y*y;return 12742*Math.asin(Math.sqrt(h))}
function inPoly(a,b,p){var c=false;for(var i=0,j=p.length-1;i<p.length;j=i++){var yi=p[i][0],xi=p[i][1],yj=p[j][0],xj=p[j][1];if((yi>a)!=(yj>a)&&b<(xj-xi)*(a-yi)/(yj-yi)+xi)c=!c}return c}
function inVN(a,b){if(!VN.contains([a,b]))return false;if(!VNP)return true;for(var i=0;i<VNP.length;i++)if(inPoly(a,b,VNP[i]))return true;
for(i=0;i<VNP.length;i++)for(var k=0;k<VNP[i].length;k+=3)if(km(a,b,VNP[i][k][0],VNP[i][k][1])<25)return true;return false}
function openNow(g){if(/24\/24/.test(g||""))return 1;var m=/(\d{1,2}):(\d{2})\D+(\d{1,2}):(\d{2})/.exec(g||"");if(!m)return null;
var t=new Date(Date.now()+(new Date().getTimezoneOffset()+420)*6e4),n=t.getHours()*60+t.getMinutes(),a=+m[1]*60+ +m[2],b=+m[3]*60+ +m[4];if(b<=a)b+=1440;return(n>=a&&n<b)||(n+1440>=a&&n+1440<b)?1:0}
function esc(t){return String(t||"").replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function fmt(d){return d<.995?Math.round(d*1000/10)*10+" m":d.toFixed(1).replace(".",",")+" km"}
function card(s,d){var o=openNow(s[3]),st=o===1?'<span class="bd-o">Đang mở</span>':o===0?'<span class="bd-c">Đang đóng</span>':"";
return'<div class="bd-ch"><b>'+esc(s[1])+"</b>"+(d!=null?'<em class="bd-d">'+fmt(d)+"</em>":"")+"</div><p>"+esc(s[2])+'</p><div class="bd-cf">'+st+(s[3]?'<span class="bd-h">'+esc(s[3])+"</span>":"")+'</div><div class="bd-act">'+
(s[4]!=null?'<a class="bd-b1" href="https://www.google.com/maps/dir/?api=1&destination='+s[4]+","+s[5]+'" target="_blank" rel="noopener nofollow">Chỉ đường</a>':"")+'<a class="bd-b3" href="'+esc(C.ma||"/#ma")+'" data-src="ban-do-ma">Lấy mã</a></div>'}
function show(rows,t,sub){list.innerHTML=rows.map(function(r,i){return'<li'+(i===0&&r[1]!=null?' class="top"':"")+">"+card(r[0],r[1])+"</li>"}).join("");msg.innerHTML=esc(t)+(sub?"<small>"+esc(sub)+"</small>":"")}
function setMe(lat,lon,acc){if(me){me.setLatLng([lat,lon])}else{me=L.marker([lat,lon],{draggable:true,title:"Vị trí của bạn (kéo để sửa)",icon:L.divIcon({className:"",html:'<div style="width:18px;height:18px;border-radius:50%;background:#1a73e8;border:3px solid #fff;box-shadow:0 0 0 2px #1a73e8"></div>',iconSize:[18,18],iconAnchor:[9,9]})}).addTo(map);
me.on("dragend",function(){var p=me.getLatLng();if(meAcc){map.removeLayer(meAcc);meAcc=null}ev("map_drag");around(p.lat,p.lng,"chỗ bạn chọn")})}
if(meAcc){map.removeLayer(meAcc);meAcc=null}if(acc>150)meAcc=L.circle([lat,lon],{radius:acc,color:"#1a73e8",weight:1,fillOpacity:.06,interactive:false}).addTo(map)}
function around(lat,lon,label,note){here=[lat,lon];setMe(lat,lon,0);if(ring)map.removeLayer(ring);ring=L.circle(here,{radius:KM*1000,color:"#b3261e",weight:2,fill:false,dashArray:"6 6",interactive:false}).addTo(map);
var all=S.filter(function(s){return s[4]!=null}).map(function(s){return[s,km(lat,lon,s[4],s[5])]}).sort(function(a,b){return a[1]-b[1]});
var inR=all.filter(function(r){return r[1]<=KM});map.fitBounds(ring.getBounds(),{padding:[16,16]});
if(inR.length)show(inR.slice(0,30),inR.length+" quán trong "+KM+" km quanh "+label+". Gần nhất: "+inR[0][0][1]+" ("+fmt(inR[0][1])+").",note);
else show(all.slice(0,5),"Không có quán trong "+KM+" km quanh "+label+". 5 quán gần nhất:",note)}
function focus(id){var s=S.filter(function(x){return x[0]==id})[0];if(!s||s[4]==null)return;M.scrollIntoView({behavior:"smooth",block:"center"});map.setView([s[4],s[5]],16);mk[id]&&mk[id].openPopup()}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-q]");if(a){e.preventDefault();focus(a.getAttribute("data-q"))}
var b=e.target.closest&&e.target.closest(".bd-km button");if(b){KM=+b.getAttribute("data-km");[].forEach.call(document.querySelectorAll(".bd-km button"),function(x){x.classList.toggle("on",x===b)});if(here)around(here[0],here[1],"điểm đã chọn")}});
fetch(C.vn).then(function(r){return r.json()}).then(function(P){VNP=P;
var world=[[-89,-179],[-89,179],[89,179],[89,-179]];L.polygon([world].concat(P),{pane:"bdMask",renderer:L.svg({pane:"bdMask"}),stroke:false,fillColor:"#f6f0e8",fillOpacity:1,interactive:false}).addTo(map);
L.polygon(P,{color:"#b3261e",weight:1.2,opacity:.55,fill:false,interactive:false}).addTo(map);
[["Quần đảo Hoàng Sa",16.5,112.0],["Quần đảo Trường Sa",9.6,113.6]].forEach(function(x){L.marker([x[1],x[2]],{interactive:false,icon:L.divIcon({className:"bd-lbl",html:x[0]+"<br>(Việt Nam)",iconSize:[130,30],iconAnchor:[65,-8]})}).addTo(map)})}).catch(function(){});
fetch(C.data).then(function(r){return r.json()}).then(function(d){S=d.stores;var n=0;
S.forEach(function(s){if(s[4]==null)return;n++;mk[s[0]]=L.circleMarker([s[4],s[5]],{radius:6,color:"#fff",weight:1.5,fillColor:"#b3261e",fillOpacity:.95}).addTo(map).bindPopup(function(){return card(s,here?km(here[0],here[1],s[4],s[5]):null)})});
show([],n+" quán Highlands trên bản đồ","Bấm Tìm quán gần tôi, gõ địa điểm, hoặc chạm giữ một chỗ trên bản đồ.");
var h=/^#q(\d+)$/.exec(location.hash);if(h)focus(h[1])}).catch(function(){msg.textContent="Không tải được danh sách quán, hãy tải lại trang."});
document.getElementById("bdMe").addEventListener("click",function(){if(!navigator.geolocation){msg.textContent="Trình duyệt không cho lấy vị trí. Hãy gõ địa điểm.";return}
msg.textContent="Đang lấy vị trí của bạn…";navigator.geolocation.getCurrentPosition(function(p){var a=p.coords.latitude,b=p.coords.longitude,acc=Math.round(p.coords.accuracy||0);
if(!inVN(a,b)){ev("map_locate",{result:"outside"});msg.innerHTML="Vị trí trình duyệt báo nằm ngoài Việt Nam.<small>Thường do bật VPN hoặc máy tính đoán vị trí theo mạng. Hãy tắt VPN, hoặc gõ địa chỉ của bạn.</small>";return}
if(acc>3000){ev("map_locate",{result:"coarse",accuracy:acc});here=null;if(ring){map.removeLayer(ring);ring=null}setMe(a,b,acc);map.fitBounds(L.latLng(a,b).toBounds(Math.min(acc,25000)*2),{padding:[10,10]});
var nIn=S.filter(function(s){return s[4]!=null&&km(a,b,s[4],s[5])*1000<=acc}).length;list.innerHTML="";
msg.innerHTML="Trình duyệt chỉ biết bạn ở khu vực này (sai số khoảng "+Math.round(acc/1000)+" km), có "+nIn+" quán trong vùng.<small>Máy tính không có GPS nên vị trí chỉ đoán theo mạng. Gõ địa chỉ của bạn, hoặc kéo chấm xanh / chạm giữ đúng chỗ bạn đứng để xem quán gần nhất.</small>";document.getElementById("bdQ").focus();return}
ev("map_locate",{result:"ok",accuracy:acc});around(a,b,"bạn",acc>1000?"Vị trí chỉ ước lượng, có thể lệch khoảng "+(acc>=2000?Math.round(acc/1000)+" km":acc+" m")+" (máy tính không có GPS). Kéo chấm xanh tới đúng chỗ bạn đứng.":"");setMe(a,b,acc)},
function(e){ev("map_locate",{result:e&&e.code===3?"timeout":"denied"});msg.innerHTML=e&&e.code===3?"Lấy vị trí quá lâu.<small>Thử lại, hoặc gõ địa điểm.</small>":"Chưa lấy được vị trí.<small>Hãy cho phép trình duyệt dùng vị trí, hoặc gõ địa điểm / chạm giữ trên bản đồ.</small>"},{enableHighAccuracy:true,timeout:15000,maximumAge:0})});
map.on("contextmenu dblclick",function(e){if(!inVN(e.latlng.lat,e.latlng.lng))return;ev("map_pick");around(e.latlng.lat,e.latlng.lng,"điểm đã chọn")});
document.getElementById("bdF").addEventListener("submit",function(e){e.preventDefault();var q=document.getElementById("bdQ").value.trim();if(!q)return;ev("map_search",{q:q.slice(0,60)});document.getElementById("bdQ").blur();
var fq=fold(q),w=fq.split(/\s+/).filter(Boolean),hit=S.filter(function(s){return fold(s[1]+" "+s[2]).indexOf(fq)>=0});if(!hit.length)hit=S.filter(function(s){var t=fold(s[1]+" "+s[2]);return w.every(function(x){return t.indexOf(x)>=0})});
var geo=hit.filter(function(s){return s[4]!=null});
if(hit.length&&hit.length<=40){show(hit.map(function(s){return[s,null]}),hit.length+" quán khớp “"+q+"”.");if(geo.length)map.fitBounds(geo.map(function(s){return[s[4],s[5]]}),{padding:[30,30],maxZoom:16});if(geo.length===1)mk[geo[0][0]].openPopup();return}
msg.textContent="Đang tìm “"+q+"”…";
fetch("https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=vn&accept-language=vi&q="+encodeURIComponent(q)).then(function(r){return r.json()}).then(function(a){
if(a&&a[0]&&inVN(+a[0].lat,+a[0].lon))around(+a[0].lat,+a[0].lon,"“"+q+"”");else if(hit.length)show(hit.slice(0,40).map(function(s){return[s,null]}),hit.length+" quán khớp “"+q+"”, hiện 40 quán đầu.");else msg.innerHTML="Không tìm thấy “"+esc(q)+"”.<small>Thử ghi rõ hơn, vd thêm quận hoặc tỉnh.</small>"}).catch(function(){msg.textContent="Không tìm được địa điểm lúc này. Thử gõ tên quận hoặc tên quán."})})})();"""
