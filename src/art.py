"""Hình minh họa tự vẽ (SVG), không dùng ảnh hay logo Highlands.
Một bộ <symbol> in 1 lần mỗi trang; chỗ cần hình dùng <svg><use href="#id"/></svg>."""

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<linearGradient id="gCf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c58b5a"/><stop offset=".45" stop-color="#8a4f2a"/><stop offset="1" stop-color="#3b1d0e"/></linearGradient>
<linearGradient id="gTea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="#e2731f"/></linearGradient>
<linearGradient id="gMt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe6a3"/><stop offset="1" stop-color="#6f9c3a"/></linearGradient>
<linearGradient id="gLm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f9c8"/><stop offset="1" stop-color="#b9d84a"/></linearGradient>
<linearGradient id="gFz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9cfae"/><stop offset="1" stop-color="#9a6038"/></linearGradient>
<linearGradient id="gCard" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a7ab0"/><stop offset="1" stop-color="#173f66"/></linearGradient>
</defs>
<symbol id="d-phin" viewBox="0 0 64 64"><path d="M18 22h28l-3 34a4 4 0 0 1-4 3.6H25a4 4 0 0 1-4-3.6z" fill="url(#gCf)"/><path d="M18 22h28l-.6 7H18.6z" fill="#f3e3cf"/><rect x="24" y="31" width="7" height="7" rx="1.5" fill="#fff" opacity=".55"/><rect x="33" y="36" width="7" height="7" rx="1.5" fill="#fff" opacity=".45"/><path d="M22 13h20v6a2 2 0 0 1-2 2H24a2 2 0 0 1-2-2z" fill="#9aa3ab"/><rect x="19" y="18.5" width="26" height="3" rx="1.5" fill="#7d868e"/><rect x="25" y="9" width="14" height="4" rx="1.5" fill="#b8c0c7"/></symbol>
<symbol id="d-tra" viewBox="0 0 64 64"><path d="M40 4l-6 20" stroke="#b3282d" stroke-width="3" stroke-linecap="round"/><path d="M17 18h30l-3.5 38a4 4 0 0 1-4 3.6H24.5a4 4 0 0 1-4-3.6z" fill="url(#gTea)"/><path d="M17 18h30l-.4 4H17.4z" fill="#fff" opacity=".6"/><circle cx="27" cy="38" r="6" fill="#ffe9a8" stroke="#f0a43a" stroke-width="1.5"/><path d="M27 32v12M21 38h12M22.8 33.8l8.4 8.4M31.2 33.8l-8.4 8.4" stroke="#f0a43a" stroke-width=".8"/><rect x="34" y="27" width="7" height="7" rx="1.5" fill="#fff" opacity=".5"/><rect x="33" y="44" width="6" height="6" rx="1.5" fill="#fff" opacity=".4"/></symbol>
<symbol id="d-mt" viewBox="0 0 64 64"><path d="M37 2l-4 16" stroke="#2d150c" stroke-width="3" stroke-linecap="round"/><path d="M19 26h26l-3 30a4 4 0 0 1-4 3.6H26a4 4 0 0 1-4-3.6z" fill="url(#gMt)"/><path d="M20.5 40c4 2 8-2 11.5 0s8 2 11-.5" stroke="#4e7a25" stroke-width="2" fill="none" opacity=".6"/><path d="M17 26c0-8 6-12 15-12s15 4 15 12z" fill="#fffaf2" stroke="#e9dccb" stroke-width="1.5"/><circle cx="29" cy="17" r="2" fill="#6f9c3a"/></symbol>
<symbol id="d-frz" viewBox="0 0 64 64"><path d="M37 2l-4 16" stroke="#b3282d" stroke-width="3" stroke-linecap="round"/><path d="M19 26h26l-3 30a4 4 0 0 1-4 3.6H26a4 4 0 0 1-4-3.6z" fill="url(#gFz)"/><path d="M21 44c4 2 8-2 11 0s8 2 11-.5" stroke="#5b3417" stroke-width="2" fill="none" opacity=".5"/><path d="M17 26c0-8 6-12 15-12s15 4 15 12z" fill="#fffaf2" stroke="#e9dccb" stroke-width="1.5"/><path d="M23 20c3 2 6 2 9 0s6-2 9 0" stroke="#8a4f2a" stroke-width="1.6" fill="none"/></symbol>
<symbol id="d-lm" viewBox="0 0 64 64"><path d="M38 3l-5 17" stroke="#1f7a4d" stroke-width="3" stroke-linecap="round"/><path d="M17 20h30l-3.5 36a4 4 0 0 1-4 3.6H24.5a4 4 0 0 1-4-3.6z" fill="url(#gLm)"/><circle cx="44" cy="20" r="8" fill="#9ccc3c" stroke="#5f8f1e" stroke-width="1.5"/><circle cx="44" cy="20" r="5" fill="#d9ef9c"/><circle cx="27" cy="34" r="1.6" fill="#fff"/><circle cx="33" cy="42" r="1.3" fill="#fff"/><circle cx="29" cy="48" r="1.6" fill="#fff"/></symbol>
<symbol id="d-hot" viewBox="0 0 64 64"><path d="M24 8c-3 3 3 5 0 9M32 6c-3 3 3 5 0 9M40 8c-3 3 3 5 0 9" stroke="#c9a27a" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M12 24h36l-4 26a7 7 0 0 1-7 6H23a7 7 0 0 1-7-6z" fill="#fffaf2" stroke="#8a4f2a" stroke-width="2"/><path d="M48 28h3a6 6 0 0 1 0 12h-5" stroke="#8a4f2a" stroke-width="3" fill="none"/><ellipse cx="30" cy="25" rx="17" ry="3" fill="url(#gCf)"/><path d="M8 58h44" stroke="#e9dccb" stroke-width="3" stroke-linecap="round"/></symbol>
<symbol id="d-pd" viewBox="0 0 64 64"><path d="M18 20h28l-3 36a4 4 0 0 1-4 3.6H25a4 4 0 0 1-4-3.6z" fill="url(#gCf)"/><path d="M18 20h28l-1 11H19z" fill="#f6ead8"/><path d="M22 25c3-2 6 2 9 0s6-2 9 0" stroke="#c58b5a" stroke-width="1.6" fill="none"/><rect x="16" y="15" width="32" height="5" rx="2.5" fill="#d8c3a8"/><path d="M36 4l-3 11" stroke="#2d150c" stroke-width="3" stroke-linecap="round"/></symbol>
<symbol id="d-banh" viewBox="0 0 64 64"><ellipse cx="32" cy="50" rx="24" ry="5" fill="#e9dccb"/><path d="M8 40c2-12 12-20 24-20s22 8 24 20c-4 5-12 8-24 8S12 45 8 40z" fill="#e9a24b"/><path d="M20 23c2 8 2 16 0 24M32 20v28M44 23c-2 8-2 16 0 24" stroke="#b8681f" stroke-width="2.4" fill="none" stroke-linecap="round"/></symbol>
<symbol id="d-duo" viewBox="0 0 64 64"><g transform="translate(-10 4) scale(.82)"><use href="#d-tra"/></g><g transform="translate(22 10) scale(.78)"><use href="#d-phin"/></g></symbol>
<symbol id="d-trio" viewBox="0 0 64 64"><g transform="translate(-6 10) scale(.66)"><use href="#d-mt"/></g><g transform="translate(14 4) scale(.7)"><use href="#d-tra"/></g><g transform="translate(30 12) scale(.62)"><use href="#d-frz"/></g></symbol>
<symbol id="i-gift" viewBox="0 0 64 64"><rect x="10" y="26" width="44" height="30" rx="4" fill="#e74c3c"/><rect x="6" y="18" width="52" height="11" rx="3" fill="#c0392b"/><rect x="28" y="18" width="8" height="38" fill="#ffd166"/><path d="M32 18c-6-10-18-10-16-3 1 4 10 4 16 3zM32 18c6-10 18-10 16-3-1 4-10 4-16 3z" fill="#ffd166" stroke="#e0a11b" stroke-width="1.5"/></symbol>
<symbol id="i-tk" viewBox="0 0 64 64"><path d="M6 18a4 4 0 0 1 4-4h44a4 4 0 0 1 4 4v8a6 6 0 0 0 0 12v8a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4v-8a6 6 0 0 0 0-12z" fill="#ffd166" stroke="#e0a11b" stroke-width="2"/><path d="M42 16v32" stroke="#e0a11b" stroke-width="2" stroke-dasharray="3 3"/><circle cx="20" cy="26" r="3.5" fill="#a3241c"/><circle cx="32" cy="38" r="3.5" fill="#a3241c"/><path d="M34 24L18 40" stroke="#a3241c" stroke-width="3.4" stroke-linecap="round"/></symbol>
<symbol id="i-card" viewBox="0 0 64 64"><rect x="4" y="14" width="50" height="34" rx="5" fill="url(#gCard)"/><rect x="4" y="21" width="50" height="6" fill="#0d2740"/><rect x="10" y="33" width="10" height="7" rx="1.5" fill="#ffd166"/><path d="M26 38h20" stroke="#9cc3e3" stroke-width="2.4" stroke-linecap="round"/><circle cx="52" cy="46" r="10" fill="#1f7a4d"/><path d="M47 46l3.5 3.5L57 43" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></symbol>
<symbol id="i-clock" viewBox="0 0 64 64"><circle cx="32" cy="32" r="26" fill="#fffaf2" stroke="#a3241c" stroke-width="4"/><path d="M32 14v18l12 7" stroke="#2a1d17" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="32" cy="32" r="3" fill="#a3241c"/><path d="M32 9v4M55 32h-4M32 55v-4M9 32h4" stroke="#e0a11b" stroke-width="3" stroke-linecap="round"/></symbol>
<symbol id="i-store" viewBox="0 0 64 64"><rect x="8" y="26" width="48" height="30" rx="2" fill="#fffaf2" stroke="#7a1a14" stroke-width="2"/><path d="M6 26l4-14h44l4 14z" fill="#c0392b"/><path d="M14 12l-2 14M24 12l-1 14M34 12v14M44 12l1 14M52 12l2 14" stroke="#fff" stroke-width="2"/><rect x="14" y="34" width="16" height="22" fill="#e9dccb"/><rect x="36" y="34" width="14" height="12" rx="1" fill="#bfe0f5"/></symbol>
<symbol id="i-phone" viewBox="0 0 64 64"><rect x="16" y="4" width="32" height="56" rx="7" fill="#2a1d17"/><rect x="19" y="10" width="26" height="42" rx="3" fill="#fffaf2"/><rect x="23" y="16" width="18" height="10" rx="2" fill="#ffd166"/><rect x="23" y="30" width="18" height="4" rx="2" fill="#e9dccb"/><rect x="23" y="38" width="18" height="7" rx="3.5" fill="#a3241c"/><circle cx="46" cy="46" r="9" fill="#2a7ab0" opacity=".9"/><path d="M42 46h8M46 42v8" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></symbol>
<symbol id="i-scan" viewBox="0 0 64 64"><path d="M8 20V12a4 4 0 0 1 4-4h8M44 8h8a4 4 0 0 1 4 4v8M56 44v8a4 4 0 0 1-4 4h-8M20 56h-8a4 4 0 0 1-4-4v-8" stroke="#a3241c" stroke-width="4" fill="none" stroke-linecap="round"/><rect x="18" y="18" width="10" height="10" fill="#2a1d17"/><rect x="36" y="18" width="10" height="10" fill="#2a1d17"/><rect x="18" y="36" width="10" height="10" fill="#2a1d17"/><rect x="38" y="38" width="4" height="4" fill="#2a1d17"/><rect x="44" y="44" width="4" height="4" fill="#2a1d17"/><path d="M6 32h52" stroke="#e74c3c" stroke-width="2.4"/></symbol>
<symbol id="i-star" viewBox="0 0 64 64"><circle cx="32" cy="32" r="26" fill="#ffd166"/><path d="M32 14l5.3 11 12 1.6-8.8 8.3 2.2 11.9L32 41l-10.7 5.8 2.2-11.9-8.8-8.3 12-1.6z" fill="#fff" stroke="#e0a11b" stroke-width="2" stroke-linejoin="round"/></symbol>
<symbol id="i-shield" viewBox="0 0 64 64"><path d="M32 4l22 8v16c0 14-9 25-22 32C19 53 10 42 10 28V12z" fill="#1f7a4d"/><path d="M22 32l7 7 14-15" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-people" viewBox="0 0 64 64"><circle cx="22" cy="20" r="8" fill="#e0a11b"/><circle cx="42" cy="20" r="8" fill="#c0392b"/><path d="M8 50c0-10 6-16 14-16s14 6 14 16z" fill="#e0a11b"/><path d="M28 50c0-10 6-16 14-16s14 6 14 16z" fill="#c0392b"/></symbol>
<symbol id="i-bill" viewBox="0 0 64 64"><path d="M14 6h36v52l-6-4-6 4-6-4-6 4-6-4-6 4z" fill="#fffaf2" stroke="#7a1a14" stroke-width="2"/><path d="M22 18h20M22 26h20M22 34h12" stroke="#c9b8a8" stroke-width="3" stroke-linecap="round"/><path d="M22 44h20" stroke="#a3241c" stroke-width="3.4" stroke-linecap="round"/></symbol>
<symbol id="i-no" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#fdecea" stroke="#c0392b" stroke-width="4"/><path d="M16 16l32 32" stroke="#c0392b" stroke-width="4"/></symbol>
<symbol id="i-plane" viewBox="0 0 64 64"><path d="M30 6c2-2 6-2 6 2v16l20 12v6l-20-6v12l6 5v5l-10-3-10 3v-5l6-5V36L8 42v-6l20-12V8c0-2 2-2 2-2z" fill="#2a7ab0"/></symbol>
<symbol id="i-bike" viewBox="0 0 64 64"><circle cx="14" cy="46" r="9" fill="none" stroke="#2a1d17" stroke-width="4"/><circle cx="50" cy="46" r="9" fill="none" stroke="#2a1d17" stroke-width="4"/><path d="M14 46l12-18h14l10 18M26 28l-4-8h-6" stroke="#2a1d17" stroke-width="3.4" fill="none" stroke-linejoin="round"/><rect x="34" y="12" width="20" height="16" rx="3" fill="#1f7a4d"/></symbol>
<symbol id="i-cal" viewBox="0 0 64 64"><rect x="8" y="12" width="48" height="44" rx="6" fill="#fffaf2" stroke="#7a1a14" stroke-width="2"/><rect x="8" y="12" width="48" height="12" rx="6" fill="#c0392b"/><path d="M20 6v12M44 6v12" stroke="#2a1d17" stroke-width="4" stroke-linecap="round"/><path d="M18 34h6M30 34h6M42 34h6M18 44h6M30 44h6" stroke="#c9b8a8" stroke-width="4" stroke-linecap="round"/><path d="M40 44l3 3 6-7" stroke="#1f7a4d" stroke-width="3" fill="none" stroke-linecap="round"/></symbol>
</svg>"""


def use(i, cls="", size=None, label=None):
    a = f' width="{size}" height="{size}"' if size else ""
    aria = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 64 64"{a}{aria} focusable="false"><use href="#{i}"/></svg>'


# Hình cho từng mã (theo id), mã mới chưa có thì theo loại.
VOUCHER_ART = {"65k": "d-duo", "50k": "d-frz", "40k": "d-tra", "30k": "d-phin", "2t1": "i-gift", "20pt": "d-trio"}

# Hình cho nhóm món trong menu
GROUP_ART = {"Cà phê phin": "d-phin", "PhinĐI": "d-pd", "Cà phê máy": "d-hot", "Trà": "d-tra",
             "MatchaĐI": "d-mt", "Freeze": "d-frz", "Đồ uống khác": "d-lm", "Bánh": "d-banh"}


def voucher_art(v):
    if v.get("art"):
        return v["art"]
    if v["id"] in VOUCHER_ART:
        return VOUCHER_ART[v["id"]]
    t = v.get("title", "").lower()
    if "tặng" in t:
        return "i-gift"
    if "%" in v.get("badge", ""):
        return "d-trio"
    return "d-duo"
