# Hình minh họa và sơ đồ tuần 17–20 (phần mở rộng 2 "Bàn tay quan sát")
from illus2 import *  # noqa: F401,F403

G = '#cfe6c4'
PUR = '#c9b6e8'

def moon(cx, cy, r, frac):
    """Trăng: frac 0 = không thấy, 0.5 = nửa, 1 = tròn (phần sáng bên phải)."""
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{NAVY}" stroke="{NAVY}" stroke-width="2"/>'
    if frac <= 0: return s
    if frac >= 1: return s + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{YELLOW}" stroke="{NAVY}" stroke-width="2"/>'
    k = abs(1 - 2*frac) * r
    sweep = 1 if frac < 0.5 else 0
    return s + (f'<path d="M{cx} {cy-r} A{r} {r} 0 0 1 {cx} {cy+r} A{k:.1f} {r} 0 0 {sweep} {cx} {cy-r}z" '
                f'fill="{YELLOW}" stroke="{NAVY}" stroke-width="1.5"/>')

def bug(cx, cy, legs, body=BROWN):
    s = ''
    n = legs // 2
    for i in range(n):
        dy = (i - (n-1)/2) * 7
        s += f'<line x1="{cx-6}" y1="{cy+dy}" x2="{cx-20}" y2="{cy+dy*1.5+4}" stroke="{NAVY}" stroke-width="2"/>'
        s += f'<line x1="{cx+6}" y1="{cy+dy}" x2="{cx+20}" y2="{cy+dy*1.5+4}" stroke="{NAVY}" stroke-width="2"/>'
    return s + f'<ellipse cx="{cx}" cy="{cy}" rx="9" ry="{6+n*2}" fill="{body}" stroke="{NAVY}" stroke-width="2"/>'

# ================= TUẦN 17 =================
s = t(160, 22, 'Sổ quan sát: 2 phút mỗi tối', 13.5) + paper(40, 36, 240, 140)
s += t(160, 56, 'Ngày …', 10.5, GRAY, '500')
s += box(52, 66, 68, 92, ['Trời', '', '', ''], LBLUE, 11) + sun(86, 120, 10)
s += box(126, 66, 68, 92, ['Trăng', '', '', ''], PUR, 11) + moon(160, 120, 14, 0.25)
s += box(200, 66, 68, 92, ['Cây', '', '', ''], G, 11) + sprout(234, 140, 26, 2)
s += t(160, 196, 'Ghi đều mỗi ngày, ô trống cũng là dữ liệu', 10.5, GREEN)
add('T17', 1, 'Trang sổ ba ô', 'Mỗi tối con ghi ba ô: trời (nắng, mây, mưa), trăng (vẽ hình thấy được) và một điều mới ở cái cây.', s)

s = t(160, 22, '6 chân hay 8 chân?', 14)
s += bug(90, 92, 6) + bug(230, 92, 8, GRAY)
s += t(90, 140, 'côn trùng', 12, GREEN) + t(90, 158, 'kiến, bọ, bướm', 10.5, NAVY, '500')
s += t(230, 140, 'nhện', 12, GREEN) + t(230, 158, 'không có râu', 10.5, NAVY, '500')
s += f'<line x1="86" y1="76" x2="80" y2="62" stroke="{NAVY}" stroke-width="2"/><line x1="94" y1="76" x2="100" y2="62" stroke="{NAVY}" stroke-width="2"/>'
s += t(160, 190, 'Chỉ nhìn, không chạm tay. Xem xong đặt đá lại chỗ cũ', 10, RED, '500')
add('K17', 1, 'Côn trùng và nhện', 'Côn trùng có 6 chân và có râu; nhện có 8 chân và không có râu. Đếm chân để chia nhóm.', s)

s = t(160, 22, 'Giống và khác', 14)
s += f'<circle cx="122" cy="104" r="64" fill="{LBLUE}" fill-opacity="0.55" stroke="{NAVY}" stroke-width="2.5"/>'
s += f'<circle cx="198" cy="104" r="64" fill="{YELLOW}" fill-opacity="0.55" stroke="{NAVY}" stroke-width="2.5"/>'
s += t(92, 98, 'Con', 12) + t(92, 116, 'thích ngọt', 10) + t(228, 98, 'Bố', 12) + t(228, 116, 'thích cay', 10)
s += t(160, 98, 'Giống', 11, GREEN) + t(160, 116, 'thích bơi', 10)
s += t(160, 192, 'Khác không phải là sai', 12, GREEN)
add('G17', 1, 'Hai vòng tròn giống – khác', 'Điều giống nhau ghi ở phần chung giữa hai vòng; điều khác nhau ghi hai bên.', s)

