(function(){var C=window.HV_BD||{},M=document.getElementById("bdMap"),msg=document.getElementById("bdMsg"),list=document.getElementById("bdList");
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
if(a&&a[0]&&inVN(+a[0].lat,+a[0].lon))around(+a[0].lat,+a[0].lon,"“"+q+"”");else if(hit.length)show(hit.slice(0,40).map(function(s){return[s,null]}),hit.length+" quán khớp “"+q+"”, hiện 40 quán đầu.");else msg.innerHTML="Không tìm thấy “"+esc(q)+"”.<small>Thử ghi rõ hơn, vd thêm quận hoặc tỉnh.</small>"}).catch(function(){msg.textContent="Không tìm được địa điểm lúc này. Thử gõ tên quận hoặc tên quán."})})})();