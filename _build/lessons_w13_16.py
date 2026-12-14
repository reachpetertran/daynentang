import illus4  # noqa: F401  (tạo hình tuần 13–16 trước khi dựng trang)
from lessons import lesson, sec, JOURNAL

# Phần mở rộng "Bàn tay đi xa" (tuần 13–16), soạn 10/12/2026, bản chưa dạy thử.
# Sau Lễ Bàn tay nền tảng (tuần 12), con mang năm ngón tay ra ngoài: đi chơi, tiền, đồ chung, người khác.

U = '/khoa-hoc/gia-dinh-2-8/'
def url(w, slug): return f'{U}tuan-{w}/{slug}/'
HARVARD = '<a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Harvard Center on the Developing Child</a>'
WATER = '<a href="https://www.cpsc.gov/Newsroom/News-Releases/2012/In-Home-Danger-CPSC-Warns-of-Children-Drowning-in-Bathtubs-Bath-Seats-and-Buckets-More-than-400-deaths-estimated-over-a-five-year-period/">CPSC, Hoa Kỳ</a>'
NGSS_SOUND = '<a href="https://www.nextgenscience.org/pe/1-ps4-1-waves-and-their-applications-technologies-information-transfer">NGSS 1-PS4-1</a>'
NGSS_MAT = '<a href="https://www2.cde.ca.gov/cacs/id/web/28998">NGSS 2-PS1-1 (bản của bang California)</a>'
CASEL = '<a href="https://casel.org/what-is-sel/">CASEL</a>'
HELP06 = '<a href="https://pubmed.ncbi.nlm.nih.gov/16513986/">Warneken &amp; Tomasello 2006, <em>Science</em></a>'
HELP08 = '<a href="https://scholars.duke.edu/publication/1458228">Warneken &amp; Tomasello 2008, <em>Developmental Psychology</em></a>'
CFPB = '<a href="https://www.consumerfinance.gov/consumer-tools/money-as-you-grow/young-children/">Money as You Grow – trẻ nhỏ (CFPB, Hoa Kỳ)</a>'
BALLOON = '<a href="https://www.cpsc.gov/Newsroom/News-Releases/2023/CPSC-Reminds-Early-Holiday-Shoppers-to-Follow-These-Top-Safety-Tips">CPSC 2023</a>'
BVMT = '<a href="https://sotnmt.baria-vungtau.gov.vn/FileUpload/vbpq/BO.NHAN.DIEN.pdf">tài liệu hướng dẫn của Sở TN&amp;MT Bà Rịa – Vũng Tàu theo Văn bản 9368/BTNMT-KSONMT</a>'
PLH = '<a href="https://www.who.int/teams/social-determinants-of-health/parenting-for-lifelong-health">Parenting for Lifelong Health</a>'
SMALL = 'Mọi vật trong tầm với của con nhỏ phải to hơn lõi giấy vệ sinh.'

L = {
 't13': (13, 't13-tu-xep-tui-di-choi', 'T13', 'Tự xếp túi đi chơi'),
 'k13': (13, 'k13-dien-thoai-coc-giay', 'K13', 'Điện thoại cốc giấy'),
 'g13': (13, 'g13-thay-phien', 'G13', 'Đến lượt ai? Thay phiên vui vẻ'),
 't14': (14, 't14-mot-phut-dai-bao-lau', 'T14', 'Một phút dài bao lâu?'),
 'k14': (14, 'k14-tan-hay-khong-tan', 'K14', 'Tan hay không tan?'),
 'g14': (14, 'g14-ai-dang-can-giup', 'G14', 'Ai đang cần giúp?'),
 't15': (15, 't15-can-hay-muon', 'T15', 'Cần hay muốn?'),
 'k15': (15, 'k15-khong-khi-co-that-khong', 'K15', 'Không khí có thật không?'),
 'g15': (15, 'g15-rac-nha-minh-di-dau', 'G15', 'Rác nhà mình đi đâu?'),
 't16': (16, 't16-ke-hoach-theo-ban-tay', 'T16', 'Kế hoạch theo bàn tay'),
 'k16': (16, 'k16-thu-cong-bang', 'K16', 'Thử công bằng: mỗi lần đổi một thứ'),
 'g16': (16, 'g16-thu-cam-on', 'G16', 'Thư cảm ơn và nhìn lại 16 tuần'),
}
ORDER = ['t13','k13','g13','t14','k14','g14','t15','k15','g15','t16','k16','g16']
def link(k):
    w, slug, code, title = L[k]; return (url(w, slug), f'{code} – {title}')
def make(k, desc, meta, sections):
    w, slug, code, title = L[k]; i = ORDER.index(k)
    prev = link(ORDER[i-1]) if i else (U + 'tuan-12/g12-on-gia-tri-va-uoc-nguyen/', 'G12 – Ôn giá trị và ước nguyện')
    nxt = link(ORDER[i+1]) if i < len(ORDER)-1 else (U + 'tuan-17/t17-so-quan-sat-2-phut/', 'T17 – Sổ quan sát 2 phút mỗi tối')
    lesson(slug, code, title, '', desc, meta, sections, prev=prev, nxt=nxt, week=w, draft=True)
def mom(need, steps, notes):
    li = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in steps)
    nt = ''.join(f'<p><strong>{a}</strong> {b}</p>' for a, b in notes)
    return f'<div class="mom"><p><em>Mẹ chỉ cần: {need}</em></p><ol>{li}</ol>{nt}</div>'
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def lb(label, text): return f'<span class="label">[{label}]</span> {text}'
EXT = lb('Đánh giá chuyên môn', 'Tuần 13–16 là phần mở rộng "Bàn tay đi xa" do daynentang.com soạn thêm sau 12 tuần chính, để con dùng năm thói quen ở những việc mới. Chưa dạy thử.')