# ================= TUẦN 18 =================
s = t(160, 22, 'Việc to, cắt nhỏ', 14)
s += box(110, 36, 100, 34, ['Dọn góc đồ chơi'], PINK, 11) + arrow(160, 72, 160, 86, ORANGE, 3)
s += flow([['Sách', 'lên giá'], ['Xe vào', 'rổ xe'], ['Khối', 'vào hộp'], ['Lau', 'sàn']], 90, 56, 8, 312, 10, 10.5, [LBLUE, YELLOW, G, PUR])
s += t(160, 172, 'Làm xong bước nào, tích bước đó', 11, GREEN)
s += t(160, 192, 'Nghỉ 10 giây giữa các bước', 10.5, NAVY, '500')
add('T18', 1, 'Dải bước 4 ô', 'Việc to được chia thành 4 bước nhỏ. Làm và tích từng bước.', s)

s = t(160, 22, 'Chong chóng giấy', 14)
def heli(x, wing):
    return (f'<rect x="{x-8}" y="{110}" width="16" height="50" fill="{WHITE}" stroke="{NAVY}" stroke-width="2"/>'
            f'<path d="M{x} 110 L{x-6-wing*4} {110-wing*5} L{x-wing*4} {110-wing*5-6} L{x} 104z" fill="{LBLUE}" stroke="{NAVY}" stroke-width="2"/>'
            f'<path d="M{x} 110 L{x+6+wing*4} {110-wing*5} L{x+wing*4} {110-wing*5-6} L{x} 104z" fill="{YELLOW}" stroke="{NAVY}" stroke-width="2"/>'
            f'<rect x="{x-6}" y="154" width="12" height="8" rx="2" fill="{GRAY}" stroke="{NAVY}" stroke-width="1.5"/>')
s += heli(90, 8) + heli(230, 4)
s += t(90, 176, 'cánh 8 cm', 11) + t(230, 176, 'cánh 4 cm', 11)
s += t(160, 193, 'Cùng độ cao, thả 3 lần: cái nào rơi chậm hơn?', 10.5, GREEN)
add('K18', 1, 'Hai chong chóng giấy', 'Cắt đôi đầu trên làm 2 cánh, gấp ra hai phía, kẹp kẹp giấy ở chân. Một cái cánh dài, một cái cánh ngắn.', s)

s = t(160, 22, 'Thang can đảm nhỏ', 14)
s += f'<line x1="40" y1="180" x2="70" y2="36" stroke="{BROWN}" stroke-width="5"/><line x1="110" y1="180" x2="140" y2="36" stroke="{BROWN}" stroke-width="5"/>'
for i, (lab, c) in enumerate([('Nấc 1: thử món mới', G), ('Nấc 2: giơ tay hỏi cô', YELLOW), ('Nấc 3: nói "con không biết"', PINK)]):
    y = 150 - i*42; dx = (180 - y) * 30 / 144
    s += f'<line x1="{40+dx:.0f}" y1="{y}" x2="{110+dx:.0f}" y2="{y}" stroke="{BROWN}" stroke-width="5"/>'
    s += box(156, y-14, 156, 28, lab, c, 10)
s += t(160, 194, 'Can đảm: hơi sợ mà vẫn làm điều đúng', 10.5, GREEN)
add('G18', 1, 'Thang can đảm 3 nấc', 'Mỗi nấc là một việc can đảm nhỏ của con, từ dễ đến khó. Con chọn nấc của mình.', s)

# ================= TUẦN 19 =================
s = t(160, 22, 'Trước khi nói "xong"', 14)
for i, (q, c) in enumerate([('1. Làm đủ chưa?', LBLUE), ('2. Đọc to: chỗ nào nghe lạ?', YELLOW), ('3. Viết hoa đầu câu, dấu chấm cuối câu?', G)]):
    s += box(30, 40 + i*44, 260, 34, q, c, 11)
s += t(160, 190, 'Sửa bằng bút màu khác', 11, GREEN)
add('T19', 1, 'Ba câu hỏi tự kiểm', 'Trước khi nói "xong", con tự hỏi 3 câu và sửa bằng bút màu khác.', s)

