#!/usr/bin/env python3
"""Nhập danh sách quán mới: python3 tools/nhap-quan.py <file-tai-ve.json>
So với src/quan/highlands-quan.json: in quán mới/đóng, rồi ghi đè. Dừng (exit 1) nếu file mới ít hơn 90% số quán cũ (gom thiếu)."""
import json, sys, os
NEW = json.load(open(sys.argv[1], encoding="utf-8"))
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "quan", "highlands-quan.json")
OLD = json.load(open(P, encoding="utf-8"))
o = {s[0]: s for s in OLD["stores"]}; n = {s[0]: s for s in NEW["stores"]}
if len(n) < 0.9 * len(o):
    sys.exit(f"DUNG: file moi chi co {len(n)} quan, cu {len(o)} -> co the gom thieu, khong ghi.")
mo = [n[i] for i in n if i not in o]; dong = [o[i] for i in o if i not in n]
print(f"Cu {len(o)} -> moi {len(n)} quan. Mo moi {len(mo)}, khong con tren trang {len(dong)}.")
for s in sorted(mo, key=lambda s: -s[0]): print("  + ", s[6], s[1], "|", s[2])
for s in dong: print("  - ", s[1], "|", s[2])
json.dump(NEW, open(P, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