# =================== TUẦN 13 ===================
make('t13', 'Bài thói quen tuần 13: con tự xếp túi đi chơi theo danh sách tự vẽ. Ngón cái (tự làm) và ngón trỏ (nhìn đích) cùng làm việc.',
 ['Mạch A – Thói quen (Ngón cái + Ngón trỏ)', 'Tuần 13, buổi 1', '20–25 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> tự vẽ danh sách 5–6 món cần mang cho một chuyến đi, tự xếp túi và tích từng món; làm ít nhất 2 lần trong tuần.',
   '<strong>Con nhỏ:</strong> tự cho 2 món của mình (bình nước, mũ) vào túi khi được đưa tận tay.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['1 ba lô nhỏ của con và 1 túi vải nhỏ cho con nhỏ.', 'Giấy, bút sáp, băng dính.', 'Một chuyến đi thật trong tuần: ra công viên, sang nhà ông bà, đi chợ.'])),
 sec(3,'Mở đầu (2 phút)', '<p>Giơ ngón cái và ngón trỏ thành hình chữ L: "Ngón trỏ chỉ chỗ mình sắp đi. Ngón cái nói: con tự chuẩn bị được!"</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15–20 phút)</h3>' + ol([
   '<strong>Nhìn đích:</strong> con nói mình sắp đi đâu, làm gì, trời nắng hay mưa.',
   '<strong>Nghĩ trước:</strong> con tự nghĩ cần mang gì. Bố mẹ chỉ hỏi: "Nếu khát thì sao? Nếu trời mưa thì sao?" Không đọc danh sách hộ.',
   '<strong>Vẽ danh sách:</strong> mỗi món một hình nhỏ, có ô vuông bên cạnh để tích.',
   '<strong>Xếp và tích:</strong> con tự xếp túi, cho món nào thì tích ô đó.',
   '<strong>Về nhà:</strong> con xem có món nào thiếu hoặc mang thừa, sửa lại danh sách. Dán danh sách lên cửa để dùng lần sau.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Đưa con bình nước: "Con cho vào túi nhé." Rồi đến mũ.', 'Khen cụ thể: "Con tự cho bình nước vào túi rồi."'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Món nào con suýt quên?', 'Đi chỗ khác (đi bơi, đi học thêm) thì danh sách đổi thế nào?', 'Nếu quên một món, mình làm gì? (xoay xở, lần sau thêm vào danh sách)'])),
 sec(6,'An toàn', ul(['Túi con tự mang không quá nặng; đồ nặng bố mẹ mang.', 'Thuốc, kéo, bật lửa không để trong túi của con.', SMALL])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('ba lô của con, giấy bút, một chuyến đi ngắn. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Hình chữ L bằng hai ngón tay.'),
   ('Phút 2–12 – Danh sách.', 'Con lớn nói nơi sẽ đi, vẽ danh sách. Mẹ chỉ hỏi, không nhắc món.'),
   ('Phút 12–18 – Xếp túi.', 'Con lớn xếp và tích; con nhỏ cho bình nước vào túi.'),
   ('Phút 18–20 – Dán danh sách.', 'Dán lên cửa.')], [
   ('Để con quên một lần:', 'nếu con quên món không quan trọng (khăn giấy), cứ để con tự thấy. Thiếu một chút là bài học tốt hơn lời nhắc.'),
   ('Nhắn bố 1 câu:', 'món con suýt quên.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi lần ra ngoài trong tuần:</strong> con tự xếp túi theo danh sách.', '<strong>Sau 1 tuần:</strong> đếm số lần con tự xếp. Mục tiêu: 2 lần.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{HARVARD} có bộ hoạt động luyện chức năng điều hành (lập kế hoạch, ghi nhớ, tự kiểm) theo từng lứa tuổi, gồm trẻ 5–7 tuổi.'),
   lb('Đánh giá chuyên môn', 'Danh sách tự vẽ và bốn bước "nhìn đích – nghĩ trước – xếp – xem lại" do daynentang.com thiết kế.'), EXT]))
])

make('k13', 'Bài khoa học tuần 13: điện thoại cốc giấy. Con tìm ra âm thanh là rung động, và dây căng truyền tiếng rõ hơn dây chùng.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 13, buổi 2', '25 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> làm điện thoại cốc giấy, đoán rồi thử dây căng và dây chùng, và nói được "tiếng nói làm cốc rung".',
   '<strong>Con nhỏ:</strong> đặt tay lên cổ mình khi kêu "aaa" và nói "rung".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['2 cốc giấy, 1 sợi dây len hoặc chỉ to dài 3–5 mét.', 'Bố mẹ dùng tăm hoặc đinh nhỏ chọc lỗ ở đáy cốc (con không cầm đinh).', 'Luồn dây qua lỗ, thắt nút to bên trong cốc.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Con đặt tay lên cổ rồi nói thật to." Hỏi: "Tay con thấy gì?" Chờ con trả lời.</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20 phút)</h3>' + ol([
   '<strong>Quan sát:</strong> con nói thì thầm từ đầu phòng bên này, bố mẹ đứng xa có nghe rõ không.',
   '<strong>Đoán:</strong> "Nếu nói vào cốc, đầu kia áp tai nghe, sẽ rõ hơn hay nhỏ hơn?"',
   '<strong>Thử 1:</strong> kéo dây thật căng, nói thì thầm vào cốc. Đổi người nghe.',
   '<strong>Thử 2:</strong> để dây chùng xuống, nói đúng câu đó. Thử 3: một người chạm tay giữ giữa dây.',
   '<strong>Kể lại:</strong> lần nào nghe rõ nhất? Theo sơ đồ: tiếng nói làm đáy cốc rung, dây căng truyền rung sang cốc kia.']) +
   '<h3>Con nhỏ (5–10 phút)</h3>' + ol(['Con nhỏ đặt tay lên cổ bố mẹ, rồi lên cổ mình, kêu "aaa".', 'Con áp tai vào cốc, nghe anh gọi tên mình.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vì sao dây chùng thì nghe nhỏ?', 'Khi con chạm tay giữ dây, chuyện gì xảy ra? Vì sao?', 'Con biết đồ vật nào khác kêu được nhờ rung? (trống, dây đàn, chuông)'])),
 sec(6,'An toàn', ul(['Dây dài có thể quấn cổ trẻ nhỏ: chỉ chơi khi có người lớn, cuộn dây cất lên cao ngay sau buổi.', 'Bố mẹ chọc lỗ cốc; cất tăm, đinh trước khi gọi con nhỏ lại.',
   'Không chạy khi đang cầm dây căng; không kéo dây ngang lối đi hay cầu thang.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('2 cốc giấy, 1 sợi dây len 3–5 m. Tổng 20 phút.', [
   ('Trước buổi – Làm điện thoại.', 'Mẹ chọc lỗ, luồn dây, thắt nút.'),
   ('Phút 0–3 – Mở đầu.', 'Cả ba đặt tay lên cổ, nói to.'),
   ('Phút 3–15 – Thử.', 'Con lớn thử dây căng, dây chùng, chạm tay giữa dây. Con nhỏ nghe anh gọi tên.'),
   ('Phút 15–20 – Kể lại và cất dây.', 'Con lớn kể lần nào rõ nhất. Cuộn dây cất lên cao.')], [
   ('Nếu không nghe rõ:', 'thường do dây chưa căng hoặc dây chạm vào đồ vật. Đây là kết quả đáng ghi, không phải thất bại.'),
   ('Nhắn bố 1 câu:', 'câu thì thầm con nghe được qua cốc.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con tìm 3 đồ trong nhà kêu được nhờ rung (dây chun, nắp nồi, thước kẻ đặt mép bàn).', '<strong>Sau 1 tuần:</strong> con thử dây dài hơn hoặc cốc nhựa và kể khác gì.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn khoa học lớp 1 của Mỹ yêu cầu trẻ lập kế hoạch và tiến hành điều tra để có bằng chứng rằng vật rung tạo ra âm thanh và âm thanh làm vật rung ({NGSS_SOUND}).'),
   lb('Đánh giá chuyên môn', 'Điện thoại cốc giấy và ba lần thử (căng, chùng, chạm giữa dây) là hoạt động phổ biến, được daynentang.com viết lại cho gia đình.'), EXT]))
])

