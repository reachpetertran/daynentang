# Hình minh họa và sơ đồ tuần 21–24 (phần mở rộng 3 "Bàn tay mùa hè")
from illus2 import *  # noqa: F401,F403

G = '#cfe6c4'
PUR = '#c9b6e8'

def hat(cx, cy, s=1, fill=YELLOW):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><ellipse cx="0" cy="6" rx="34" ry="8" fill="{fill}" stroke="{NAVY}" stroke-width="2.5"/>'
            f'<path d="M-18 6 q0 -26 18 -26 q18 0 18 26z" fill="{fill}" stroke="{NAVY}" stroke-width="2.5"/>'
            f'<path d="M-18 0 h36" stroke="{ORANGE}" stroke-width="4"/></g>')

def tree(cx, base, s=1):
    return (f'<g transform="translate({cx} {base}) scale({s})"><rect x="-6" y="-40" width="12" height="40" fill="{BROWN}" stroke="{NAVY}" stroke-width="2"/>'
            f'<circle cx="0" cy="-58" r="28" fill="{LGREEN}" stroke="{NAVY}" stroke-width="2.5"/></g>')

def ice(cx, cy, w):
    return f'<rect x="{cx-w/2}" y="{cy-w*0.8}" width="{w}" height="{w*0.8}" rx="5" fill="#e8f6ff" stroke="{BLUE}" stroke-width="2"/>'

def dish(cx, cy, w=70):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="7" fill="{WHITE}" stroke="{NAVY}" stroke-width="2"/>'

# ================= TUẦN 21 =================
s = t(160, 22, 'Bình nước: 4 mốc mỗi ngày', 13.5)
s += bottle(24, 40, 1.4)
for i, lab in enumerate([['Dậy'], ['Đi học', 'về'], ['Sau khi', 'chơi'], ['Bữa tối']]):
    x = 76 + i*60
    s += box(x, 40, 54, 36, lab, [YELLOW, LBLUE, G, PUR][i], 9.5)
    for d in range(3):
        s += f'<rect x="{x+12}" y="{84+d*24}" width="30" height="18" rx="3" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.5"/>'
    s += check(x+19, 94)
s += t(64, 104, 'T2', 10, GRAY, '600') + t(64, 128, 'T3', 10, GRAY, '600') + t(64, 152, 'T4', 10, GRAY, '600')
s += t(160, 190, 'Uống ở mốc, không chờ khát. Uống rồi tự tích', 10.5, GREEN)
add('T21', 1, 'Bảng 4 mốc uống nước', 'Mỗi ngày một hàng, mỗi mốc một ô: dậy, đi học về, sau khi chơi, bữa tối. Uống rồi con tự tích.', s)

s = t(160, 22, 'Nước bay đi đâu?', 14) + sun(276, 44, 12)
s += f'<rect x="60" y="54" width="70" height="8" rx="3" fill="{LGRAY}" stroke="{NAVY}" stroke-width="2"/>'
s += cup(68, 64, 54, 90, WHITE, 0.55) + cup(190, 64, 54, 90, WHITE, 0.4)
for k, yy in enumerate([104, 112, 118]):
    s += f'<line x1="244" y1="{yy}" x2="252" y2="{yy}" stroke="{RED}" stroke-width="2"/>' + t(262, yy+4, str(k), 9, RED, '600')
s += drop(98, 70, 0.8) + drop(112, 72, 0.7)
s += t(95, 172, 'đậy đĩa', 11) + t(217, 172, 'để hở', 11)
s += f'<path d="M210 58 q6 -10 0 -18 M222 58 q6 -10 0 -18" stroke="{GRAY}" stroke-width="2" fill="none" stroke-dasharray="3 3"/>'
s += t(160, 192, 'Mỗi tối vạch mực nước, ghi số ngày', 10.5, GREEN)
add('K21', 1, 'Hai cốc nước: đậy và hở', 'Hai cốc rót bằng nhau, chỉ đổi một thứ: một cốc đậy đĩa. Mỗi tối vạch mực nước. Giọt nước đọng dưới đĩa là hơi nước bị giữ lại.', s)

s = t(160, 22, '3 luật nước an toàn', 14)
s += box(14, 38, 94, 112, ['1', 'Có người lớn', 'đang nhìn', 'mới xuống nước'], LBLUE, 10.5)
s += box(113, 38, 94, 112, ['2', 'Không tự ra', 'ao, hồ, sông,', 'mương'], YELLOW, 10.5)
s += box(212, 38, 94, 112, ['3', 'Gọi to', 'Ném đồ nổi', 'Không xuống'], PINK, 10.5)
s += t(160, 176, 'Gọi – Ném – Không xuống', 13, RED)
s += t(160, 194, 'Học bơi và người lớn trông con vẫn là chính', 10, NAVY, '500')
add('G21', 1, 'Ba luật nước an toàn', 'Luật 1: có người lớn đang nhìn. Luật 2: không tự ra ao, hồ, sông, mương. Luật 3: thấy bạn đuối nước thì gọi to, ném đồ nổi, không xuống nước.', s)

