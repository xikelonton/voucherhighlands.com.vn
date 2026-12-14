#!/bin/bash
# Chạy bằng cron trên VPS (user deploy), mỗi 10 phút:
#   */10 * * * * $HOME/vhn-repo/vps/tu-keo.sh >> $HOME/vhn-tu-keo.log 2>&1
# Kéo bản mới từ GitHub, kiểm tra an toàn, rồi đồng bộ dist/ vào webroot. Không có bản mới thì không làm gì.
set -euo pipefail
REPO="$HOME/vhn-repo"
WEB="${VHN_WEB:-/home/webdata/voucherhighlands.com.vn}"
BK="$HOME/vhn-backup"
LOCK=/tmp/vhn-tu-keo.lock
exec 9>"$LOCK"; flock -n 9 || exit 0
cd "$REPO"
git fetch -q --depth 1 origin main
NEW=$(git rev-parse origin/main)
OLD=$(cat "$HOME/vhn-da-deploy" 2>/dev/null || echo none)
[ "$OLD" = "$NEW" ] && exit 0
[ "$(cat "$HOME/vhn-loi" 2>/dev/null)" = "$NEW" ] && exit 0   # bản này đã lỗi, chờ commit mới
git reset -q --hard origin/main
fail(){ echo "$(date '+%F %T') DUNG: $1 ($NEW). Site giu ban cu."; echo "$NEW" > "$HOME/vhn-loi"; exit 1; }
D="$REPO/dist"
# Kiểm tra trước khi đưa lên: thiếu thứ gì thì dừng, site giữ nguyên.
for f in index.html sitemap.xml robots.txt llms.txt favicon.svg google58b44dbf1d9fee00.html fa1cb9723089312326a5319d734063ae.txt; do
  [ -s "$D/$f" ] || fail "thieu $f"
done
grep -q 'noindex' "$D/index.html" && fail "index.html co noindex"
grep -q 'shorten.asia' "$D/index.html" || fail "mat link Lay ma"
N=$(find "$D" -name index.html | wc -l); [ "$N" -ge 6 ] || fail "chi co $N trang"
# Sao lưu bản đang chạy (giữ 14 bản gần nhất) rồi đồng bộ.
mkdir -p "$BK"; TS=$(date +%Y%m%d-%H%M%S)
tar czf "$BK/site-$TS.tgz" -C "$WEB" .
ls -1t "$BK"/site-*.tgz | tail -n +15 | xargs -r rm -f
CH=$(rsync -a --delete --itemize-changes --exclude 'google58b44dbf1d9fee00.html' "$D/" "$WEB/" | awk '$1 ~ /^[<>c]f/ && $2 ~ /(^|\/)index\.html$/ {print $2}')
cp "$D/google58b44dbf1d9fee00.html" "$WEB/"
echo "$NEW" > "$HOME/vhn-da-deploy"
echo "$(date '+%F %T') OK $OLD -> $NEW, backup $BK/site-$TS.tgz"
# 14/12: báo Bing/Yandex qua IndexNow các trang vừa đổi (không làm hỏng deploy nếu lỗi).
IN_KEY=fa1cb9723089312326a5319d734063ae
if [ -n "$CH" ] && [ -s "$WEB/$IN_KEY.txt" ]; then
  URLS=$(printf '%s\n' $CH | sed 's#index\.html$##; s#^#"https://voucherhighlands.com.vn/#; s#$#"#' | paste -sd, -)
  CODE=$(curl -s -o /dev/null -w '%{http_code}' -m 20 -H 'Content-Type: application/json; charset=utf-8' \
    -d "{\"host\":\"voucherhighlands.com.vn\",\"key\":\"$IN_KEY\",\"keyLocation\":\"https://voucherhighlands.com.vn/$IN_KEY.txt\",\"urlList\":[$URLS]}" \
    https://api.indexnow.org/indexnow || echo loi)
  echo "$(date '+%F %T') IndexNow $CODE: $URLS"
fi
