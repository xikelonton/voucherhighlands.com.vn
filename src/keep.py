"""Giữ khách quay lại (12/2026, Long duyệt "làm 1,2,3,4"):
1. Bảng "Thêm vào màn hình chính" (PWA, từ PR #3), chỉ hiện sau khi khách đã bấm Lấy mã.
2. Nút "Gửi mã cho nhóm" (Web Share → Zalo/Messenger), máy tính thì chép.
3. Khẩu hiệu dùng ở mọi nơi.
4. Nhắc mã tháng mới: file lịch .ics lặp ngày 1 hằng tháng (site tĩnh, không cần máy chủ đẩy thông báo)."""
import html
SLOGAN = "Đi Highlands? Mở voucherhighlands.com.vn trước"
APP_SHEET = '<div id="hvApp" class="hv-app" role="dialog" aria-modal="false" aria-labelledby="hvAppT" hidden>\n  <img src="/icons/icon-192.png" alt="" width="48" height="48" loading="lazy">\n  <div class="hv-app-txt">\n    <strong id="hvAppT">Đã lấy mã? Thêm Voucher Highlands vào màn hình chính</strong>\n    <p class="hv-app-a">Lần sau đi Highlands, mở mã giảm giá chỉ với 1 chạm, không cần tìm lại trên Google. Không tốn dung lượng.</p>\n    <p class="hv-app-i" hidden>Bấm nút <b>Chia sẻ</b> <svg width="14" height="16" viewBox="0 0 14 16" aria-hidden="true"><path d="M7 1v9M3.5 4.5 7 1l3.5 3.5M1.5 7.5v7h11v-7" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg> ở thanh dưới, rồi chọn <b>“Thêm vào MH chính”</b>.</p>\n  </div>\n  <div class="hv-app-btns">\n    <button type="button" class="hv-app-add">Thêm</button>\n    <button type="button" class="hv-app-later">Để sau</button>\n  </div>\n</div>\n<style>\n.hv-app{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:60;display:grid;grid-template-columns:48px minmax(0,1fr);gap:4px 12px;align-items:start;background:#fff;color:#2d150c;border:1px solid #ece4d6;border-radius:18px;padding:14px 14px 12px;box-shadow:0 10px 30px rgba(45,21,12,.18);font:15px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;max-width:480px;margin:0 auto;animation:hvAppIn .28s ease-out}\n.hv-app[hidden]{display:none}\n.hv-app img{border-radius:12px;grid-row:1}\n.hv-app-txt strong{display:block;font-size:15.5px;line-height:1.3;margin:1px 0 3px}\n.hv-app-txt p{margin:0;font-size:13.5px;color:#6c5448}\n.hv-app-txt svg{vertical-align:-2px;color:#0a84ff}\n.hv-app-btns{grid-column:1/-1;display:flex;gap:8px;justify-content:flex-end;margin-top:8px}\n.hv-app-btns button{font:inherit;font-size:14.5px;font-weight:700;border-radius:99px;padding:9px 20px;cursor:pointer;border:1px solid #a3241c;background:#a3241c;color:#fff}\n.hv-app-btns .hv-app-later{background:#fff;color:#6c5448;border-color:#ece4d6;font-weight:600}\n.hv-app.is-ios .hv-app-add{display:none}\n@keyframes hvAppIn{from{transform:translateY(16px);opacity:0}to{transform:none;opacity:1}}\n@media (min-width:900px){.hv-app{display:none!important}}\n</style>\n<script>\n(function(){\n  if(\'serviceWorker\' in navigator)addEventListener(\'load\',function(){navigator.serviceWorker.register(\'/sw.js\').catch(function(){})});\n  var el=document.getElementById(\'hvApp\'); if(!el) return;\n  var KEY=\'hv_app_later\', DAYS=14, ua=navigator.userAgent||\'\';\n  function ga(n,p){try{if(typeof gtag===\'function\')gtag(\'event\',n,p||{});}catch(e){}}\n  var standalone=(window.matchMedia&&matchMedia(\'(display-mode: standalone)\').matches)||navigator.standalone===true;\n  var mobile=/Android|iPhone|iPad|iPod/i.test(ua)||(navigator.maxTouchPoints>1&&/Macintosh/.test(ua));\n  var inApp=/Zalo|FBAN|FBAV|FB_IAB|Instagram|Line\\/|TikTok|musical_ly|BytedanceWebview/i.test(ua);\n  var ios=/iPhone|iPad|iPod/i.test(ua)||(navigator.maxTouchPoints>1&&/Macintosh/.test(ua));\n  var iosSafari=ios&&/Safari/i.test(ua)&&!/CriOS|FxiOS|EdgiOS|OPiOS|GSA\\//i.test(ua);\n  var force=/[?&]hv_app=1/.test(location.search);\n  try{var t=+localStorage.getItem(KEY)||0; if(!force&&t&&Date.now()-t<DAYS*864e5) return;}catch(e){}\n  if(!force&&(standalone||!mobile||inApp)) return;\n  var deferred=null, shown=false, ready=false;\n  function place(){var b=document.querySelector(\'.sticky\');var h=0;if(b){var r=b.getBoundingClientRect();if(r.height&&getComputedStyle(b).position===\'fixed\'&&r.top<innerHeight)h=innerHeight-r.top;}el.style.bottom=\'calc(\'+(h+12)+\'px + env(safe-area-inset-bottom,0px))\';}\n  function show(kind){if(shown)return;shown=true;if(kind===\'ios\'){el.classList.add(\'is-ios\');el.querySelector(\'.hv-app-a\').hidden=true;el.querySelector(\'.hv-app-i\').hidden=false;}el.hidden=false;place();ga(\'pwa_sheet_shown\',{kind:kind});}\n  function hide(){el.hidden=true;}\n  window.addEventListener(\'beforeinstallprompt\',function(e){e.preventDefault();deferred=e;if(ready)show(\'android\');});\n  el.querySelector(\'.hv-app-later\').addEventListener(\'click\',function(){try{localStorage.setItem(KEY,Date.now());}catch(e){}hide();ga(\'pwa_later\');});\n  el.querySelector(\'.hv-app-add\').addEventListener(\'click\',function(){ga(\'pwa_install_click\');if(!deferred){hide();return;}deferred.prompt();deferred.userChoice.then(function(c){ga(\'pwa_choice\',{outcome:c&&c.outcome});if(c&&c.outcome===\'accepted\')hide();});deferred=null;});\n  window.addEventListener(\'appinstalled\',function(){hide();ga(\'pwa_installed\');try{localStorage.setItem(KEY,Date.now()+3650*864e5);}catch(e){}});\n  function trigger(){ready=true;if(iosSafari)show(\'ios\');else if(deferred)show(\'android\');}\n  // 12/2026: chỉ mời cài sau khi khách đã bấm Lấy mã (lúc quay lại trang), hoặc lần ghé sau.\n  var CK=\'hv_clicked\';function got(){try{return localStorage.getItem(CK)}catch(e){return null}}\n  document.addEventListener(\'click\',function(e){var a=e.target.closest&&e.target.closest(\'a[href*=shorten]\');if(a){try{localStorage.setItem(CK,Date.now())}catch(x){}}},true);\n  function back(){if(got())setTimeout(trigger,700);}\n  if(force)setTimeout(trigger,300);else if(got())setTimeout(trigger,4000);\n  addEventListener(\'pageshow\',function(e){if(e.persisted)back();});\n  document.addEventListener(\'visibilitychange\',function(){if(document.visibilityState===\'visible\')back();});\n  addEventListener(\'resize\',function(){if(!el.hidden)place();});\n})();\n</script>'
APP_HEAD = '<link rel="manifest" href="/manifest.json"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Voucher HL"><meta name="apple-mobile-web-app-status-bar-style" content="default">'


