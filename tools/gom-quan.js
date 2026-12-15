// Dán vào Console (hoặc javascript_tool) trên https://www.highlandscoffee.com.vn/vn/he-thong-cua-hang.html
// Gom tất cả quán (chọn lần lượt từng tỉnh rồi bấm Tìm kiếm, mỗi lần tối đa 500 quán), rồi tải file highlands-quan.json.
(async () => {
  const all = {}; const add = () => { for (const v of Object.values($thismap.data || {})) all[v.id] = v; }; add();
  const sel = document.querySelector('#city'); const sleep = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 1; i < sel.options.length; i++) {
    const before = $thismap.data; sel.selectedIndex = i; jQuery(sel).trigger('change'); await sleep(300);
    document.querySelector('#btnSearch').click(); let t = 0; while ($thismap.data === before && t < 40) { await sleep(250); t++; }
    await sleep(200); add();
  }
  const clean = s => (s || '').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  const rows = Object.values(all).map(v => [+v.id, clean(v.title).replace(/^Highlands Coffee\s*/i, '').replace(/^Highlands\s+/i, ''),
    clean(v.address), clean(v.timeopen), +(+v.lat).toFixed(6), +(+v.lon).toFixed(6), v.date]).sort((a, b) => b[0] - a[0]);
  const d = new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10).split('-').reverse().join('/');
  const blob = new Blob([JSON.stringify({ checked: d, fields: ['id', 'ten', 'dia_chi', 'gio', 'lat', 'lon', 'ngay_them'], stores: rows })], { type: 'application/json' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'highlands-quan.json'; document.documentElement.appendChild(a); a.click();
  return rows.length;
})();
