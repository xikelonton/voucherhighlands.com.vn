// Dán vào Console (hoặc javascript_tool) trên https://www.highlandscoffee.com.vn/vn/he-thong-cua-hang.html
// Lấy TẤT CẢ quán một lần từ chính nguồn dữ liệu trang dùng (POST API_URL/dealer/maps), rồi tải file highlands-quan.json.
// Lưu ý: trang mặc định chỉ trả 500 quán/lần và ô chọn Thành phố không lọc thật (mọi option value=""),
// nên phải xin page_size lớn. 15/12/2026 ra 1222 quán. Anh Long đã đồng ý cách lấy này ngày 15/12/2026.
(async () => {
  const r = await $.ajax({ url: API_URL + '/dealer/maps', data: { page: 0, country: 'VN', page_size: 5000 }, dataType: 'json', type: 'POST',
    headers: { Authorization: 'Bearer ' + API_KEY, 'csrf-token': $('#vnt_csrf_token').val() } });
  const it = r.data.items;
  if (it.length < +r.data.total) throw new Error('Thiếu: ' + it.length + '/' + r.data.total);
  const clean = s => (s || '').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  const rows = it.map(v => [+v.id, clean(v.title).replace(/^Highlands Coffee\s*/i, '').replace(/^Highlands\s+/i, ''),
    clean(v.address), clean(v.timeopen), +(+v.lat).toFixed(6), +(+v.lon).toFixed(6), v.date]).sort((a, b) => b[0] - a[0]);
  const d = new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10).split('-').reverse().join('/');
  const blob = new Blob([JSON.stringify({ checked: d, fields: ['id', 'ten', 'dia_chi', 'gio', 'lat', 'lon', 'ngay_them'], stores: rows })], { type: 'application/json' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'highlands-quan.json'; document.documentElement.appendChild(a); a.click();
  return rows.length + '/' + r.data.total;
})();