make('g13', 'Bài giá trị tuần 13: thay phiên vui vẻ. Anh em dùng đồng hồ cát hoặc đếm to để biết khi nào đến lượt mình.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 13, buổi 3', '15–20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> dùng câu "Đến lượt em/anh" khi hết giờ, và tự đề nghị thay phiên ít nhất 2 lần trong tuần.',
   '<strong>Con nhỏ:</strong> chờ đến lượt trong khi anh đếm từ 1 đến 20, có bố mẹ ngồi cạnh.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['1 món đồ chơi cả hai con đều thích (xe, bóng to, bộ xếp hình to).', 'Đồng hồ cát hoặc đồng hồ bấm giờ; không có thì đếm to.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Khi hai người cùng muốn một món, nhà mình có thể giành, khóc, hoặc… thay phiên. Hôm nay mình tập cách thứ ba."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (12–15 phút)</h3>' + ol([
   'Diễn kịch ngắn: bố mẹ giả vờ giành một chiếc bút. Hỏi con: "Hai người thấy thế nào? Có cách nào khác không?"',
   'Giới thiệu tín hiệu: lật đồng hồ cát (hoặc đếm to 1→20). Hết giờ thì nói "Đến lượt em/anh" và trao đồ.',
   'Chơi thật 3 vòng với em. Người đang chờ làm "trọng tài đếm" để đỡ sốt ruột.',
   'Đổi vai: con lớn chờ, em chơi trước. Hỏi con: "Chờ khó hay dễ? Đếm giúp con thấy thế nào?"']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Bố mẹ ngồi cạnh, cùng con đếm ngón tay trong lúc chờ.', 'Đến lượt, anh trao đồ: "Đến lượt em." Con nhỏ nói hoặc gật "cảm ơn".'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Lúc nào con thấy khó chờ nhất?', 'Ngoài đồ chơi, nhà mình còn thay phiên việc gì? (chọn truyện, ngồi ghế đầu)', 'Nếu em chưa biết đếm, con giúp em chờ thế nào?'])),
 sec(6,'An toàn', ul(['Bé 2 tuổi chưa tự chờ lâu được: giữ lượt ngắn (khoảng 20 giây) và có bố mẹ ở cạnh.', 'Nếu hai con xô đẩy, tạm cất món đồ, cho cả hai bình tĩnh rồi thử lại; không phạt đánh.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('1 món đồ chơi chung, đồng hồ cát hoặc đếm to. Tổng 15 phút.', [
   ('Phút 0–3 – Mở đầu.', 'Mẹ kể: "Hai bạn cùng muốn một món…"'),
   ('Phút 3–12 – Thay phiên.', 'Ba vòng, lượt 20 giây. Người chờ đếm to.'),
   ('Phút 12–15 – Kết thúc.', 'Hỏi con lớn: "Chờ khó hay dễ?"')], [
   ('Khen ngay khi thấy:', '"Con trao xe cho em khi hết giờ, em cười rồi kìa."'),
   ('Nhắn bố 1 câu:', 'lần con tự đề nghị thay phiên.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi ngày:</strong> khi hai con giành đồ, bố mẹ chỉ hỏi "Mình dùng cách nào?" và chờ con chọn.', '<strong>Sau 1 tuần:</strong> đếm số lần con tự đề nghị thay phiên. Mục tiêu: 2 lần.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} xếp kỹ năng quan hệ (hợp tác, giải quyết bất đồng) là một trong năm nhóm năng lực cảm xúc – xã hội.'),
   lb('Suy luận', 'Tín hiệu rõ (đồng hồ cát, đếm to) giúp trẻ nhỏ chờ dễ hơn vì trẻ chưa ước lượng được thời gian; đây là suy luận từ kinh nghiệm, chưa có nghiên cứu riêng cho trò này.'),
   lb('Đánh giá chuyên môn', 'Vai "trọng tài đếm" do daynentang.com thiết kế.'), EXT]))
])

# =================== TUẦN 14 ===================
make('t14', 'Bài thói quen tuần 14: một phút dài bao lâu? Con đoán thời gian của việc hằng ngày, đo bằng đồng hồ và đoán lại.',
 ['Mạch A – Thói quen (Ngón trỏ + Ngón giữa)', 'Tuần 14, buổi 1', '20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> đoán thời gian của 3 việc hằng ngày, đo, so sánh và đoán lần hai gần hơn lần đầu ở ít nhất 2 việc.',
   '<strong>Con nhỏ:</strong> chờ hết một bài hát ngắn rồi mới bắt đầu việc tiếp theo.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Đồng hồ bấm giờ (đồng hồ bếp hoặc điện thoại của bố mẹ, con không cầm máy).', 'Giấy kẻ bảng 3 cột: Con đoán – Đồng hồ đo – Chênh bao nhiêu.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Nhắm mắt lại. Khi nào con nghĩ đủ một phút thì giơ tay." Bố mẹ bấm giờ và cho con biết thật sự là bao nhiêu giây.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   'Chọn 3 việc thật: đánh răng, mặc đồ đi học, cất đồ chơi.',
   'Con đoán mỗi việc mất bao lâu, ghi vào cột "Con đoán".',
   'Làm thật, bố mẹ bấm giờ. Ghi cột "Đồng hồ đo" và tính chênh lệch.',
   'Ngày hôm sau đoán lại rồi đo lại. Lần hai gần hơn không?',
   'Dùng kết quả: "Mặc đồ mất 6 phút, vậy 6 giờ 40 phải bắt đầu mặc đồ để kịp đi lúc 6 giờ 50."']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Hát một bài ngắn cùng con: "Hết bài hát mình cất đồ chơi."', 'Hết bài thì cùng cất.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Việc nào lâu hơn con nghĩ? Việc nào nhanh hơn?', 'Làm gì để buổi sáng bớt vội?', 'Khi chơi vui, thời gian trôi nhanh hay chậm? Khi chờ thì sao?'])),
 sec(6,'An toàn', ul(['Không biến bài này thành cuộc đua tốc độ: đánh răng nhanh quá là đánh không sạch.', 'Bố mẹ giữ điện thoại; con chỉ xem số, không dùng máy.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('đồng hồ bấm giờ, 1 tờ giấy kẻ 3 cột. Tổng 20 phút, chia làm 2 ngày.', [
   ('Ngày 1, phút 0–3 – Mở đầu.', 'Trò nhắm mắt đoán một phút.'),
   ('Ngày 1, phút 3–15 – Đoán và đo.', 'Con lớn đoán rồi đo 2–3 việc trong buổi tối.'),
   ('Ngày 2 – Đoán lại.', 'Sáng hôm sau, đoán lại một việc rồi đo.'),
   ('Cuối buổi – Dùng kết quả.', 'Cùng con chọn giờ bắt đầu mặc đồ.')], [
   ('Giữ nhẹ:', 'đoán sai nhiều là bình thường. Mục tiêu là đoán gần hơn, không phải nhanh hơn.'),
   ('Nhắn bố 1 câu:', 'việc nào con đoán sai nhiều nhất.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> đoán lại một việc rồi đo.', '<strong>Sau 1 tuần:</strong> con tự nói "con cần mấy phút" trước khi bắt đầu một việc.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{HARVARD} xem lập kế hoạch và tự theo dõi là một phần của chức năng điều hành, có hoạt động luyện tập cho trẻ 5–7 tuổi.'),
   lb('Suy luận', 'Trẻ nhỏ thường ước lượng thời gian chưa chuẩn; đoán rồi đo nhiều lần giúp con có cảm giác thời gian tốt hơn. Chúng tôi chưa tìm được nghiên cứu đo riêng hoạt động này ở trẻ 7 tuổi.'),
   lb('Đánh giá chuyên môn', 'Bảng 3 cột "đoán – đo – chênh" do daynentang.com thiết kế.'), EXT]))
])

