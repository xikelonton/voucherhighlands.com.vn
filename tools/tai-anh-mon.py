"""Tải ảnh món từ highlandscoffee.com.vn về src/img/mon-goc/ (chạy trên máy có mạng tới trang đó).
Dùng: python tools/tai-anh-mon.py   (từ thư mục gốc repo)"""
import json, os, re, unicodedata, urllib.request
BASE = "https://www.highlandscoffee.com.vn/vnt_upload/product/"
def slug(t):
    t = unicodedata.normalize("NFD", t.replace("Đ", "D").replace("đ", "d"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")
m = json.load(open("tools/anh-mon.json", encoding="utf-8"))
out = "src/img/mon-goc"; os.makedirs(out, exist_ok=True)
ok = 0
for name, path in m.items():
    if name.startswith("_"): continue
    ext = os.path.splitext(path)[1]
    f = os.path.join(out, slug(name) + ext)
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        data = urllib.request.urlopen(req, timeout=30).read()
        open(f, "wb").write(data); ok += 1; print("OK", name, len(data))
    except Exception as e:
        print("LOI", name, e)
print(ok, "anh")