def gcal(S):
    from urllib.parse import urlencode
    return "https://calendar.google.com/calendar/render?" + urlencode({
        "action": "TEMPLATE", "text": "Mã Highlands tháng mới đã có", "dates": "20270101T013000Z/20270101T014500Z",
        "recur": "RRULE:FREQ=MONTHLY;BYMONTHDAY=1",
        "details": "Mở " + S["domain"] + "/?utm_source=lich&utm_medium=gcal để xem mã Highlands tháng này (miễn phí qua Zalo)."})


def share_box(D, S, src):
    codes = "; ".join(f"{v['short']} {v['cond'].lower()}" for v in D["vouchers"])
    txt = f"Mã Highlands hôm nay {D['today'][:5]} (miễn phí qua Zalo, hạn {D['expires'][:5]}): {codes}. Lấy mã:"
    url = S["domain"] + "/?utm_source=share&utm_medium=social&utm_campaign=gui-nhom"
    E = html.escape
    return (f'<div class="keep"><button type="button" class="kb shr" data-t="{E(txt)}" data-u="{E(url)}" data-src="{src}">'
            '<span aria-hidden="true">💬</span><span><b>Gửi mã cho nhóm</b><small>Zalo, Messenger</small></span></button>'
            f'<a class="kb cal" href="{E(gcal(S))}" target="_blank" rel="noopener" data-src="{src}-cal"><span aria-hidden="true">📅</span><span><b>Nhắc tôi mã tháng mới</b><small>Ngày 1 hằng tháng</small></span></a></div>')