make('k14', 'Bài khoa học tuần 14: tan hay không tan? Con thả đường, muối, cát, dầu ăn vào nước, ghi kết quả và tìm cách lấy lại muối.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 14, buổi 2', '25 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> đoán trước, thử 4 chất, xếp vào 2 cột "tan – không tan", và giải thích "đường tan nhưng vẫn còn trong nước".',
   '<strong>Con nhỏ:</strong> khuấy cốc nước có cát và chỉ "cát ở dưới đáy".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['4 cốc nhựa trong, nước ấm vừa tay (không dùng nước nóng).', 'Mỗi thứ một thìa nhỏ: đường, muối, cát sạch, dầu ăn.', '4 thìa khuấy, khăn lau, giấy kẻ 2 cột.', 'Một đĩa nông để phơi nước muối (phần ôn lại).'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Khi mẹ pha nước chanh, đường đi đâu mất?" Nghe con đoán.</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20 phút)</h3>' + ol([
   '<strong>Quan sát:</strong> nhìn, sờ từng chất khi còn khô. Hạt to hay nhỏ? Màu gì?',
   '<strong>Đoán:</strong> con đánh dấu trước chất nào sẽ tan.',
   '<strong>Thử:</strong> mỗi cốc một chất, khuấy 20 vòng, chờ 1 phút, nhìn kỹ.',
   '<strong>Ghi:</strong> xếp vào 2 cột. Dầu ăn nổi thành lớp: ghi "không tan, nổi trên mặt".',
   '<strong>Kể lại:</strong> "Đường có biến mất không?" Cho con nếm một giọt nước đường từ thìa sạch: vẫn ngọt, vậy đường vẫn ở trong nước.']) +
   '<h3>Con nhỏ (5–10 phút)</h3>' + ol(['Con nhỏ khuấy cốc cát, xem cát lắng xuống.', 'Cùng nói: "Cát không tan, cát nằm dưới đáy."'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Chất nào làm con bất ngờ?', 'Nước nóng và nước lạnh, đường tan ở cốc nào nhanh hơn? (để thử tuần sau, với nước ấm vừa tay)', 'Ở nhà mình, thứ gì được hòa tan mỗi ngày? (sữa bột, muối trong canh)'])),
 sec(6,'An toàn', ul(['Không cho con uống nước muối hay nước có cát, dầu; chỉ nếm một giọt nước đường từ thìa sạch.', 'Nước ấm vừa tay, bố mẹ thử trước; không dùng nước sôi.',
   f'Con nhỏ ở cạnh nước luôn có người lớn trong tầm tay; đổ hết nước ngay sau buổi ({WATER} cảnh báo trẻ nhỏ có thể đuối nước trong xô, chậu).', 'Lau dầu đổ ngay để không trơn sàn.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('4 cốc trong, đường, muối, cát, dầu ăn, nước ấm. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Hỏi đường đi đâu khi pha nước chanh.'),
   ('Phút 2–5 – Con nhỏ.', 'Con nhỏ khuấy cốc cát.'),
   ('Phút 5–15 – Thử 4 cốc.', 'Con lớn đoán, khuấy, ghi 2 cột.'),
   ('Phút 15–20 – Kể lại và dọn.', 'Nếm giọt nước đường; đổ nước, lau bàn. Để lại một đĩa nước muối phơi nắng.')], [
   ('Nếu con nói "đường biến mất":', 'đừng sửa ngay, hỏi "Làm sao mình biết đường còn hay mất?" để con tự nghĩ cách thử.'),
   ('Nhắn bố 1 câu:', 'chất nào con đoán sai.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 2–3 ngày:</strong> xem đĩa nước muối phơi nắng. Nước bay hơi, muối hiện lại thành hạt trắng.', '<strong>Sau 1 tuần:</strong> thử đường trong nước ấm và nước lạnh, xem cốc nào tan nhanh hơn.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn khoa học lớp 2 của Mỹ yêu cầu trẻ lập kế hoạch và tiến hành điều tra để mô tả, phân loại vật liệu theo tính chất quan sát được ({NGSS_MAT}).'),
   lb('Đánh giá chuyên môn', 'Bốn chất, bảng 2 cột và đĩa phơi nước muối do daynentang.com chọn vì đều có sẵn trong bếp.'), EXT]))
])

make('g14', 'Bài giá trị tuần 14: ai đang cần giúp? Con tập nhìn thấy người cần giúp, hỏi trước rồi giúp vừa sức mình.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 14, buổi 3', '15–20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> kể 3 tình huống ai đó cần giúp, dùng câu "Con giúp được không ạ?", và tự giúp ít nhất 2 lần trong tuần.',
   '<strong>Con nhỏ:</strong> nhặt đồ bố mẹ "đánh rơi" và đưa lại.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Vài đồ to, không vỡ: chiếc khăn, cái kẹp phơi đồ to, quyển sách.', 'Giấy vẽ "bàn tay giúp đỡ".'])),
 sec(3,'Mở đầu (2 phút)', '<p>Bố mẹ giả vờ đang phơi đồ thì đánh rơi kẹp, với không tới. Không nói gì, chỉ với tay. Xem con làm gì.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (12–15 phút)</h3>' + ol([
   'Hỏi con: "Lúc nãy sao con biết bố cần giúp?" (thấy bố với tay, nhìn đồ rơi)',
   'Xem sơ đồ 4 bước: nhìn thấy – hỏi – giúp vừa sức – hỏi lại.',
   'Đóng kịch 3 tình huống: bà xách túi nặng, em không với tới cốc, bạn làm đổ bút màu. Con tập hỏi "Con giúp được không ạ?" trước khi làm.',
   'Một tình huống "giúp quá sức": em bị ngã chảy máu. Con làm gì? (gọi người lớn ngay, không tự xử lý)',
   'Con vẽ bàn tay giúp đỡ, mỗi ngón ghi một người con có thể giúp trong tuần.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Bố mẹ "đánh rơi" khăn, với tay. Chờ con nhặt.', 'Nói "Cảm ơn con" và cười. Không cho kẹo.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Khi được giúp, con thấy thế nào?', 'Vì sao nên hỏi trước khi giúp?', 'Việc nào con muốn giúp mà chưa đủ sức? Mình làm gì? (gọi người lớn)'])),
 sec(6,'An toàn', ul(['Con chỉ giúp người lạ khi có bố mẹ đi cùng. Người lớn lạ cần giúp thì nhờ người lớn khác, không nhờ trẻ con đi theo.',
   'Việc quá sức (người bị thương, đồ nặng, đồ nóng, dao kéo): con gọi người lớn, không tự làm.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('khăn, kẹp phơi đồ to, giấy bút. Tổng 15 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Mẹ "đánh rơi" kẹp, với tay, không nói.'),
   ('Phút 2–10 – Bốn bước.', 'Con lớn xem sơ đồ, đóng kịch 3 tình huống. Con nhỏ nhặt khăn.'),
   ('Phút 10–15 – Bàn tay giúp đỡ.', 'Con lớn vẽ 5 người có thể giúp.')], [
   ('Cảm ơn, không thưởng quà:', 'nói lời cảm ơn và kể lại việc con làm là đủ; không trả tiền hay kẹo cho việc giúp đỡ.'),
   ('Nhắn bố 1 câu:', 'người con đã tự giúp.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tối:</strong> hỏi "Hôm nay con thấy ai cần giúp?"', '<strong>Sau 1 tuần:</strong> đếm số lần con tự giúp. Mục tiêu: 2 lần.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Trong thí nghiệm, trẻ 18 tháng tuổi thường tự giúp người lớn lạ nhặt đồ rơi hoặc lấy đồ ngoài tầm với, không cần được nhờ hay thưởng ({HELP06}).'),
   lb('Đã xác nhận', f'Trẻ 20 tháng tuổi được thưởng đồ vật khi giúp thì về sau ít tự giúp hơn so với trẻ chỉ được khen bằng lời hoặc không được thưởng ({HELP08}). Đây là thí nghiệm trong phòng lab, cỡ mẫu nhỏ.'),
   lb('Đánh giá chuyên môn', 'Bốn bước "nhìn thấy – hỏi – giúp vừa sức – hỏi lại" do daynentang.com thiết kế.'), EXT]))
])

