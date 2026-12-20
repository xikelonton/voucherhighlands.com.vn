# Cập nhật bản đồ quán Highlands (hằng tuần)

Trang: /ban-do-highlands/ (src/quan.py). Dữ liệu: src/quan/highlands-quan.json.
Mục "10 quán Highlands mới mở" tự sắp xếp theo ngày quán lên trang Highlands (mới nhất lên đầu), không phải sửa tay.

1. Trong Chrome trên máy Long mở https://www.highlandscoffee.com.vn/vn/he-thong-cua-hang.html (cloud bị chặn host này).
2. Chạy tools/gom-quan.js trong trang (vài giây; lấy đủ mọi quán bằng 1 lần gọi page_size lớn, Long đồng ý 15/12/2026; KHÔNG dùng cách chọn từng tỉnh, ô tỉnh không lọc thật) → Chrome tải `highlands-quan.json` vào Downloads
   (có thể hiện dưới tên tạm *.tmp cùng kích thước nếu Chrome chưa đổi tên xong).
3. Chép file về repo, chạy `python3 tools/nhap-quan.py <file>`: in quán mới mở / quán biến mất; dừng nếu file gom thiếu (<90%).
4. `cd src && python3 build.py`, commit "Cập nhật quán dd/mm: +N quán mới", push main (VPS tự kéo ~10 phút).
5. Không có quán mới thì vẫn cập nhật ngày kiểm (checked) để trang ghi đúng ngày.
6. Site cũ voucher-highlands.com.vn: chạy tools/xuat-site-cu.sh (sau build), commit; trên máy Long chép tools/site-cu/assets-ban-do/quan.json vào theme v2 assets/ban-do/quan.json (sao lưu bản cũ) rồi hv.sh theme-push assets/ban-do/quan.json. Template site cũ: tools/site-cu/page-ban-do-quan-highlands.php.

Bản đồ cần CSP nginx cho: img-src https://tile.openstreetmap.org ; connect-src https://nominatim.openstreetmap.org
