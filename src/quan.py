"""Trang bản đồ quán Highlands (/ban-do-highlands/).

Dữ liệu: src/quan/highlands-quan.json, gom từ trang hệ thống cửa hàng chính thức (cách làm: tools/cap-nhat-quan.md).
Bản đồ: Leaflet 1.9.4 tự host (/js/leaflet.js, BSD-2), nền OpenStreetMap. Tìm địa điểm: Nominatim (OSM).
"""
import collections, json, os, re, shutil, unicodedata, html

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


def newest(stores, n=10):
    key = lambda s: (s[6][6:10] + s[6][3:5] + s[6][0:2], s[0])
    return sorted(stores, key=key, reverse=True)[:n]


def write_assets(out, d):
    os.makedirs(os.path.join(out, "js"), exist_ok=True)
    for f in ("leaflet.js", "leaflet.css"):
        shutil.copy(os.path.join(HERE, "static_map", f), os.path.join(out, "js", f))
    os.makedirs(os.path.join(out, SLUG), exist_ok=True)
    json.dump({"checked": d["checked"], "stores": d["stores"]}, open(os.path.join(out, SLUG, "quan.json"), "w", encoding="utf-8"),
              ensure_ascii=False, separators=(",", ":"))


def body(d, vstrip_html):
    st = d["stores"]
    n = len(st)
    nmap = sum(1 for s in st if s[4] is not None)
    by = collections.Counter(province(s) for s in st)
    top = [(p, c) for p, c in by.most_common() if p != "Khác"][:12]
    nprov = len([p for p in by if p != "Khác"])
    new10 = newest(st)
    new_html = "".join(
        f'<li><b>{E(s[1])}</b><span>{E(s[2])}</span><small>Lên trang Highlands {E(s[6])}'
        + (f' · <a href="#q{s[0]}" data-q="{s[0]}">Xem trên bản đồ</a>' if s[4] is not None else "")
        + "</small></li>" for s in new10)
    prov_rows = "".join(f"<tr><td>{E(p)}</td><td>{c}</td></tr>" for p, c in top)
    return f"""<span class="stamp">{n} quán trên trang cửa hàng chính thức, kiểm {d['checked']}</span>
<div class="tldr">Highlands Coffee có <b>{n} quán</b> ở khoảng {nprov} tỉnh, thành, nhiều nhất TP.HCM ({by['TP.HCM']}) và Hà Nội ({by['Hà Nội']}). Bấm <b>Quanh tôi</b> để xem quán gần nhất, hoặc gõ tên đường, quận, trung tâm thương mại để tìm quanh nơi đó.</div>
<div class="bd-tool" role="search"><button type="button" class="btn bd-me" id="bdMe">📍 Quanh tôi</button>
<form id="bdF" class="bd-f"><input id="bdQ" type="search" placeholder="Vd: Quận 7, Vincom Bà Triệu, Hội An" aria-label="Tìm quán quanh địa điểm" autocomplete="off"><button class="btn" type="submit">Tìm</button></form>
<label class="bd-r">Bán kính <select id="bdR"><option value="1">1 km</option><option value="2" selected>2 km</option><option value="5">5 km</option><option value="10">10 km</option></select></label></div>
<p class="bd-msg" id="bdMsg" aria-live="polite">Đang tải bản đồ {nmap} quán…</p>
<div id="bdMap" class="bd-map" aria-label="Bản đồ quán Highlands Coffee"></div>
<p class="bd-hint">Mẹo: chạm giữ (hoặc bấm đúp) một điểm trên bản đồ để tìm quán quanh điểm đó.</p>
<ol class="bd-list" id="bdList"></ol>
{vstrip_html}
<h2 id="quan-moi">10 quán Highlands mới mở gần đây</h2>
<p>Quán mới nhất lên đầu, theo ngày quán xuất hiện trên trang hệ thống cửa hàng của Highlands. Danh sách cập nhật mỗi tuần.</p>
<ol class="bd-new">{new_html}</ol>
<h2 id="so-quan">Highlands có bao nhiêu quán ở mỗi tỉnh?</h2>
<table class="bd-t"><thead><tr><th>Tỉnh, thành (theo địa chỉ quán)</th><th>Số quán</th></tr></thead><tbody>{prov_rows}</tbody></table>
<p>Đếm theo địa chỉ ghi trên trang Highlands, dùng tên tỉnh cũ như địa chỉ quán. {n - nmap} quán chưa có vị trí chính xác nên không hiện trên bản đồ, vẫn tìm được theo tên và địa chỉ.</p>
<p>Đi quán nào cũng nên <a href="/#ma">lấy mã giảm giá hôm nay</a> trước, và xem <a href="/gio-mo-cua-highlands/">giờ mở cửa Highlands</a> nếu đi muộn. Mã Zalo không dùng được ở quán sân bay.</p>
<p class="src">Nguồn: highlandscoffee.com.vn, mục hệ thống cửa hàng, kiểm {d['checked']}. Bản đồ © người đóng góp OpenStreetMap.</p>
{CSS_JS}"""