# =================== TUẦN 15 ===================
make('t15', 'Bài thói quen tuần 15: cần hay muốn? Con chia đồ vật vào hai rổ, chọn một món "muốn" và tập chờ một tuần.',
 ['Mạch A – Thói quen (Ngón giữa)', 'Tuần 15, buổi 1', '20–25 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> xếp đúng ít nhất 8/10 tranh vào rổ "cần" hoặc "muốn", giải thích vì sao, và chọn một món "muốn" để chờ 7 ngày.',
   '<strong>Con nhỏ:</strong> chọn 1 trong 2 món (quả chuối hay quả cam) và cầm món đã chọn.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['10 tranh tự vẽ hoặc cắt từ tờ quảng cáo: cơm, nước, áo ấm, thuốc, sách học, kẹo, đồ chơi mới, nước ngọt, xe đạp đồ chơi, giày mới.', '2 cái rổ, dán chữ "CẦN" và "MUỐN".', 'Một tờ "lịch chờ" 7 ô.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Nếu mất điện ba ngày, nhà mình không thể thiếu thứ gì?" Nghe con kể.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15–20 phút)</h3>' + ol([
   'Con chia 10 tranh vào hai rổ. Mỗi tranh, con nói một câu vì sao.',
   'Bàn những tranh khó: giày mới là cần hay muốn? (giày cũ đã chật thì là cần, giày cũ còn vừa thì là muốn)',
   'Nói rõ: "Muốn không xấu. Ai cũng có điều muốn. Mình chỉ cần chọn và biết chờ."',
   'Con chọn một món muốn có thật (một cuốn truyện, một món đồ chơi nhỏ). Ghi vào lịch chờ 7 ô.',
   'Mỗi tối con gạch một ô. Hết 7 ngày, con quyết định: vẫn muốn mua, hay không muốn nữa. Bố mẹ giữ lời theo điều đã hứa.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Đưa 2 quả: "Con chọn quả nào?"', 'Con cầm quả đã chọn. Bố mẹ nói: "Con đã chọn quả cam."'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Tranh nào khó xếp nhất?', 'Sau 7 ngày, con còn muốn món đó không? Vì sao?', 'Khi nhà mình đi siêu thị, làm sao để không mua thứ chỉ "muốn trong một phút"?'])),
 sec(6,'An toàn', ul(['Nếu dùng tờ quảng cáo, chọn tranh đồ ăn và đồ chơi thông thường; bỏ quảng cáo rượu bia, thuốc lá.', 'Thuốc là "cần" khi bác sĩ cho, nhưng con không tự lấy thuốc.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('10 tranh, 2 rổ, tờ lịch chờ. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Hỏi chuyện mất điện ba ngày.'),
   ('Phút 2–12 – Hai rổ.', 'Con lớn chia tranh, giải thích. Con nhỏ chọn quả.'),
   ('Phút 12–18 – Lịch chờ.', 'Con lớn chọn món muốn, dán lịch 7 ô cạnh giường.'),
   ('Phút 18–20 – Kết thúc.', '"Muốn không xấu, mình chọn và chờ."')], [
   ('Thống nhất với bố trước:', 'hết 7 ngày, nếu con vẫn muốn thì nhà mình có mua không? Cả bố và mẹ phải giữ đúng lời.'),
   ('Nhắn bố 1 câu:', 'món con chọn để chờ.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tối:</strong> con gạch một ô trên lịch chờ.', '<strong>Sau 1 tuần:</strong> con quyết định và kể vì sao. Bố mẹ muốn đi sâu hơn: xem khóa <a href="/khoa-hoc/tien-nha-minh/">Tiền nhà mình</a>, bài <a href="/khoa-hoc/tien-nha-minh/tuan-2/2b-can-hay-muon/">Cần hay muốn</a> và <a href="/khoa-hoc/tien-nha-minh/tuan-3/3b-hu-ba-ngan/">Hũ ba ngăn</a>.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CFPB} gợi ý bố mẹ nói với trẻ 3–5 tuổi hai ý: có thể phải chờ và để dành trước khi mua thứ mình muốn; và có sự khác nhau giữa thứ mình cần và thứ mình muốn.'),
   lb('Đánh giá chuyên môn', 'Hai rổ và lịch chờ 7 ngày do daynentang.com thiết kế; con số 7 ngày là quy ước của gia đình, không phải kết quả nghiên cứu.'), EXT]))
])

