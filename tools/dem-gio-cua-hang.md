# Đếm giờ mở/đóng cửa Highlands (trang /gio-mo-cua-highlands/)

Số liệu nằm trong `HOURS_STAT` (src/build.py). Đếm lại khoảng 3 tháng/lần, hoặc trước Tết.

1. Trong Chrome trên máy Long mở https://www.highlandscoffee.com.vn/vn/he-thong-cua-hang.html (mặc định hiện ~421 quán).
2. Chạy đoạn JS gom tất cả trang của danh sách (bấm số trang 1, 2, 3… rồi đọc `.item-view .item` → `.name`, `.address`, `.timeopen`), lưu vào localStorage.
3. Chọn thành phố khác rồi bấm "Tìm kiếm" (trả về tối đa 500 quán), gom lần nữa, gộp theo id `item_*` (14/12/2026: 735 quán, 630 quán ghi giờ dạng "7:00 – 23:00").
4. Phân vùng theo địa chỉ (TP.HCM / Hà Nội / tỉnh khác), TTTM theo tên (Vincom, AEON, Lotte, mall, GO!, Big C, Emart, Crescent, Vivo, Giga, Takashimaya, Parkson).
5. Sửa `HOURS_STAT` (checked, listed, n, open7, open_early, c23, c22, rows) và các FAQ Hà Nội/TP.HCM/TTTM ghi số cụ thể, build lại.
