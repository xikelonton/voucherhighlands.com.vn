(function(){var M=document.getElementById("bdMap"),msg=document.getElementById("bdMsg"),list=document.getElementById("bdList"),R=document.getElementById("bdR");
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
function card(s,d){var o=openNow(s[3]);return"<b>"+esc(s[1])+"</b><span>"+esc(s[2])+"</span><small>"+(d!=null?d.toFixed(1).replace(".",",")+" km · ":"")+(o===1?'<span class="bd-open">Đang mở</span> · ':o===0?'<span class="bd-closed">Đang đóng</span> · ':"")+esc(s[3]||"Chưa ghi giờ")+"</small><br>"+(s[4]!=null?'<a href="'+dir(s)+'" target="_blank" rel="noopener nofollow" data-src="bd-chi-duong">Chỉ đường</a><a href="#q'+s[0]+'" data-q="'+s[0]+'">Trên bản đồ</a>':"")+'<a href="'+window.HV_BD.ma+'" data-src="ban-do-quan">Lấy mã trước khi đi</a>'}
function esc(t){return String(t||"").replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function show(rows,title){list.innerHTML=rows.map(function(r){return"<li>"+card(r[0],r[1])+"</li>"}).join("");msg.textContent=title}
function around(lat,lon,label){var rad=+R.value;here=[lat,lon];if(ring)map.removeLayer(ring);if(me)map.removeLayer(me);me=L.circleMarker(here,{radius:8,color:"#fff",weight:3,fillColor:"#1a73e8",fillOpacity:1}).addTo(map).bindTooltip(label);ring=L.circle(here,{radius:rad*1000,color:"#b3261e",weight:2,fillOpacity:.06}).addTo(map);
var all=S.filter(function(s){return s[4]!=null}).map(function(s){return[s,km(lat,lon,s[4],s[5])]}).sort(function(a,b){return a[1]-b[1]});
var inR=all.filter(function(r){return r[1]<=rad});map.fitBounds(ring.getBounds(),{padding:[20,20]});
if(inR.length)show(inR.slice(0,40),inR.length+" quán Highlands trong "+rad+" km quanh "+label+", gần nhất lên đầu.");
else show(all.slice(0,5),"Không có quán trong "+rad+" km quanh "+label+". 5 quán gần nhất:")}
function focus(id){var s=S.filter(function(x){return x[0]==id})[0];if(!s||s[4]==null)return;M.scrollIntoView({behavior:"smooth",block:"center"});map.setView([s[4],s[5]],16);mk[id]&&mk[id].openPopup()}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-q]");if(a){e.preventDefault();focus(a.getAttribute("data-q"))}});
fetch(window.HV_BD.data).then(function(r){return r.json()}).then(function(d){S=d.stores;
S.forEach(function(s){if(s[4]==null)return;mk[s[0]]=L.circleMarker([s[4],s[5]],{radius:6,color:"#fff",weight:1.5,fillColor:"#b3261e",fillOpacity:.95}).addTo(map).bindPopup(function(){return card(s,here?km(here[0],here[1],s[4],s[5]):null)})});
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
if(a&&a[0]&&inVN(+a[0].lat,+a[0].lon))around(+a[0].lat,+a[0].lon,"“"+q+"”");else if(hit.length)show(hit.slice(0,60).map(function(s){return[s,null]}),hit.length+" quán khớp “"+q+"”, hiện 60 quán đầu.");else msg.textContent="Không tìm thấy “"+q+"”. Thử ghi rõ hơn, vd thêm quận hoặc tỉnh."}).catch(function(){msg.textContent="Không tìm được địa điểm lúc này. Thử gõ tên quận hoặc tên quán."})})})();