CSS_JS = r"""<link rel="stylesheet" href="/js/leaflet.css">
<style>.bd-tool{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0}.bd-f{display:flex;flex:1 1 260px;gap:6px}
.bd-f input{flex:1;min-width:0;padding:10px 12px;border:1px solid #d8c9b8;border-radius:10px;font:inherit}.bd-r select{padding:8px;border-radius:8px;border:1px solid #d8c9b8;font:inherit}
.bd-me{white-space:nowrap}.bd-map{height:62vh;min-height:340px;border-radius:14px;overflow:hidden;background:#efe7dc;z-index:0}
.bd-msg{margin:6px 0;font-size:.95em;color:#5b4636}.bd-hint{font-size:.85em;color:#7a6a5a;margin:6px 0 10px}
.bd-list{list-style:none;padding:0;margin:0 0 16px}.bd-list li{padding:10px 0;border-bottom:1px solid #eee2d4}.bd-list b{display:block}
.bd-list span,.bd-new span{display:block;font-size:.92em;color:#5b4636}.bd-list small,.bd-new small{font-size:.85em;color:#7a6a5a}
.bd-list a{margin-right:10px}.bd-open{color:#1d7a3a;font-weight:600}.bd-closed{color:#a3241c;font-weight:600}
.bd-new{padding-left:20px}.bd-new li{margin:8px 0}.bd-t{border-collapse:collapse;width:100%;max-width:520px}.bd-t td,.bd-t th{border-bottom:1px solid #eee2d4;padding:6px 8px;text-align:left}
.leaflet-popup-content{font:14px/1.4 system-ui,sans-serif}.leaflet-popup-content b{display:block}</style>
<script src="/js/leaflet.js"></script>
<script>(function(){var M=document.getElementById("bdMap"),msg=document.getElementById("bdMsg"),list=document.getElementById("bdList"),R=document.getElementById("bdR");
if(!window.L){msg.textContent="Không tải được bản đồ, hãy tải lại trang.";return}
var VN=L.latLngBounds([7.3,101.8],[23.6,117.6]);var map=L.map(M,{preferCanvas:true,zoomControl:true,doubleClickZoom:false,minZoom:5,maxBounds:VN.pad(.05),maxBoundsViscosity:1}).setView([16.2,106.3],5);function inVN(a,b){return VN.contains([a,b])}
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:19,minZoom:5,bounds:VN.pad(.3),attribution:'&copy; <a href="https://www.openstreetmap.org/copyright" rel="nofollow">OpenStreetMap</a>'}).addTo(map);
var S=[],mk={},here=null,ring=null,me=null;
function ev(n,p){if(typeof gtag==="function")gtag("event",n,p||{})}
function fold(t){return(t||"").replace(/đ/g,"d").replace(/Đ/g,"D").normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase()}
function km(a,b,c,d){var r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2),h=x*x+Math.cos(a*r)*Math.cos(c*r)*y*y;return 12742*Math.asin(Math.sqrt(h))}
function openNow(g){var m=/(\d{1,2})[:h](\d{2})\s*[–-]\s*(\d{1,2})[:h](\d{2})/.exec(g||"");if(/^24|24\/24|00:00\s*[–-]\s*24/.test(g||""))return 1;if(!m)return null;
var t=new Date(Date.now()+(new Date().getTimezoneOffset()+420)*6e4),n=t.getHours()*60+t.getMinutes(),a=+m[1]*60+ +m[2],b=+m[3]*60+ +m[4];if(b<=a)b+=1440;return(n>=a&&n<b)||(n+1440>=a&&n+1440<b)?1:0}
function dir(s){return"https://www.google.com/maps/dir/?api=1&destination="+s[4]+","+s[5]}
function card(s,d){var o=openNow(s[3]);return"<b>"+esc(s[1])+"</b><span>"+esc(s[2])+"</span><small>"+(d!=null?d.toFixed(1).replace(".",",")+" km · ":"")+(o===1?'<span class="bd-open">Đang mở</span> · ':o===0?'<span class="bd-closed">Đang đóng</span> · ':"")+esc(s[3]||"Chưa ghi giờ")+"</small><br>"+(s[4]!=null?'<a href="'+dir(s)+'" target="_blank" rel="noopener nofollow" data-src="bd-chi-duong">Chỉ đường</a><a href="#q'+s[0]+'" data-q="'+s[0]+'">Trên bản đồ</a>':"")+'<a href="/#ma" data-src="bd-ma">Lấy mã trước khi đi</a>'}
function esc(t){return String(t||"").replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function show(rows,title){list.innerHTML=rows.map(function(r){return"<li>"+card(r[0],r[1])+"</li>"}).join("");msg.textContent=title}
function around(lat,lon,label){var rad=+R.value;here=[lat,lon];if(ring)map.removeLayer(ring);if(me)map.removeLayer(me);me=L.circleMarker(here,{radius:8,color:"#fff",weight:3,fillColor:"#1a73e8",fillOpacity:1}).addTo(map).bindTooltip(label);ring=L.circle(here,{radius:rad*1000,color:"#a3241c",weight:2,fillOpacity:.06}).addTo(map);
var all=S.filter(function(s){return s[4]!=null}).map(function(s){return[s,km(lat,lon,s[4],s[5])]}).sort(function(a,b){return a[1]-b[1]});
var inR=all.filter(function(r){return r[1]<=rad});map.fitBounds(ring.getBounds(),{padding:[20,20]});
if(inR.length)show(inR.slice(0,40),inR.length+" quán Highlands trong "+rad+" km quanh "+label+", gần nhất lên đầu.");
else show(all.slice(0,5),"Không có quán trong "+rad+" km quanh "+label+". 5 quán gần nhất:")}
function focus(id){var s=S.filter(function(x){return x[0]==id})[0];if(!s||s[4]==null)return;M.scrollIntoView({behavior:"smooth",block:"center"});map.setView([s[4],s[5]],16);mk[id]&&mk[id].openPopup()}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-q]");if(a){e.preventDefault();focus(a.getAttribute("data-q"))}});
fetch("/ban-do-highlands/quan.json").then(function(r){return r.json()}).then(function(d){S=d.stores;
S.forEach(function(s){if(s[4]==null)return;mk[s[0]]=L.circleMarker([s[4],s[5]],{radius:6,color:"#fff",weight:1.5,fillColor:"#a3241c",fillOpacity:.95}).addTo(map).bindPopup(function(){return card(s,here?km(here[0],here[1],s[4],s[5]):null)})});
msg.textContent=Object.keys(mk).length+" quán Highlands trên bản đồ. Bấm Quanh tôi hoặc gõ địa điểm để tìm quán gần.";
var h=/^#q(\d+)$/.exec(location.hash);if(h)focus(h[1])}).catch(function(){msg.textContent="Không tải được danh sách quán, hãy tải lại trang."});
document.getElementById("bdMe").addEventListener("click",function(){if(!navigator.geolocation){msg.textContent="Trình duyệt không cho lấy vị trí. Hãy gõ địa điểm.";return}
msg.textContent="Đang lấy vị trí của bạn…";navigator.geolocation.getCurrentPosition(function(p){var a=p.coords.latitude,b=p.coords.longitude,acc=Math.round(p.coords.accuracy||0);
if(!inVN(a,b)){ev("map_locate",{result:"outside"});msg.textContent="Vị trí trình duyệt báo nằm ngoài Việt Nam (thường do VPN hoặc máy tính đoán theo mạng). Hãy gõ địa chỉ của bạn vào ô tìm.";return}
ev("map_locate",{result:"ok",accuracy:acc});around(a,b,"bạn");if(acc>1500)msg.textContent+=" Lưu ý: vị trí chỉ ước lượng (lệch khoảng "+Math.round(acc/1000)+" km, máy tính không có GPS). Nếu sai, gõ địa chỉ hoặc chạm giữ đúng chỗ bạn đứng trên bản đồ."},
function(e){ev("map_locate",{result:e&&e.code===3?"timeout":"denied"});msg.textContent=e&&e.code===3?"Lấy vị trí quá lâu. Hãy thử lại hoặc gõ địa điểm.":"Chưa lấy được vị trí (trình duyệt chưa cho phép). Hãy gõ địa điểm, hoặc chạm giữ trên bản đồ."},{enableHighAccuracy:true,timeout:15000,maximumAge:0})});
R.addEventListener("change",function(){if(here)around(here[0],here[1],"điểm đã chọn")});
map.on("contextmenu dblclick",function(e){ev("map_pick");around(e.latlng.lat,e.latlng.lng,"điểm đã chọn")});
document.getElementById("bdF").addEventListener("submit",function(e){e.preventDefault();var q=document.getElementById("bdQ").value.trim();if(!q)return;ev("map_search",{q:q.slice(0,60)});
var fq=fold(q),w=fq.split(/\s+/).filter(Boolean),hit=S.filter(function(s){return fold(s[1]+" "+s[2]).indexOf(fq)>=0});if(!hit.length)hit=S.filter(function(s){var t=fold(s[1]+" "+s[2]);return w.every(function(x){return t.indexOf(x)>=0})});
var geo=hit.filter(function(s){return s[4]!=null});
if(hit.length&&hit.length<=60){show(hit.map(function(s){return[s,null]}),hit.length+" quán khớp “"+q+"”.");if(geo.length){map.fitBounds(geo.map(function(s){return[s[4],s[5]]}),{padding:[30,30],maxZoom:16})}if(geo.length===1){here=[geo[0][4],geo[0][5]];mk[geo[0][0]].openPopup()}return}
msg.textContent="Đang tìm “"+q+"”…";
fetch("https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=vn&accept-language=vi&q="+encodeURIComponent(q)).then(function(r){return r.json()}).then(function(a){
if(a&&a[0]&&inVN(+a[0].lat,+a[0].lon))around(+a[0].lat,+a[0].lon,"“"+q+"”");else if(hit.length)show(hit.slice(0,60).map(function(s){return[s,null]}),hit.length+" quán khớp “"+q+"”, hiện 60 quán đầu.");else msg.textContent="Không tìm thấy “"+q+"”. Thử ghi rõ hơn, vd thêm quận hoặc tỉnh."}).catch(function(){msg.textContent="Không tìm được địa điểm lúc này. Thử gõ tên quận hoặc tên quán."})})})();</script>"""
