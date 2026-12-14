# Hình minh họa và sơ đồ tuần 13–16 (phần mở rộng "Bàn tay đi xa")
from illus2 import *  # noqa: F401,F403

G = '#cfe6c4'
PUR = '#c9b6e8'

# ================= TUẦN 13 =================
s = t(160, 24, 'Túi đồ đi chơi: nghĩ trước, xếp sau', 13.5)
s += flow([['Đi đâu?', 'Làm gì?'], ['Cần gì?', 'Vẽ ra'], ['Xếp,', 'tích ô'], ['Về nhà:', 'thiếu gì?']], 62, 70, 8, 312, 10, 11,
          [LBLUE, YELLOW, G, PUR])
s += t(160, 166, 'Con tự xếp, bố mẹ chỉ hỏi "còn thiếu gì không?"', 11, GREEN)
add('T13', 1, 'Bốn bước tự xếp túi', 'Con nghĩ mình đi đâu, vẽ danh sách đồ cần, tự xếp và tích từng món, về nhà xem thiếu gì.', s)

s = t(160, 24, 'Điện thoại cốc giấy', 14)
s += cup(44, 92, 40, 50, WHITE) + cup(236, 92, 40, 50, WHITE)
s += f'<line x1="84" y1="117" x2="236" y2="117" stroke="{BROWN}" stroke-width="2.5"/>'
s += t(64, 166, 'nói vào đây', 11) + t(256, 166, 'áp tai nghe', 11)
s += t(160, 106, 'dây căng: nghe rõ', 11, GREEN) + t(160, 140, 'dây chùng: nghe nhỏ', 11, RED)
s += t(160, 192, 'Tiếng nói làm đáy cốc rung, dây truyền rung sang cốc kia', 10, GRAY, '500')
add('K13', 1, 'Điện thoại cốc giấy', 'Tiếng nói làm đáy cốc rung. Sợi dây căng truyền rung động sang cốc bên kia.', s)

s = t(160, 24, 'Đến lượt ai?', 14)
s += box(20, 52, 130, 74, ['Đồng hồ cát', 'hoặc đếm 1→20'], YELLOW, 11.5) + box(170, 52, 130, 74, ['Hết giờ:', '"Đến lượt em/anh"'], G, 11.5)
s += arrow(152, 89, 168, 89, ORANGE, 3)
s += t(160, 156, 'Chờ lượt khó, nên có tín hiệu rõ', 11.5, GREEN) + t(160, 178, 'Người chờ được làm "trọng tài đếm"', 11, NAVY, '500')
add('G13', 1, 'Thay phiên bằng tín hiệu rõ', 'Đồng hồ cát hoặc đếm to giúp hai anh em biết khi nào đến lượt mình.', s)

# ================= TUẦN 14 =================
s = t(160, 24, '1 phút dài bao lâu?', 14)
for i, (lab, c) in enumerate([('Con đoán', YELLOW), ('Đồng hồ', LBLUE), ('Chênh', G)]):
    s += box(22 + i*100, 56, 80, 56, [lab, '… giây'], c, 11.5)
s += t(160, 146, 'Đoán → đo → so → đoán lại', 12, ORANGE)
s += t(160, 172, 'Lần sau thường đoán gần hơn', 11, GREEN)
add('T14', 1, 'Đoán thời gian rồi đo', 'Con đoán một việc mất bao lâu, đo bằng đồng hồ, so và đoán lại.', s)

s = t(160, 22, 'Tan hay không tan?', 14)
for i, (lab, wet) in enumerate([('Đường', True), ('Muối', True), ('Cát', False), ('Dầu ăn', False)]):
    x = 28 + i*72
    s += cup(x, 60, 40, 56, LBLUE, 0.7) + t(x+20, 136, lab, 11)
    if lab == 'Cát': s += f'<path d="M{x+6} {108} L{x+34} {108} L{x+35} {115} L{x+5} {115} Z" fill="{BROWN}"/>'
    if lab == 'Dầu ăn': s += f'<rect x="{x+3}" y="77" width="34" height="6" fill="{YELLOW}"/>'
    s += t(x+20, 158, 'tan' if wet else 'không tan', 10.5, GREEN if wet else RED)
s += t(160, 186, 'Ghi kết quả vào bảng 2 cột', 11, NAVY, '500')
add('K14', 1, 'Bốn cốc nước, bốn thứ', 'Thả đường, muối, cát, dầu ăn vào bốn cốc nước, khuấy và xem cái nào tan.', s)

s = t(160, 24, 'Ai đang cần giúp?', 14)
s += flow([['Nhìn', 'thấy'], ['Hỏi', 'trước'], ['Giúp', 'vừa sức'], ['Hỏi lại:', 'ổn chưa?']], 60, 74, 8, 312, 10, 11,
          [LBLUE, YELLOW, G, PINK])
s += t(160, 166, '"Con giúp được không ạ?"', 12, GREEN)
add('G14', 1, 'Bốn bước giúp người', 'Nhìn thấy người cần giúp, hỏi trước, giúp vừa sức mình, rồi hỏi lại xem đã ổn chưa.', s)