s = t(160, 20, 'Đất nào giữ nước?', 14)
for i, (lab, fill, lvl) in enumerate([('Cát', SAND, 52), ('Đất vườn', BROWN, 22), ('Sỏi', LGRAY, 60)]):
    x = 30 + i*95
    s += f'<path d="M{x} 40 h70 l-26 40 v8 h-18 v-8z" fill="{fill}" stroke="{NAVY}" stroke-width="2"/>'
    s += f'<rect x="{x+10}" y="92" width="50" height="70" rx="4" fill="{WHITE}" stroke="{NAVY}" stroke-width="2"/>'
    s += f'<rect x="{x+12}" y="{160-lvl}" width="46" height="{lvl}" fill="{LBLUE}"/>'
    s += t(x+35, 176, lab, 11)
s += t(160, 193, 'Ví dụ: nước chảy ra càng ít, đất giữ nước càng nhiều', 10, GREEN)
add('K19', 1, 'Ba phễu, ba loại đất', 'Rót cùng một lượng nước vào ba phễu: cát, đất vườn, sỏi. So mực nước chảy xuống đáy chai.', s)

s = t(160, 24, 'Khen cụ thể', 14)
s += box(20, 48, 130, 70, ['"Giỏi quá!"'], LGRAY, 12) + box(170, 48, 130, 70, ['"Mẹ ném trúng', 'vì mẹ nhìn rổ', 'trước khi ném."'], G, 10.5)
s += t(85, 138, 'chung chung', 11, GRAY) + t(235, 138, 'nói rõ chỗ giỏi', 11, GREEN)
s += star(160, 168, 10)
s += t(160, 198, '"Bạn… giỏi ở chỗ…"', 12, NAVY)
add('G19', 1, 'Lời khen chung và lời khen cụ thể', 'Lời khen cụ thể nói rõ người kia giỏi ở chỗ nào.', s)

# ================= TUẦN 20 =================
s = t(160, 22, 'Giáo án 3 ô của con', 14)
s += flow([['Mở đầu', 'hỏi 1 câu'], ['Làm', 'cùng học trò'], ['Hỏi lại', '1 câu']], 56, 70, 14, 306, 14, 11, [YELLOW, LBLUE, G])
s += t(160, 160, 'Chuẩn bị để dạy giúp con hiểu bài kỹ hơn', 10.5, GREEN)
s += t(160, 182, 'Học trò: bố mẹ, ông bà, em nhỏ', 10.5, NAVY, '500')
add('T20', 1, 'Con làm thầy giáo', 'Con viết giáo án 3 ô: mở đầu, làm cùng học trò, hỏi lại.', s)

s = t(160, 20, 'Sổ quan sát kể gì?', 14)
s += f'<line x1="50" y1="168" x2="290" y2="168" stroke="{NAVY}" stroke-width="2.5"/><line x1="50" y1="40" x2="50" y2="168" stroke="{NAVY}" stroke-width="2.5"/>'
for i, (lab, n, c) in enumerate([('Nắng', 9, YELLOW), ('Mây', 6, LBLUE), ('Mưa', 4, BLUE), ('Không ghi', 2, LGRAY)]):
    x = 66 + i*56
    for k in range(n):
        s += f'<rect x="{x}" y="{156-k*12}" width="36" height="12" fill="{c}" stroke="{NAVY}" stroke-width="1.2"/>'
    s += t(x+18, 184, lab, 10)
s += t(250, 40, 'Ví dụ: mỗi ô là 1 ngày', 10, GRAY, '500')
add('K20', 1, 'Biểu đồ cột từ sổ quan sát', 'Mỗi loại một cột, mỗi ngày tô một ô. Số liệu trong hình chỉ là ví dụ.', s)

s = t(160, 22, 'Phiếu quà không cần mua', 13.5) + paper(70, 38, 180, 120)
s += t(160, 66, 'Tặng: bà', 11.5, NAVY, '700') + t(160, 92, 'Con sẽ: bóp vai 10 phút', 10.5) + t(160, 116, 'Lúc: tối thứ 7', 10.5)
s += t(160, 142, 'Người nhận ký: ……', 10, GRAY, '500') + heart(236, 52, 0.7)
s += t(160, 190, 'Quà là thời gian và việc làm của con', 10.5, GREEN)
add('G20', 1, 'Phiếu quà ba phần', 'Tặng ai, con sẽ làm gì, lúc nào. Người nhận ký khi con làm xong.', s)