# ================= TUẦN 22 =================
s = t(160, 22, 'Trước khi ra nắng: 3 thứ', 13.5) + paper(40, 34, 240, 130)
s += hat(92, 104, 0.9) + tree(160, 140, 0.8) + bottle(218, 70, 1.1)
s += t(92, 152, 'Mũ', 12) + t(160, 152, 'Bóng râm', 12) + t(229, 152, 'Nước', 12)
s += t(160, 186, 'Trưa nắng gắt: chơi trong nhà', 11, GREEN)
add('T22', 1, 'Thẻ 3 thứ treo ở cửa', 'Trước khi ra ngoài, con chạm từng ô: mũ, chỗ chơi có bóng râm, bình nước.', s)

s = t(160, 22, 'Giấy đen hay giấy trắng?', 14) + sun(160, 52, 13)
s += f'<rect x="30" y="96" width="110" height="60" rx="4" fill="#2a2a2a" stroke="{NAVY}" stroke-width="2"/>'
s += f'<rect x="180" y="96" width="110" height="60" rx="4" fill="{WHITE}" stroke="{NAVY}" stroke-width="2"/>'
s += dish(85, 128, 60) + ice(85, 126, 22) + dish(235, 128, 60) + ice(235, 126, 34)
s += arrow(140, 62, 96, 92, ORANGE, 2.5) + arrow(180, 62, 224, 92, ORANGE, 2.5)
s += t(85, 172, 'giấy đen', 11) + t(235, 172, 'giấy trắng', 11)
s += t(160, 192, 'Ví dụ sau 20 phút. Chỉ đổi một thứ: màu giấy', 10, GREEN)
add('K22', 1, 'Khối đá trên giấy đen và giấy trắng', 'Hai khối đá giống nhau ra nắng cùng lúc. Hình chỉ là ví dụ: nhà bạn ghi kết quả thật.', s)

s = t(160, 22, 'Hỏi trước khi mượn', 14)
s += flow([['Hỏi', '"Cho mình mượn', '… đến … nhé?"'], ['Chờ', 'nghe "được"', 'mới cầm'], ['Trả', 'đúng hẹn,', '"Cảm ơn"']], 46, 80, 12, 308, 12, 10.5, [LBLUE, YELLOW, G])
s += t(160, 156, 'Bạn nói "không"?', 11.5, NAVY)
s += t(160, 176, '"Ừ, để lúc khác" rồi chơi việc khác', 11, GREEN)
add('G22', 1, 'Ba bước Hỏi – Chờ – Trả', 'Hỏi rõ đồ gì và đến lúc nào, chờ người kia đồng ý, trả đúng hẹn. Bị từ chối thì nói "để lúc khác".', s)

# ================= TUẦN 23 =================
s = t(160, 22, 'Lịch một ngày hè', 14)
items = [('Dậy', YELLOW), ('Ăn sáng', SAND), ('Việc nhà', G), ('Đọc sách', LBLUE), ('Chơi chiều mát', LGREEN), ('Việc con chọn', PUR), ('Ngủ', LGRAY)]
for i, (lab, c) in enumerate(items):
    x = 10 + i*43
    s += box(x, 50, 39, 70, ['', ''], c, 9)
    words = lab.split(' ')
    for j, w in enumerate(words):
        s += t(x+19.5, 80 + j*13, w, 9)
s += f'<path d="M14 136 h292" stroke="{ORANGE}" stroke-width="3"/>' + arrow(290, 136, 306, 136, ORANGE, 3)
s += t(160, 160, 'Xong việc nào, lật thẻ đó', 11, GREEN)
s += t(160, 182, 'Một thẻ để trống: con tự chọn mỗi ngày', 10.5, NAVY, '500')
add('T23', 1, 'Dải thẻ lịch hè', 'Mỗi việc trong ngày một thẻ, xếp theo thứ tự. Làm xong thì lật thẻ. Thẻ "Việc con chọn" do con quyết.', s)

s = t(160, 22, 'Cầu phẳng và cầu gấp nếp', 13.5)
for bx, lab in ((20, 'A: phẳng'), (170, 'B: gấp nếp')):
    s += f'<rect x="{bx}" y="110" width="30" height="50" fill="{BROWN}" stroke="{NAVY}" stroke-width="2"/><rect x="{bx+100}" y="110" width="30" height="50" fill="{BROWN}" stroke="{NAVY}" stroke-width="2"/>'
    s += t(bx+65, 176, lab, 11)
