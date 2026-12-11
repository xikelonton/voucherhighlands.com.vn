// Service worker tối thiểu: cho phép cài lên màn hình chính, mở được trang chủ khi mạng chập chờn.
var C="vh-v1";self.addEventListener("install",function(e){self.skipWaiting();e.waitUntil(caches.open(C).then(function(c){return c.addAll(["/"])}))});
self.addEventListener("activate",function(e){e.waitUntil(self.clients.claim())});
self.addEventListener("fetch",function(e){if(e.request.mode!=="navigate")return;e.respondWith(fetch(e.request).then(function(r){if(new URL(e.request.url).pathname==="/"){var k=r.clone();caches.open(C).then(function(c){c.put("/",k)})}return r}).catch(function(){return caches.match(e.request).then(function(m){return m||caches.match("/")})}))});
