#!/bin/bash
# Chạy bằng cron trên VPS (user deploy), mỗi 10 phút:
#   */10 * * * * /home/deploy/vhn-repo/vps/tu-keo.sh >> /home/deploy/vhn-tu-keo.log 2>&1
# Kéo bản mới từ GitHub, kiểm tra an toàn, rồi đồng bộ dist/ vào webroot. Không có bản mới thì không làm gì.
set -euo pipefail
REPO=/home/deploy/vhn-repo
WEB=/home/webdata/voucherhighlands.com.vn
BK=/home/deploy/vhn-backup
LOCK=/tmp/vhn-tu-keo.lock
exec 9>"$LOCK"; flock -n 9 || exit 0
cd "$REPO"
git fetch -q --depth 1 origin main
OLD=$(git rev-parse HEAD); NEW=$(git rev-parse origin/main)
[ "$OLD" = "$NEW" ] && exit 0
git reset -q --hard origin/main
D="$REPO/dist"
# Kiểm tra trước khi đưa lên: thiếu thứ gì thì dừng, site giữ nguyên.
for f in index.html sitemap.xml robots.txt llms.txt favicon.svg google58b44dbf1d9fee00.html; do
  [ -s "$D/$f" ] || { echo "$(date '+%F %T') DUNG: thieu $f ($NEW)"; git reset -q --hard "$OLD"; exit 1; }
done
grep -q 'noindex' "$D/index.html" && { echo "$(date '+%F %T') DUNG: index.html co noindex ($NEW)"; git reset -q --hard "$OLD"; exit 1; }
grep -q 'shorten.asia' "$D/index.html" || { echo "$(date '+%F %T') DUNG: mat link Lay ma ($NEW)"; git reset -q --hard "$OLD"; exit 1; }
N=$(find "$D" -name index.html | wc -l); [ "$N" -ge 6 ] || { echo "$(date '+%F %T') DUNG: chi co $N trang ($NEW)"; git reset -q --hard "$OLD"; exit 1; }
# Sao lưu bản đang chạy (giữ 14 bản gần nhất) rồi đồng bộ.
mkdir -p "$BK"; TS=$(date +%Y%m%d-%H%M%S)
tar czf "$BK/site-$TS.tgz" -C "$WEB" .
ls -1t "$BK"/site-*.tgz | tail -n +15 | xargs -r rm -f
rsync -a --delete --exclude 'google58b44dbf1d9fee00.html' "$D/" "$WEB/"
cp "$D/google58b44dbf1d9fee00.html" "$WEB/"
echo "$(date '+%F %T') OK $OLD -> $NEW, backup $BK/site-$TS.tgz"