# ================= TUẦN 15 =================
s = t(160, 24, 'Cần hay muốn?', 14)
s += box(20, 48, 130, 112, ['CẦN', '', 'không có thì', 'khó sống khỏe:', 'cơm, nước, áo ấm'], G, 11)
s += box(170, 48, 130, 112, ['MUỐN', '', 'có thì vui,', 'không có vẫn ổn:', 'kẹo, đồ chơi mới'], YELLOW, 11)
s += t(160, 184, 'Muốn không xấu, chỉ cần chờ và chọn', 11, NAVY, '500')
add('T15', 1, 'Hai rổ: cần và muốn', 'Con chia tranh đồ vật vào hai rổ: cần và muốn.', s)

s = t(160, 22, 'Không khí có thật không?', 14)
s += basin(60, 108, 200, 58)
s += f'<rect x="130" y="62" width="60" height="78" rx="6" fill="none" stroke="{NAVY}" stroke-width="3"/>'
s += f'<rect x="138" y="64" width="44" height="18" fill="{WHITE}" stroke="{NAVY}" stroke-width="2"/>' + t(160, 77, 'giấy', 10)
s += t(160, 50, 'úp cốc thẳng xuống', 11, ORANGE)
s += t(160, 188, 'Giấy vẫn khô: không khí trong cốc giữ chỗ', 10.5, GREEN)
add('K15', 1, 'Cốc úp, giấy khô', 'Nhét giấy vào đáy cốc, úp thẳng cốc xuống chậu nước. Không khí trong cốc giữ giấy khô.', s)

s = t(160, 24, 'Rác nhà mình đi đâu?', 14)
s += box(14, 52, 92, 92, ['Tái chế', 'được', '', 'chai, giấy,', 'lon'], LBLUE, 10.5)
s += box(114, 52, 92, 92, ['Thức ăn', 'thừa', '', 'vỏ rau,', 'vỏ trái cây'], G, 10.5)
s += box(214, 52, 92, 92, ['Rác', 'khác', '', 'tã, túi bẩn,', 'giấy ăn'], LGRAY, 10.5)
s += t(160, 172, 'Ba nhóm theo Luật Bảo vệ môi trường 2020', 10.5, NAVY, '500')
s += t(160, 192, 'Cách gom cụ thể: hỏi tổ dân phố nơi mình ở', 10, GRAY, '500')
add('G15', 1, 'Ba nhóm rác sinh hoạt', 'Rác có thể tái chế, chất thải thực phẩm và rác khác. Cách gom và giờ thu khác nhau theo địa phương.', s)

# ================= TUẦN 16 =================
s = t(160, 22, 'Kế hoạch sáng Chủ nhật của con', 13.5)
for i, (lab, c) in enumerate([('Ngón cái', 'tự làm 1 việc'), ('Ngón trỏ', 'đích: …'), ('Ngón giữa', 'việc chính trước'),
                              ('Ngón áp út', 'hỏi ý cả nhà'), ('Ngón út', 'nghỉ, uống nước')]):
    y = 40 + i*30
    s += box(30, y, 96, 24, lab, YELLOW, 10.5) + arrow(128, y+12, 144, y+12, ORANGE, 2.5) + box(146, y, 144, 24, c, WHITE, 10.5)
add('T16', 1, 'Kế hoạch theo bàn tay', 'Con dùng năm ngón tay để lập kế hoạch một buổi sáng: mỗi ngón một câu hỏi.', s)

s = t(160, 22, 'Đổi một thứ, giữ các thứ khác', 13.5)
s += box(20, 46, 130, 100, ['Lần 1', '', 'dốc 1 quyển sách', 'cùng xe, thả tay'], LBLUE, 11)
s += box(170, 46, 130, 100, ['Lần 2', '', 'chỉ đổi: dốc', '2 quyển → xa hơn?'], G, 11)
s += arrow(152, 96, 168, 96, ORANGE, 3)
s += t(160, 172, 'Đổi nhiều thứ cùng lúc thì không biết vì sao', 10.5, RED, '500')
add('K16', 1, 'Thử công bằng', 'Muốn biết điều gì làm kết quả thay đổi, mỗi lần chỉ đổi một thứ.', s)

s = t(160, 24, 'Thư cảm ơn', 14) + paper(105, 40, 110, 130)
s += t(160, 66, 'Gửi …,', 11, NAVY, '700', 'middle') + t(160, 90, 'Cảm ơn vì…', 10.5) + t(160, 112, 'Con nhớ lần…', 10.5) + t(160, 134, 'Con hứa…', 10.5)
s += heart(160, 156, 0.8)
s += t(160, 192, 'Con vẽ, bố mẹ viết hộ chữ nếu cần', 10.5, GREEN)
add('G16', 1, 'Lá thư cảm ơn ba phần', 'Cảm ơn vì điều gì, nhớ một lần cụ thể, và một lời hứa nhỏ.', s)
