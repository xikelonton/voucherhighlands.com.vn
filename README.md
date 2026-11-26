# voucherhighlands.com.vn

Site tĩnh "Voucher Highlands Hôm Nay". Trang tổng hợp độc lập, không thuộc Highlands Coffee.

- `src/data.json`: mã, hạn, menu. Sửa ở đây.
- `src/build.py`: `python3 src/build.py` tạo `dist/`.
- `dist/`: bản chạy thật. Commit cả `dist/`.
- `vps/tu-keo.sh`: cron trên VPS kéo `main` mỗi 10 phút, kiểm tra (đủ 6 trang, không noindex, còn link Lấy mã, còn file xác minh Google) rồi rsync vào webroot. Lỗi thì giữ bản cũ. Sao lưu ở ~/vhn-backup (user deploy) (14 bản).

Quy tắc nội dung: mỗi đơn áp dụng được 1 mã; chỉ đăng mã có nguồn chính thức hoặc 2 nguồn khớp nhau; không copy, không liên kết sang voucher-highlands.com.vn.
Rollback: `git revert` commit lỗi rồi push, hoặc giải nén bản trong ~/vhn-backup (user deploy).
