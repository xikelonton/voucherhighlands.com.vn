<?php
/**
 * Trang "Bản đồ quán Highlands" (slug ban-do-quan-highlands). Thiết kế lại 15/12/2026 (Long: gọn, dễ đọc, nền chỉ Việt Nam).
 * Chữ mở đầu nằm trong trang WP; template này chèn công cụ bản đồ, 10 quán mới khai trương, số quán theo tỉnh.
 * Dữ liệu: assets/ban-do/quan.json (tom_tat do src/quan.py ở repo voucherhighlands.com.vn tính sẵn, cập nhật hằng tuần).
 * assets/ban-do/vn.json: ranh giới Việt Nam (Natural Earth, góc nhìn VN, có Hoàng Sa, Trường Sa) để che phần ngoài VN.
 * JS/CSS dùng chung với site mới: ban-do.js / ban-do.css đọc window.HV_BD.
 *
 * @package HighlandVoucher
 */

function hv_ban_do_html() {
    $dir  = get_stylesheet_directory() . '/assets/ban-do';
    $url  = get_stylesheet_directory_uri() . '/assets/ban-do';
    $data = json_decode((string) @file_get_contents($dir . '/quan.json'), true);
    if (! is_array($data) || empty($data['tom_tat'])) {
        return '';
    }
    $t    = $data['tom_tat'];
    $tinh = array();
    foreach ($t['tinh'] as $row) {
        $tinh[$row[0]] = (int) $row[1];
    }
    $v  = static function ($f) use ($dir) {
        return (string) @filemtime($dir . '/' . $f);
    };
    $ma = home_url('/nhan-ma/?src=ban-do-quan&p=ban-do');
    $stats = array(
        array((int) $t['n'], 'quán Highlands cả nước'),
        array($tinh['TP.HCM'] ?? 0, 'quán ở TP.HCM'),
        array($tinh['Hà Nội'] ?? 0, 'quán ở Hà Nội'),
        array((int) $t['new30'], 'quán khai trương 30 ngày'),
    );
    ob_start(); ?>
<link rel="stylesheet" href="<?php echo esc_url($url . '/leaflet.css'); ?>">
<link rel="stylesheet" href="<?php echo esc_url($url . '/ban-do.css?v=' . $v('ban-do.css')); ?>">
<div class="bd"><div class="bd-stats"><?php foreach ($stats as $s) : ?><div><b><?php echo (int) $s[0]; ?></b><span><?php echo esc_html($s[1]); ?></span></div><?php endforeach; ?></div>
<div class="bd-box"><button type="button" class="bd-near" id="bdMe">📍 Quán Highlands gần tôi</button>
<form id="bdF" class="bd-f" role="search"><input id="bdQ" type="search" placeholder="Nhập nơi bạn sắp tới, vd: Cầu Giấy" aria-label="Tìm quán Highlands quanh một địa điểm" autocomplete="off"><button type="submit">Tìm</button></form>
<div class="bd-km" role="group" aria-label="Bán kính"><span>Bán kính</span><button type="button" data-km="1">1 km</button><button type="button" data-km="2" class="on">2 km</button><button type="button" data-km="5">5 km</button><button type="button" data-km="10">10 km</button></div></div>
<p class="bd-msg" id="bdMsg" aria-live="polite">Đang tải bản đồ…</p>
<div id="bdMap" class="bd-map" aria-label="Bản đồ quán Highlands Coffee tại Việt Nam"></div>
<ol class="bd-cards" id="bdList"></ol></div>
<p><a class="bd-near" style="display:block;text-align:center;text-decoration:none" href="<?php echo esc_url($ma); ?>" data-src="ban-do-quan-cta" rel="nofollow sponsored">🎟️ Lấy mã giảm giá trước khi ra quán</a></p>
<h2 id="quan-moi-mo">10 quán Highlands mới khai trương</h2>
<p class="bd-sub">Quán mới nhất ở trên cùng, theo ngày quán xuất hiện trên trang hệ thống cửa hàng Highlands. Kiểm lại mỗi tuần, lần gần nhất <?php echo esc_html($data['checked']); ?>.</p>
<ol class="bd-cards bd-newl"><?php foreach ($t['moi'] as $s) : ?>
<li><div class="bd-ch"><b><?php echo esc_html($s[1]); ?></b><em class="bd-new">Khai trương <?php echo esc_html(substr($s[4], 0, 5)); ?></em></div><p><?php echo esc_html($s[2]); ?></p>
<div class="bd-cf"><?php if ($s[3] !== '') : ?><span class="bd-h"><?php echo esc_html($s[3]); ?></span><?php endif; ?><?php if (! empty($s[5])) : ?><a class="bd-b2" href="#q<?php echo (int) $s[0]; ?>" data-q="<?php echo (int) $s[0]; ?>">Xem vị trí</a><?php endif; ?></div></li>
<?php endforeach; ?></ol>
<h2 id="quan-theo-tinh">Highlands ở tỉnh bạn có bao nhiêu quán?</h2>
<div class="bd-tinh"><?php foreach (array_slice($t['tinh'], 0, 16) as $row) : ?><span><?php echo esc_html($row[0]); ?> <b><?php echo (int) $row[1]; ?></b></span><?php endforeach; ?></div>
<p class="bd-sub">Tính theo địa chỉ ghi trên trang Highlands. Bản đồ © OpenStreetMap, ranh giới Việt Nam theo Natural Earth.</p>
<script>window.HV_BD={data:<?php echo wp_json_encode($url . '/quan.json?v=' . $v('quan.json')); ?>,vn:<?php echo wp_json_encode($url . '/vn.json'); ?>,ma:<?php echo wp_json_encode($ma); ?>};</script>
<script src="<?php echo esc_url($url . '/leaflet.js'); ?>"></script>
<script src="<?php echo esc_url($url . '/ban-do.js?v=' . $v('ban-do.js')); ?>"></script>
<?php
    return ob_get_clean();
}

add_filter('the_content', static function ($c) {
    static $done = false;
    if ($done || ! is_page('ban-do-quan-highlands')) {
        return $c;
    }
    $done = true;
    return $c . hv_ban_do_html();
}, 20);

get_header();

while (have_posts()) {
    the_post();
    get_template_part('template-parts/article');
}

get_footer();