make('k15', 'Bài khoa học tuần 15: không khí có thật không? Con úp cốc có giấy xuống nước mà giấy vẫn khô, và dùng quạt giấy để "thấy" không khí.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 15, buổi 2', '25 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> đoán trước rồi làm thí nghiệm cốc úp, giải thích "không khí trong cốc giữ chỗ nên nước không vào được", và nghĩ thêm 2 cách chứng minh không khí có thật.',
   '<strong>Con nhỏ:</strong> quạt giấy vào mặt mình và nói "gió".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['1 chậu nước sâu hơn chiều cao cốc, 1 cốc nhựa trong.', '1 tờ giấy ăn vo lại, nhét chặt vào đáy cốc (lật cốc không rơi).', '2 tờ giấy A4 gấp quạt, 1 ống hút giấy, 1 viên giấy vo to (to hơn lõi giấy vệ sinh).'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Con có nhìn thấy không khí không? Không nhìn thấy, vậy nó có thật không?" Nghe con đoán.</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20 phút)</h3>' + ol([
   '<strong>Đoán:</strong> "Úp thẳng cốc có giấy xuống nước, giấy có ướt không?"',
   '<strong>Thử:</strong> con úp cốc thật thẳng xuống đáy chậu, giữ 5 giây, nhấc thẳng lên. Sờ giấy.',
   '<strong>Thử lại:</strong> lần này nghiêng cốc khi đang ở dưới nước. Thấy gì nổi lên? (bong bóng không khí) Giấy còn khô không?',
   '<strong>Thấy không khí đẩy:</strong> thổi qua ống hút để đẩy viên giấy vo trên bàn; quạt giấy cho tóc bay.',
   '<strong>Kể lại:</strong> không khí có thật vì nó chiếm chỗ (giữ giấy khô) và đẩy được đồ vật (viên giấy, tóc).']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Bố mẹ quạt nhẹ vào mặt con: "Gió đây!"', 'Con tự quạt vào mặt bố mẹ.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vì sao nghiêng cốc thì giấy ướt?', 'Ở đâu con cảm thấy không khí mà không nhìn thấy? (gió, quạt máy, hơi thở)', 'Cá sống dưới nước, người sống trong không khí. Con nghĩ thêm được gì?'])),
 sec(6,'An toàn', ul([f'Bài này không dùng bóng bay: bóng bay chưa thổi hoặc mảnh bóng vỡ có thể làm trẻ dưới 8 tuổi hóc, ngạt ({BALLOON} khuyên để bóng bay xa trẻ dưới 8 tuổi).',
   'Không dùng túi nilon để "bắt không khí": túi nilon có thể gây ngạt cho trẻ nhỏ.',
   f'Chậu nước: người lớn luôn trong tầm tay, đổ nước ngay sau buổi ({WATER}).', 'Viên giấy vo phải to; con nhỏ không ngậm ống hút.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('1 chậu nước, 1 cốc trong, giấy ăn, giấy A4, ống hút giấy. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Hỏi "không khí có thật không?"'),
   ('Phút 2–5 – Con nhỏ.', 'Quạt giấy vào mặt nhau.'),
   ('Phút 5–15 – Cốc úp.', 'Con lớn đoán, úp thẳng, rồi úp nghiêng.'),
   ('Phút 15–20 – Thổi và kể lại.', 'Thổi viên giấy; đổ nước chậu ngay.')], [
   ('Nếu giấy bị ướt ở lần đầu:', 'thường do cốc bị nghiêng. Hỏi con "Lần sau mình úp thế nào?" và thử lại.'),
   ('Nhắn bố 1 câu:', 'con giải thích vì sao giấy khô.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> khi tắm, con úp ca nhựa xuống chậu tắm và đếm bong bóng (có người lớn bên cạnh).', '<strong>Sau 1 tuần:</strong> con tìm 3 thứ chạy được nhờ không khí (quạt, chong chóng, diều).'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'CPSC (Hoa Kỳ) khuyên để bóng bay, nhất là bóng cao su, xa trẻ dưới 8 tuổi vì nguy cơ hóc ({BALLOON}).'),
   lb('Đánh giá chuyên môn', 'Thí nghiệm cốc úp giữ giấy khô là hoạt động phổ biến trong sách khoa học thiếu nhi, được daynentang.com viết lại. Khái niệm "không khí là vật chất" thường được dạy kỹ ở lớp lớn hơn; ở đây con chỉ quan sát.'), EXT]))
])

make('g15', 'Bài giá trị tuần 15: rác nhà mình đi đâu? Con tập chia rác thành ba nhóm, tắt vòi nước khi đánh răng và giữ gìn đồ dùng chung.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 15, buổi 3', '20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> chia đúng ít nhất 8/10 món rác sạch vào ba nhóm, và tự tắt vòi nước khi đánh răng ít nhất 5/7 ngày.',
   '<strong>Con nhỏ:</strong> bỏ vỏ chuối vào đúng thùng khi được chỉ.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Ba thùng hoặc hộp dán tranh: tái chế được – thức ăn thừa – rác khác.', '10 món rác sạch, an toàn: chai nhựa đã rửa, hộp giấy, lon đã rửa (mép không sắc), vỏ chuối, vỏ rau, giấy ăn đã dùng khô, túi bánh.', 'Găng tay hoặc rửa tay xà phòng sau buổi.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Mỗi ngày nhà mình bỏ đi bao nhiêu thứ? Sau khi xe rác chở đi, chúng đi đâu?" Nghe con đoán.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   'Xem sơ đồ ba nhóm rác. Con chia 10 món vào ba thùng, nói vì sao.',
   'Nói đơn giản: chai, giấy có thể làm thành đồ mới; vỏ rau có thể ủ làm phân; rác khác thì mang đi chôn hoặc đốt, nên càng ít càng tốt.',
   'Thử nước: đánh răng để vòi chảy và đánh răng có tắt vòi, hứng vào hai chậu để so lượng nước.',
   'Cả nhà chọn 2 việc giữ trong tuần: ví dụ chia rác ba nhóm, tắt vòi khi đánh răng, mang túi vải khi đi chợ.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Cầm tay con bỏ vỏ chuối vào thùng có tranh rau quả.', 'Nói: "Vỏ chuối về nhà của vỏ chuối."'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Món nào khó chia nhất?', 'Làm sao để nhà mình bỏ ít rác hơn?', 'Ở trường, ở công viên, đồ dùng chung là gì? Mình giữ gìn thế nào?'])),
 sec(6,'An toàn', ul(['Con không chạm vào mảnh kính vỡ, lon có mép sắc, kim tiêm, pin cũ: gọi người lớn.', 'Pin cúc áo đã dùng vẫn nguy hiểm nếu trẻ nuốt: bố mẹ cất ngay, không cho vào thùng con chơi.',
   'Rửa tay bằng xà phòng sau khi chạm rác.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('3 hộp dán tranh, 10 món rác sạch, 2 chậu nhỏ. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Hỏi rác đi đâu.'),
   ('Phút 2–10 – Chia rác.', 'Con lớn chia 10 món; con nhỏ bỏ vỏ chuối.'),
   ('Phút 10–16 – Thử nước.', 'Hứng nước khi đánh răng có và không tắt vòi.'),
   ('Phút 16–20 – Chọn 2 việc.', 'Cả nhà chọn 2 việc giữ trong tuần; rửa tay.')], [
   ('Hỏi cách gom ở chỗ mình:', 'giờ thu rác và cách để rác mỗi phường, xã khác nhau. Hỏi tổ dân phố để làm cho đúng.'),
   ('Nhắn bố 1 câu:', '2 việc cả nhà chọn.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tối:</strong> con kiểm thùng rác nhà mình có đúng nhóm không.', '<strong>Sau 1 tuần:</strong> đếm số ngày con tắt vòi khi đánh răng. Mục tiêu: 5/7 ngày.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', '<a href="https://hethongphapluat.com/luat-bao-ve-moi-truong-2020/khoan-1-dieu-75">Luật Bảo vệ môi trường số 72/2020/QH14</a> (Quốc hội ban hành 17/11/2020, hiệu lực 01/01/2022), khoản 1 Điều 75: rác sinh hoạt của hộ gia đình, cá nhân được phân loại thành chất thải rắn có khả năng tái sử dụng, tái chế; chất thải thực phẩm; và chất thải rắn sinh hoạt khác. Khoản 7 Điều 79 đặt thời hạn thực hiện phân loại chậm nhất 31/12/2024.'),
   lb('Đã xác nhận', f'Bộ Tài nguyên và Môi trường có hướng dẫn kỹ thuật phân loại rác sinh hoạt kèm Văn bản 9368/BTNMT-KSONMT ngày 02/11/2023 (xem {BVMT}).'),
   lb('Cần kiểm chứng', 'Tình trạng hiệu lực hiện tại của các điều trên và cách thu gom ở từng địa phương. Tra cứu ngày 10/12/2026; bố mẹ nên hỏi UBND phường, xã nơi mình ở.'),
   lb('Đánh giá chuyên môn', 'Trò chia rác sạch và thử hứng nước do daynentang.com thiết kế.'), EXT]))
])