KEEP_CSS = """.keep{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0}
.kb{display:flex;align-items:center;gap:8px;min-height:52px;padding:8px 10px;border-radius:14px;border:1.5px solid #e0a11b;background:#fffaf0;color:var(--ink);text-decoration:none;font:inherit;text-align:left;cursor:pointer}
.kb>span:first-child{font-size:22px}.kb b{display:block;font-size:14px;line-height:1.2}.kb small{display:block;font-size:12px;color:var(--mute)}
.kb:active{transform:scale(.98)}.kb.done b:after{content:" ✓";color:var(--ok)}
.slogan{margin:6px 0 0;font-weight:800;color:var(--brand2);font-size:14px}"""

KEEP_JS = """<script>(function(){document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".shr,.cal");if(!b)return;
function ga(n,p){if(typeof gtag==="function")gtag("event",n,p)}
if(b.classList.contains("cal")){var ios=/iPhone|iPad|iPod/i.test(navigator.userAgent)||(navigator.maxTouchPoints>1&&/Macintosh/.test(navigator.userAgent));
ga("reminder_calendar",{placement:b.dataset.src||"",kind:ios?"ios":"google"});if(ios){e.preventDefault();location.href="webcal://"+location.host+"/nhac-ma-highlands.ics"}return}
var t=b.dataset.t,u=b.dataset.u;ga("share_codes",{placement:b.dataset.src||"",method:navigator.share?"native":"copy"});
if(navigator.share){navigator.share({title:"Mã Highlands hôm nay",text:t,url:u}).catch(function(){})}
else{var s=t+" "+u;(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(function(){b.classList.add("done");b.querySelector("small").textContent="Đã chép, dán vào nhóm Zalo"}).catch(function(){prompt("Chép nội dung này:",s)})}})})();</script>"""


def ics(S):
    return "\r\n".join([
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//voucherhighlands.com.vn//nhac-ma//VI", "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
        "BEGIN:VEVENT", "UID:nhac-ma-thang@voucherhighlands.com.vn", "DTSTAMP:20261212T000000Z",
        "DTSTART:20270101T013000Z", "DTEND:20270101T014500Z",
        "RRULE:FREQ=MONTHLY;BYMONTHDAY=1",
        "SUMMARY:Mã Highlands tháng mới đã có",
        "DESCRIPTION:Mở " + S["domain"] + "/ để xem mã Highlands tháng này (miễn phí qua Zalo).",
        "URL:" + S["domain"] + "/?utm_source=lich&utm_medium=ics",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:Mã Highlands tháng mới", "TRIGGER:PT0M", "END:VALARM",
        "END:VEVENT", "END:VCALENDAR", ""])


SW = """// Service worker tối thiểu: cho phép cài lên màn hình chính, mở được trang chủ khi mạng chập chờn.
var C="vh-v1";self.addEventListener("install",function(e){self.skipWaiting();e.waitUntil(caches.open(C).then(function(c){return c.addAll(["/"])}))});
self.addEventListener("activate",function(e){e.waitUntil(self.clients.claim())});
self.addEventListener("fetch",function(e){if(e.request.mode!=="navigate")return;e.respondWith(fetch(e.request).then(function(r){if(new URL(e.request.url).pathname==="/"){var k=r.clone();caches.open(C).then(function(c){c.put("/",k)})}return r}).catch(function(){return caches.match(e.request).then(function(m){return m||caches.match("/")})}))});
"""
