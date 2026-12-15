#!/bin/bash
# Sau khi build (cd src && python3 build.py): chép tài nguyên bản đồ dùng cho site cũ vào tools/site-cu/assets-ban-do/
# Trên máy Long: chép tools/site-cu/assets-ban-do/* vào theme v2 assets/ban-do/ rồi hv.sh theme-push từng file.
set -e; cd "$(dirname "$0")/.."; O=tools/site-cu/assets-ban-do; mkdir -p $O
cp dist/js/ban-do.js dist/js/ban-do.css dist/js/leaflet.js dist/js/leaflet.css dist/ban-do-highlands/quan.json dist/ban-do-highlands/vn.json $O/
sha256sum $O/* tools/site-cu/page-ban-do-quan-highlands.php