# =================== TUẦN 16 ===================
make('t16', 'Bài thói quen tuần 16: kế hoạch theo bàn tay. Con dùng cả năm ngón tay để tự lập và làm theo kế hoạch một buổi sáng cuối tuần.',
 ['Mạch A – Thói quen (Cả bàn tay)', 'Tuần 16, buổi 1', '20–25 phút + buổi sáng thực hiện'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> tự lập kế hoạch một buổi sáng Chủ nhật theo 5 câu hỏi của 5 ngón tay, làm theo, và tự chấm mình làm được mấy ngón.',
   '<strong>Con nhỏ:</strong> làm 1 việc trong kế hoạch của anh cùng anh (ví dụ tưới cây).'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy to vẽ bàn tay, bút sáp.', 'Hình bàn tay từ Lễ Bàn tay nền tảng (tuần 12) để con nhìn lại.'])),
 sec(3,'Mở đầu (2 phút)', '<p>Con giơ bàn tay, đọc tên 5 ngón đã học. "Hôm nay cả bàn tay cùng lập kế hoạch cho sáng Chủ nhật."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15–20 phút)</h3>' + ol([
   'Con vẽ bàn tay to. Mỗi ngón trả lời một câu hỏi theo sơ đồ:',
   '<strong>Ngón cái:</strong> việc gì con tự làm? <strong>Ngón trỏ:</strong> buổi sáng muốn đạt điều gì? (ví dụ: đi công viên và đọc xong một truyện)',
   '<strong>Ngón giữa:</strong> việc gì phải làm trước? <strong>Ngón áp út:</strong> con hỏi ý kiến ai? <strong>Ngón út:</strong> khi nào nghỉ, uống nước, ăn nhẹ?',
   'Dùng bảng thời gian ở bài T14 để ghi giờ bắt đầu từng việc.',
   'Sáng Chủ nhật làm theo. Cuối buổi con tô ngón đã làm được và nói một điều sẽ đổi lần sau.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Con nhỏ chọn một việc trong kế hoạch của anh để làm cùng.', 'Anh nói "Đến lượt em tưới cây" (như bài G13).'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Ngón nào dễ nhất? Ngón nào khó nhất?', 'Nếu trời mưa, kế hoạch đổi thế nào?', 'Con muốn tự lập kế hoạch cho việc gì nữa?'])),
 sec(6,'An toàn', ul(['Kế hoạch đi ra ngoài phải có người lớn đi cùng.', 'Giữ nhịp nhẹ nhàng: buổi sáng có chỗ nghỉ, không nhồi quá nhiều việc.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy to, bút sáp. Tổng 20 phút tối thứ Bảy, làm theo sáng Chủ nhật.', [
   ('Phút 0–2 – Mở đầu.', 'Đọc tên 5 ngón tay.'),
   ('Phút 2–15 – Bàn tay kế hoạch.', 'Con lớn trả lời 5 câu hỏi; mẹ chỉ hỏi, không viết hộ ý.'),
   ('Phút 15–20 – Chia việc cho em.', 'Con lớn chọn một việc làm cùng em.'),
   ('Sáng Chủ nhật – Làm và chấm.', 'Con tô ngón đã làm được.')], [
   ('Kế hoạch không chạy như ý cũng tốt:', 'hỏi "Lần sau con đổi gì?" Đó chính là ngón trỏ và ngón giữa đang làm việc.'),
   ('Nhắn bố 1 câu:', 'ngón con thấy khó nhất.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 tuần:</strong> con lập kế hoạch thêm một buổi, ít hỏi bố mẹ hơn.', '<strong>Mỗi tháng:</strong> dùng bàn tay kế hoạch cho một ngày đặc biệt (sinh nhật, đi chơi xa).'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{HARVARD}: lập kế hoạch, ghi nhớ và tự điều chỉnh là các kỹ năng chức năng điều hành có thể luyện qua hoạt động hằng ngày.'),
   lb('Đánh giá chuyên môn', 'Năm câu hỏi theo năm ngón tay do daynentang.com thiết kế.'), EXT]))
])

make('k16', 'Bài khoa học tuần 16: thử công bằng. Con chọn lại một thí nghiệm cũ và mỗi lần chỉ đổi một thứ để tìm ra điều gì làm kết quả thay đổi.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 16, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> chọn một thí nghiệm cũ (thuyền giấy, dốc và lực, mầm đậu), đổi đúng một thứ, giữ nguyên các thứ khác, và kể kết quả theo áp phích 4 ô.',
   '<strong>Con nhỏ:</strong> thả xe xuống dốc cùng anh và nói "nhanh" hoặc "chậm".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Đồ của thí nghiệm con chọn. Gợi ý dễ nhất: tấm ván hoặc bìa cứng làm dốc, 1 xe đồ chơi to, vài quyển sách để kê.', 'Giấy làm áp phích 4 ô: câu hỏi – con đoán – con thử – kết quả.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Nếu mình đổi cả độ cao dốc lẫn chiếc xe cùng một lúc, làm sao biết xe chạy xa hơn là nhờ cái gì?"</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20–25 phút)</h3>' + ol([
   '<strong>Chọn câu hỏi:</strong> ví dụ "Dốc cao hơn thì xe chạy xa hơn không?"',
   '<strong>Chọn thứ được đổi:</strong> chỉ độ cao (1 quyển sách, rồi 2, rồi 3 quyển). <strong>Giữ nguyên:</strong> cùng xe, cùng chỗ thả, thả không đẩy.',
   '<strong>Đoán:</strong> con ghi dự đoán vào ô 2.',
   '<strong>Thử:</strong> mỗi độ cao thả 3 lần, đánh dấu chỗ xe dừng bằng mẩu giấy.',
   '<strong>Kể lại:</strong> vẽ kết quả vào ô 4. "Lần nào mình lỡ đổi hai thứ cùng lúc?" (ví dụ lỡ tay đẩy xe)']) +
   '<h3>Con nhỏ (5–10 phút)</h3>' + ol(['Con nhỏ thả xe ở dốc thấp và dốc cao, nói "nhanh" hay "chậm".', 'Con nhỏ đặt mẩu giấy ở chỗ xe dừng.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vì sao phải thả 3 lần ở mỗi độ cao?', 'Nếu muốn biết loại xe nào chạy xa hơn, mình phải giữ nguyên cái gì?', 'Trong 16 tuần, thí nghiệm nào con muốn làm "công bằng" lại?'])),
 sec(6,'An toàn', ul(['Dốc đặt trên sàn, không đặt trên bàn cao; xe chạy về phía trống, không về phía cầu thang.', SMALL, 'Nếu chọn thí nghiệm có nước, người lớn trong tầm tay và đổ nước ngay sau buổi.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('tấm bìa cứng, xe đồ chơi to, 3 quyển sách, giấy. Tổng 25 phút.', [
   ('Phút 0–3 – Mở đầu.', 'Hỏi câu "đổi hai thứ cùng lúc".'),
   ('Phút 3–8 – Áp phích.', 'Con lớn ghi câu hỏi và dự đoán.'),
   ('Phút 8–20 – Thử.', 'Ba độ cao, mỗi độ cao 3 lần. Con nhỏ đặt mẩu giấy đánh dấu.'),
   ('Phút 20–25 – Kể lại.', 'Con lớn vẽ kết quả, chụp ảnh áp phích gửi bố.')], [
   ('Nếu kết quả "lộn xộn":', 'hỏi con "Lần nào mình làm khác đi?" Tìm ra chỗ không công bằng cũng là học khoa học.'),
   ('Nhắn bố 1 câu:', 'câu hỏi và kết quả của con.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con giải thích "thử công bằng" cho ông bà hoặc bạn.', '<strong>Sau 1 tuần:</strong> con tự chọn một câu hỏi mới và tự nói thứ gì đổi, thứ gì giữ nguyên.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn NGSS cho lớp K–2 đặt kỹ năng "lập kế hoạch và tiến hành điều tra, cùng nhau thu thập dữ liệu làm bằng chứng" vào nhiều chuẩn, ví dụ {NGSS_MAT}.'),
   lb('Đánh giá chuyên môn', 'Cách gọi "thử công bằng" (đổi một thứ, giữ nguyên các thứ khác) và ví dụ dốc – xe do daynentang.com chọn để nối với bài K6 Dốc và lực.'), EXT]))
])

make('g16', 'Bài giá trị tuần 16: viết thư cảm ơn một người trong gia đình và nhìn lại 16 tuần bằng bảng quan sát.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 16, buổi 3', '25 phút + 10 phút bố mẹ chấm bảng'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> viết hoặc vẽ một lá thư cảm ơn ba phần (cảm ơn vì gì – nhớ một lần cụ thể – lời hứa nhỏ) và tự trao tận tay.',
   '<strong>Con nhỏ:</strong> vẽ nguệch ngoạc hoặc in bàn tay lên thư của anh và cùng trao.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy màu, bút sáp, phong bì tự gấp.', '<a href="/cong-cu/bang-quan-sat/">Bảng quan sát 0–1–2</a> đã chấm ở tuần 0, 6 và 12.', 'Cây ước nguyện và lọ cảm ơn từ tuần 12.'])),
 sec(3,'Mở đầu (2 phút)', '<p>Đọc một mẩu giấy trong lọ cảm ơn. "Hôm nay mình cảm ơn bằng một lá thư, để người nhận giữ được lâu."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15–20 phút)</h3>' + ol([
   'Con chọn người nhận: ông bà, cô giáo, bác bảo vệ, hoặc người trong nhà.',
   'Theo sơ đồ ba phần: "Cảm ơn… vì…", "Con nhớ lần…", "Con hứa…". Con nói, bố mẹ viết hộ chữ khó nếu cần.',
   'Con trang trí và tự trao thư (hoặc gửi ảnh thư qua tin nhắn cho người ở xa).',
   'Sau khi trao, hỏi con: "Người nhận làm gì? Con thấy thế nào?"']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Con nhỏ in bàn tay hoặc vẽ lên thư.', 'Cùng anh trao thư và nói "cảm ơn".']) +
   '<h3>Bố mẹ (sau buổi, 10 phút): nhìn lại 16 tuần</h3>' + ol([
   'Chấm bảng quan sát cột tuần 16 cho từng con, so với tuần 0, 6 và 12.',
   'Thói quen nào còn giữ sau 4 tuần mở rộng? Thói quen nào đã mất, cần nhắc lại?',
   'Đếm lại số lần khen cụ thể và la mắng trong 3 ngày.',
   'Chọn khóa học tiếp theo cho cả nhà, hoặc dạy lại các tuần con thích nhất.',
   'Nếu muốn, <a href="/chia-se/?bai=g3-g16#gui">chia sẻ</a> kết quả (ẩn danh hoặc công khai).'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Con chọn người nhận vì sao?', 'Trong 16 tuần, con nhớ nhất buổi nào?', 'Con muốn cả nhà học gì tiếp?'])),
 sec(6,'An toàn', ul(['Thư gửi người ngoài gia đình: không ghi địa chỉ nhà, số điện thoại hay ảnh mặt con.', 'Kết quả bảng quan sát chỉ để gia đình tự theo dõi, không so sánh các con với nhau.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy màu, bút sáp, bảng quan sát. Tổng 25 phút + 10 phút chấm bảng.', [
   ('Phút 0–3 – Mở đầu.', 'Đọc một mẩu giấy trong lọ cảm ơn.'),
   ('Phút 3–18 – Viết thư.', 'Con lớn nói ba phần, mẹ viết hộ chữ khó. Con nhỏ in bàn tay.'),
   ('Phút 18–25 – Trao thư.', 'Trao tận tay hoặc chụp ảnh gửi.'),
   ('Sau buổi – Chấm bảng.', 'Mẹ chấm, gửi ảnh bảng cho bố để cùng so.')], [
   ('Thư gửi bố:', 'nếu bố đang đi công tác, con có thể viết thư cảm ơn bố; mẹ chụp ảnh gửi ngay, bố đọc to qua điện thoại.'),
   ('Nhắn bố 1 câu:', 'người con chọn gửi thư.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tháng:</strong> một lá thư cảm ơn ngắn cho một người.', '<strong>Sau 3 tháng:</strong> chấm lại bảng quan sát.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Các chương trình nuôi dạy có bằng chứng như {PLH} (WHO/UNICEF) đo thay đổi hành vi nuôi dạy tích cực của bố mẹ; khóa này dùng cách đo đơn giản (đếm khen cụ thể và la mắng).'),
   lb('Đánh giá chuyên môn', 'Nghiên cứu về viết thư cảm ơn chủ yếu làm với người lớn và thiếu niên; chúng tôi chưa tìm được bằng chứng riêng cho trẻ 2–8 tuổi. Ở đây thư cảm ơn là hoạt động giá trị, không hứa kết quả.'),
   lb('Đánh giá chuyên môn', 'Một gia đình tự so sánh trước và sau 16 tuần, không có nhóm đối chứng; thay đổi có thể do con lớn lên.'), EXT]))
])
print('weeks 13-16 built')