s += f'<path d="M20 108 Q85 140 150 108" fill="none" stroke="{NAVY}" stroke-width="2.5"/>' + cup(70, 92, 30, 30, WHITE, 0.3)
zig = 'M170 106 ' + ' '.join(f'l{6.5} {-8 if k%2==0 else 8}' for k in range(20))
s += f'<path d="{zig}" fill="none" stroke="{NAVY}" stroke-width="2"/>' + cup(220, 68, 30, 30, WHITE, 0.7)
s += t(160, 194, 'Đổ từng thìa nước, đếm đến khi cầu võng chạm bàn', 10, GREEN)
add('K23', 1, 'Hai cầu giấy', 'Cùng một tờ A4: cầu A để phẳng, cầu B gấp nếp như quạt. Đặt cốc giữa cầu, đổ từng thìa nước và đếm.', s)

s = t(160, 22, 'Điều con nhớ về lớp 2', 13.5)
s += box(14, 40, 94, 100, ['Một điều', 'vui', '', ''], YELLOW, 11) + face(61, 116, 14, 'vui')
s += box(113, 40, 94, 100, ['Một điều', 'con học được', '', ''], LBLUE, 11) + star(160, 116, 14)
s += box(212, 40, 94, 100, ['Một người', 'con muốn', 'cảm ơn', ''], PINK, 11) + heart(259, 124, 1.4)
s += t(160, 166, 'Vui và tiếc cùng lúc cũng được', 11, GREEN)
s += t(160, 186, 'Kết thúc rồi lại bắt đầu', 10.5, NAVY, '500')
add('G23', 1, 'Trang 3 ô cuối năm học', 'Một điều vui, một điều con học được, một người con muốn cảm ơn ở lớp 2.', s)

# ================= TUẦN 24 =================
s = t(160, 22, 'Thẻ ngủ mùa hè', 14)
s += flow([['Tắm'], ['Đánh', 'răng'], ['Đọc', 'truyện'], ['Tắt đèn']], 40, 44, 14, 306, 12, 10.5, [LBLUE, WHITE, YELLOW, PUR])
for d in range(7):
    x = 30 + d*38
    s += f'<rect x="{x}" y="104" width="30" height="30" rx="4" fill="{G if d < 5 else WHITE}" stroke="{NAVY}" stroke-width="1.5"/>'
    s += t(x+15, 150, ['T2','T3','T4','T5','T6','T7','CN'][d], 9.5, GRAY, '600')
s += t(160, 174, 'Ngủ đúng giờ tối qua: sáng tô một ô', 10.5, GREEN)
s += t(160, 192, 'Tắt màn hình 1 giờ trước khi ngủ', 10, NAVY, '500')
add('T24', 1, 'Thẻ ngủ 7 ô và 3 việc trước khi ngủ', 'Mỗi sáng, ngủ đúng giờ tối qua thì con tô một ô. Hình chỉ là ví dụ.', s)

s = t(160, 22, 'Mái che cho khối đá', 14) + sun(40, 46, 12)
s += dish(90, 150, 70) + ice(90, 148, 24)
s += f'<line x1="208" y1="150" x2="214" y2="92" stroke="{BROWN}" stroke-width="3"/><line x1="268" y1="150" x2="262" y2="92" stroke="{BROWN}" stroke-width="3"/>'
s += f'<path d="M196 94 h84 l-8 -10 h-68z" fill="{LGRAY}" stroke="{NAVY}" stroke-width="2"/>'
s += dish(238, 150, 70) + ice(238, 148, 36)
s += f'<path d="M198 96 L218 150 L258 150 L278 96" fill="{NAVY}" opacity=".08"/>'
s += t(90, 176, 'ngoài nắng', 11) + t(238, 176, 'dưới mái che', 11)
s += t(160, 194, 'Vẽ trước – làm – thử – sửa một chỗ', 10.5, GREEN)
add('K24', 1, 'Khối đá ngoài nắng và dưới mái che', 'Con vẽ thiết kế, dựng mái che từ đồ có sẵn, rồi so 2 khối đá sau 10 và 20 phút. Hình chỉ là ví dụ.', s)

s = t(160, 22, 'Bàn tay mùa hè', 14)
fingers = [('Nước', 108, 150, -58, LBLUE), ('Mũ', 122, 120, -12, YELLOW), ('Ngủ', 152, 118, -3, PUR), ('Sổ', 182, 118, 5, G), ('Hỏi', 210, 122, 14, PINK)]
for lab, bx, by, rot, c in fingers:
    s += (f'<g transform="rotate({rot} {bx} {by})"><rect x="{bx-13}" y="{by-64}" width="26" height="72" rx="13" fill="{c}" stroke="{NAVY}" stroke-width="2.5"/>'
          + t(bx, by-34, lab, 9.5) + '</g>')
s += f'<rect x="100" y="112" width="124" height="64" rx="28" fill="{WHITE}" stroke="{NAVY}" stroke-width="2.5"/>'
s += sun(162, 144, 11)
s += t(160, 192, 'Mỗi ngón một thói quen mang vào hè', 10.5, GREEN)
add('G24', 1, 'Bàn tay mùa hè', 'Vẽ quanh bàn tay con, mỗi ngón ghi một thói quen mang vào hè. Các chữ trong hình chỉ là ví dụ.', s)
