import illus6  # noqa: F401  (tạo hình tuần 21–24 trước khi dựng trang)
from lessons import lesson, sec, JOURNAL

# Phần mở rộng 3 "Bàn tay mùa hè" (tuần 21–24), soạn 14/12/2026, bản chưa dạy thử.
# Cuối năm lớp 2, đầu mùa nóng: nước, nắng, giờ ngủ, lịch hè và chia tay lớp học.
# Nguồn tra ngày 14/12/2026.

U = '/khoa-hoc/gia-dinh-2-8/'
def url(w, slug): return f'{U}tuan-{w}/{slug}/'
HARVARD = '<a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Harvard Center on the Developing Child</a>'
WATER = '<a href="https://www.cpsc.gov/Newsroom/News-Releases/2012/In-Home-Danger-CPSC-Warns-of-Children-Drowning-in-Bathtubs-Bath-Seats-and-Buckets-More-than-400-deaths-estimated-over-a-five-year-period/">CPSC, Hoa Kỳ</a>'
CASEL = '<a href="https://casel.org/what-is-sel/">CASEL</a>'
NGSS_ETS = '<a href="https://www.nextgenscience.org/pe/k-2-ets1-3-engineering-design">NGSS K-2-ETS1-3</a>'
NGSS_SUN = '<a href="https://www.nextgenscience.org/topic-arrangement/kweather-and-climate">NGSS K-PS3-1 và K-PS3-2</a>'
AAP_WATER = '<a href="https://www.healthychildren.org/English/healthy-living/nutrition/Pages/Choose-Water-for-Healthy-Hydration.aspx">AAP – HealthyChildren.org</a>'
AAP_SUN = '<a href="https://www.healthychildren.org/English/safety-prevention/at-play/Pages/Sun-Safety.aspx">AAP – HealthyChildren.org, Sun Safety</a>'
USGS = '<a href="https://www.usgs.gov/special-topics/water-science-school/science/evaporation-and-water-cycle">USGS Water Science School</a>'
NASA_ALB = '<a href="https://science.nasa.gov/earth/earth-observatory/seasonal-changes-in-earths-surface-albedo-5471">NASA Earth Observatory</a>'
WHO_DROWN = '<a href="https://www.who.int/news-room/fact-sheets/detail/drowning">WHO – Drowning</a>'
WHO_WPR = '<a href="https://www.who.int/westernpacific/health-topics/drowning">WHO Tây Thái Bình Dương</a>'
REDCROSS = '<a href="https://redcross.org/about-us/news-and-events/news/be-a-part-of-international-water-safety-day.html">Hội Chữ thập đỏ Hoa Kỳ</a>'
AASM = '<a href="https://aasm.org/advocacy/position-statements/child-sleep-duration-health-advisory/">Viện Hàn lâm Y học Giấc ngủ Hoa Kỳ (AASM)</a>'
SMALL = 'Mọi vật trong tầm với của con nhỏ phải to hơn lõi giấy vệ sinh.'
ICE = 'Đá làm bằng cách đổ nước vào cốc nhựa rồi để ngăn đá qua đêm: khối đá to, không lọt lõi giấy vệ sinh.'

L = {
 't21': (21, 't21-binh-nuoc-cua-con', 'T21', 'Bình nước của con'),
 'k21': (21, 'k21-nuoc-bay-di-dau', 'K21', 'Nước bay đi đâu?'),
 'g21': (21, 'g21-gan-nuoc-co-nguoi-lon', 'G21', 'Gần nước luôn có người lớn'),
 't22': (22, 't22-mu-bong-ram-nuoc', 'T22', 'Mũ, bóng râm, nước'),
 'k22': (22, 'k22-mau-nao-nong-hon', 'K22', 'Màu nào nóng hơn dưới nắng?'),
 'g22': (22, 'g22-hoi-truoc-khi-muon', 'G22', 'Hỏi trước khi mượn'),
 't23': (23, 't23-lich-he-cua-con', 'T23', 'Lịch hè của con'),
 'k23': (23, 'k23-cau-giay', 'K23', 'Cầu giấy chở được bao nhiêu?'),
 'g23': (23, 'g23-ket-thuc-va-bat-dau', 'G23', 'Kết thúc và bắt đầu'),
 't24': (24, 't24-giu-gio-ngu-mua-he', 'T24', 'Giữ giờ ngủ mùa hè'),
 'k24': (24, 'k24-mai-che-cho-vien-da', 'K24', 'Mái che cho khối đá'),
 'g24': (24, 'g24-nhin-lai-24-tuan', 'G24', 'Nhìn lại 24 tuần, chào hè'),
}
ORDER = ['t21','k21','g21','t22','k22','g22','t23','k23','g23','t24','k24','g24']
def link(k):
    w, slug, code, title = L[k]; return (url(w, slug), f'{code} – {title}')
def make(k, desc, meta, sections):
    w, slug, code, title = L[k]; i = ORDER.index(k)
    prev = link(ORDER[i-1]) if i else (U + 'tuan-20/g20-mon-qua-khong-can-mua/', 'G20 – Món quà không cần mua và nhìn lại 20 tuần')
    nxt = link(ORDER[i+1]) if i < len(ORDER)-1 else (U, 'Về trang khóa học')
    lesson(slug, code, title, '', desc, meta, sections, prev=prev, nxt=nxt, week=w, draft=True)
def mom(need, steps, notes):
    li = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in steps)
    nt = ''.join(f'<p><strong>{a}</strong> {b}</p>' for a, b in notes)
    return f'<div class="mom"><p><em>Mẹ chỉ cần: {need}</em></p><ol>{li}</ol>{nt}</div>'
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def lb(label, text): return f'<span class="label">[{label}]</span> {text}'
EXT = lb('Đánh giá chuyên môn', 'Tuần 21–24 là phần mở rộng thứ ba "Bàn tay mùa hè" do daynentang.com soạn thêm cho những tuần cuối năm học, khi trời bắt đầu nóng. Chưa dạy thử.')

# =================== TUẦN 21 ===================
make('t21', 'Bài thói quen tuần 21: con tự rót đầy bình nước, mang theo và uống vào những lúc cố định trong ngày, không chờ khát mới uống.',
 ['Mạch A – Thói quen (Ngón cái)', 'Tuần 21, buổi 1', '15 phút + vài giây mỗi lần uống'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> tự rót đầy bình nước buổi sáng và buổi chiều, uống ở 4 mốc (dậy, đi học về, sau khi chơi, bữa tối), tự tích vào bảng ít nhất 5/7 ngày.',
   '<strong>Con nhỏ:</strong> cầm cốc nhựa của mình và uống khi được đưa.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Một bình nước có nắp của con (con tự mở, tự đóng được).', 'Bình lọc hoặc ấm nước đã nguội để ở chỗ con với tới, không phải trèo.', 'Bảng 7 ngày × 4 mốc theo sơ đồ, dán cạnh chỗ rót nước.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Cây trong chậu khô thì lá héo. Người mình cũng cần nước. Hôm nay con làm chủ bình nước của mình."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (10–12 phút)</h3>' + ol([
   'Con tập rót nước từ bình lớn sang bình của mình: cầm bằng hai tay, rót chậm, dừng khi nước đến vạch con dán bằng băng dính.',
   'Con dán nhãn tên hoặc hình con thích lên bình.',
   'Cùng chọn 4 mốc uống trong ngày. Mỗi mốc là một ô trên bảng.',
   'Tập "uống ở mốc": uống vài ngụm rồi tích ô đầu tiên ngay hôm nay.',
   'Rót đổ thì sao? Con tự lấy khăn lau. Lau xong là xong, không ai la.']) +
   '<h3>Con nhỏ (3 phút)</h3>' + ol(['Đưa cốc nhựa của em, nói "Em uống nước".', 'Anh rót cho em một chút nước vào cốc.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Hôm nào con chạy nhảy nhiều, con thấy khát hơn không?', 'Nếu chỉ uống khi thấy khát thì có kịp không?', 'Nước lọc và nước ngọt khác nhau thế nào?'])),
 sec(6,'An toàn', ul(['Nước để con tự rót là nước nguội. Phích, ấm nước nóng để chỗ con không với tới.', 'Bình nước không thay cho bữa ăn; không ép con uống liền một lúc nhiều.',
   'Nếu con mệt, đau đầu, môi khô sau khi chơi nắng: cho con vào chỗ mát, nghỉ, uống nước, và hỏi bác sĩ nếu không đỡ.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('bình nước của con, băng dính, bảng 4 mốc. Tổng 15 phút hôm đầu.', [
   ('Phút 0–2 – Mở đầu.', '"Hôm nay con làm chủ bình nước."'),
   ('Phút 2–10 – Tập rót.', 'Con rót đến vạch, dán nhãn. Đổ thì tự lau.'),
   ('Phút 10–15 – Chọn 4 mốc.', 'Dán bảng, uống và tích ô đầu tiên.'),
   ('Các ngày sau.', 'Mẹ chỉ hỏi "Mốc này con uống chưa?", không rót hộ.')], [
   ('Con quên:', 'nhắc một lần bằng câu hỏi; tối cùng đếm số ô, không phạt.'),
   ('Nhắn bố 1 câu:', 'hôm nay con tích được mấy ô.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tối:</strong> con đếm số ô đã tích.', '<strong>Sau 1 tuần:</strong> mục tiêu 5/7 ngày đủ 4 mốc. Giữ bảng sang tuần 22 khi học bài "Mũ, bóng râm, nước".'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Viện Nhi khoa Hoa Kỳ khuyên nước lọc, cùng với sữa, là thức uống tốt nhất cho trẻ; khi vận động hoặc trời nóng, trẻ có thể cần thêm nước ({AAP_WATER}).'),
   lb('Đã xác nhận', f'{HARVARD} gợi ý cho trẻ tự theo dõi việc mình làm để luyện chức năng điều hành.'),
   lb('Suy luận', 'Uống theo mốc cố định thay vì chờ khát dễ nhớ hơn với trẻ 7 tuổi. Chúng tôi chưa tìm được nghiên cứu đo riêng cách này.'),
   lb('Đánh giá chuyên môn', 'Bảng 4 mốc do daynentang.com thiết kế. Bài không đưa số lít nước mỗi ngày vì nhu cầu thay đổi theo cân nặng, vận động và thời tiết.'), EXT]))
])

make('k21', 'Bài khoa học tuần 21: nước bay đi đâu? Hai cốc nước giống nhau, một cốc đậy, một cốc để hở, con đánh dấu mực nước mỗi tối và tìm câu trả lời.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 21, buổi 2', '20 phút + 1 phút mỗi tối, 4 tối'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> đặt 2 cốc nước giống nhau (một đậy, một hở), đánh dấu mực nước 4 tối liền, nói được cốc nào hụt nhiều hơn và đoán vì sao.',
   '<strong>Con nhỏ:</strong> chỉ vào cốc và nói "nước".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['2 cốc nhựa trong giống nhau, 1 cái đĩa để đậy.', 'Bút lông hoặc băng dính để đánh dấu mực nước.', 'Một chỗ có nắng chiếu vài giờ (bậu cửa sổ, ban công), ngoài tầm với của con nhỏ.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Sân ướt sau mưa, một lúc sau lại khô. Nước đi đâu? Hôm nay mình bẫy câu trả lời bằng 2 cái cốc."</p>'),
 sec(4,'Hoạt động chính – Đoán → Thử → Quan sát → Kể lại', '<h3>Con lớn (15 phút hôm đầu)</h3>' + ol([
   '<strong>Thử công bằng:</strong> rót nước vào 2 cốc bằng nhau (con đặt 2 cốc sát nhau để so). Chỉ đổi một thứ: một cốc đậy đĩa, một cốc để hở (như bài K16).',
   '<strong>Đánh dấu:</strong> vạch mực nước ngày 0 trên cả 2 cốc, ghi số 0 cạnh vạch.',
   '<strong>Đoán:</strong> sau 4 ngày, cốc nào hụt nhiều hơn? Con vẽ lời đoán vào sổ quan sát.',
   '<strong>Mỗi tối (1 phút):</strong> vạch mực nước mới, ghi số ngày 1, 2, 3, 4.',
   '<strong>Kể lại (ngày 4):</strong> cốc nào hụt nhiều hơn? Nhìn mặt dưới cái đĩa đậy: có giọt nước không? Nước đã đi đâu?']) +
   '<h3>Con nhỏ (3 phút)</h3>' + ol(['Cho em nhìn 2 cốc: "Nước đây." Em chỉ theo.', 'Em không cầm cốc; anh làm phần đặt cốc.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Nước biến mất hay chỉ là mình không nhìn thấy nó nữa?', 'Vì sao quần áo phơi nắng khô nhanh hơn phơi trong nhà?', 'Nếu đặt một cốc trong bóng râm thì sao? Con muốn thử tuần sau không?'])),
 sec(6,'An toàn', ul([f'Cốc nước nhỏ đặt cao, ngoài tầm với của con nhỏ. Mọi xô, chậu có nước trong nhà phải đổ hết hoặc đậy nắp ({WATER}).',
   'Thí nghiệm xong (ngày 4) đổ nước, rửa cốc. Không để nước đọng nhiều ngày.', 'Con không trèo lên bậu cửa sổ để đánh dấu; bố mẹ bê cốc xuống bàn cho con vạch.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('2 cốc nhựa trong, 1 cái đĩa, bút lông. Tổng 20 phút hôm đầu, 1 phút các tối sau.', [
   ('Phút 0–2 – Mở đầu.', '"Nước đi đâu?"'),
   ('Phút 2–12 – Đặt 2 cốc.', 'Rót bằng nhau, một cốc đậy đĩa, vạch số 0.'),
   ('Phút 12–20 – Đoán.', 'Con vẽ lời đoán vào sổ quan sát.'),
   ('Mỗi tối, 4 tối.', 'Con tự vạch mực nước. Ngày 4 kể lại và đổ nước.')], [
   ('Trời mưa cả tuần:', 'đặt cốc trong nhà, gần cửa sổ; hụt chậm hơn nhưng vẫn thấy được.'),
   ('Nhắn bố 1 câu:', 'ảnh 2 cốc ở ngày 4.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con giải thích cho em nhỏ hoặc ông bà vì sao cốc hở hụt nhiều hơn.', '<strong>Sau 1 tuần:</strong> khi thấy sân khô, con nói "nước bay hơi lên không khí".'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Bay hơi là quá trình nước lỏng biến thành hơi nước, đi từ mặt đất, mặt nước lên không khí ({USGS}).'),
   lb('Suy luận', 'Cốc để hở thường hụt nhiều hơn cốc đậy vì hơi nước bay đi được. Kết quả nhà bạn có thể khác nếu trời rất ẩm hoặc đĩa đậy không kín.'),
   lb('Đánh giá chuyên môn', 'Cách so 2 cốc chỉ đổi một thứ nối với bài K16 "Thử công bằng", do daynentang.com thiết kế.'), EXT]))
])

make('g21', 'Bài giá trị tuần 21: gần nước luôn có người lớn. Con học 3 luật nước an toàn và tập cách giúp bạn mà không tự xuống nước.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 21, buổi 3', '20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> nói lại được 3 luật nước an toàn, và khi chơi đóng vai "bạn bị đuối nước" thì làm đúng: hét gọi người lớn, ném đồ nổi, không tự xuống nước.',
   '<strong>Con nhỏ:</strong> khi thấy chậu nước, quay lại tìm người lớn ("Mẹ ơi").'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy, bút sáp để vẽ 3 luật.', 'Một chai nhựa rỗng có nắp (đồ nổi để tập ném).', 'Một tấm khăn trải xuống sàn làm "ao" giả.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Mùa hè vui nhất là được nghịch nước. Muốn chơi nước vui, mình cần 3 luật. Con đoán luật thứ nhất là gì?"</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   '<strong>Luật 1 – Có người lớn đang nhìn:</strong> con chỉ xuống nước (bể bơi, biển, hồ) khi có người lớn ở ngay đó và đang nhìn con.',
   '<strong>Luật 2 – Không tự ra ao, hồ, sông, mương:</strong> kể cả đi cùng bạn, kể cả chỉ để nhặt đồ rơi. Đồ rơi xuống nước thì gọi người lớn.',
   '<strong>Luật 3 – Thấy bạn đuối nước: Gọi – Ném – Không xuống:</strong> hét to gọi người lớn; ném chai nhựa có nắp hoặc đồ nổi cho bạn; con không nhảy xuống, không thò tay kéo.',
   'Con vẽ 3 luật thành 3 ô theo sơ đồ, dán ở cửa ra vào.',
   '<strong>Đóng vai:</strong> trải khăn làm "ao". Bố mẹ làm người bị đuối nước ở giữa khăn. Con đứng ngoài mép khăn, hét "Cứu với! Có người đuối nước!", ném chai nhựa. Đổi vai: con không được bước lên khăn.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Đặt chậu không có nước trước mặt em, hỏi: "Có nước thì em gọi ai?"', 'Em tập gọi "Mẹ ơi!" rồi chạy lại ôm mẹ.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vì sao người lớn phải đang nhìn, không phải chỉ đang ở gần?', 'Nếu bạn rủ "ra ao bắt cá đi", con nói gì?', 'Vì sao mình không nhảy xuống cứu bạn?'])),
 sec(6,'An toàn', ul(['Bài này không thay cho việc học bơi và người lớn trông con. Người lớn trông trẻ gần nước không dùng điện thoại, không làm việc khác.',
   f'Ở nhà: xô, chậu, bồn có nước phải đổ hết hoặc đậy nắp; trẻ nhỏ có thể đuối nước trong lượng nước rất ít ({WATER}).',
   'Đóng vai chỉ trên khăn khô, không tập với nước thật.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy, bút sáp, 1 chai nhựa rỗng có nắp, 1 tấm khăn. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Con đoán luật thứ nhất.'),
   ('Phút 2–10 – 3 luật.', 'Mẹ nói từng luật, con vẽ thành 3 ô.'),
   ('Phút 10–18 – Đóng vai.', 'Mẹ ở giữa khăn, con gọi và ném chai. Đổi vai.'),
   ('Phút 18–20 – Dán.', 'Dán 3 ô ở cửa ra vào.')], [
   ('Câu cần con nhớ:', '"Gọi – Ném – Không xuống."'),
   ('Nhắn bố 1 câu:', 'con nói lại 3 luật bằng lời của con.')])),
 sec(8,'Ôn lại', ul(['<strong>Trước mỗi lần đi bơi, đi biển, về quê:</strong> con nói lại 3 luật.', '<strong>Hè này:</strong> nếu gia đình có điều kiện, cho con học bơi ở nơi có người dạy.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Theo {WHO_DROWN}, đuối nước là nguyên nhân tử vong đứng thứ ba ở trẻ 5–14 tuổi trên thế giới, và nguy cơ tăng khi trẻ chơi gần nước mà không có người lớn trông chủ động.'),
   lb('Đã xác nhận', f'Ở khu vực Tây Thái Bình Dương (có Việt Nam), đuối nước là nguyên nhân tử vong hàng đầu ở trẻ 5–14 tuổi ({WHO_WPR}).'),
   lb('Đã xác nhận', f'{REDCROSS} dạy nguyên tắc "với hoặc ném, không xuống": dùng đồ để với hoặc ném đồ nổi cho người gặp nạn, không tự xuống nước.'),
   lb('Đánh giá chuyên môn', 'Với trẻ 7 tuổi, bài bỏ bước "với" vì trẻ dễ bị kéo xuống nước; chỉ dạy Gọi – Ném – Không xuống. Câu này do daynentang.com rút gọn.'), EXT]))
])

# =================== TUẦN 22 ===================
make('t22', 'Bài thói quen tuần 22: trước khi ra nắng, con tự kiểm 3 thứ: mũ, chỗ có bóng râm, bình nước. Thói quen nhỏ cho cả mùa hè.',
 ['Mạch A – Thói quen (Ngón cái + Ngón trỏ)', 'Tuần 22, buổi 1', '15 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> trước khi ra ngoài, tự kiểm 3 thứ (mũ, bóng râm, nước) bằng thẻ treo ở cửa, ít nhất 5 lần trong tuần mà không cần nhắc.',
   '<strong>Con nhỏ:</strong> đưa mũ cho người lớn đội khi nghe "Đi chơi thôi".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Mũ rộng vành của con (che được mặt, tai, gáy).', 'Bình nước của bài T21.', 'Bìa cứng để làm thẻ "3 thứ" treo ở cửa.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Phi hành gia kiểm đồ trước khi bay. Mình kiểm đồ trước khi ra nắng."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (10–12 phút)</h3>' + ol([
   'Con làm thẻ 3 ô theo sơ đồ: <strong>Mũ</strong> – <strong>Bóng râm</strong> (chỗ chơi có cây, mái che) – <strong>Nước</strong>.',
   'Treo thẻ ở tay nắm cửa ra vào.',
   'Tập: đứng ở cửa, con chạm từng ô và nói "Mũ: có. Bóng râm: chơi dưới cây. Nước: có."',
   'Cùng con xem đồng hồ: giữa trưa nắng gắt nhất thì chơi trong nhà, chiều mát mới ra.',
   'Con tự đội mũ, cầm bình, ra sân chơi 5 phút thử ở chỗ có bóng râm.']) +
   '<h3>Con nhỏ (3 phút)</h3>' + ol(['"Đi chơi thôi!" – em lấy mũ đưa mẹ.', 'Anh đội mũ cho em, khen "Em nhớ mũ rồi".'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Đứng dưới bóng cây và đứng giữa nắng khác nhau thế nào?', 'Vì sao trưa nắng mình chơi trong nhà?', 'Nếu quên mũ thì con làm gì?'])),
 sec(6,'An toàn', ul([f'Hạn chế cho con ở ngoài nắng khoảng 10 giờ sáng đến 4 giờ chiều; đội mũ rộng vành, mặc quần áo mỏng che người ({AAP_SUN}).',
   'Không nhìn thẳng vào Mặt Trời.', 'Không để con ngồi lại trong ô tô, kể cả vài phút.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('mũ, bình nước, bìa cứng. Tổng 15 phút.', [
   ('Phút 0–2 – Mở đầu.', '"Kiểm đồ trước khi ra nắng."'),
   ('Phút 2–9 – Làm thẻ.', 'Con vẽ 3 ô, mẹ đục lỗ, treo ở cửa.'),
   ('Phút 9–15 – Tập.', 'Con chạm từng ô, nói to, rồi ra chơi 5 phút ở chỗ râm.')], [
   ('Mỗi lần ra ngoài:', 'mẹ chỉ chỉ tay vào thẻ, không nói thay con.'),
   ('Nhắn bố 1 câu:', 'mấy lần con tự kiểm mà không cần nhắc.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi lần ra ngoài:</strong> chạm thẻ 3 ô.', '<strong>Sau 1 tuần:</strong> đếm số lần con tự kiểm. Mục tiêu 5 lần.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{AAP_SUN} khuyên đội mũ vành rộng che mặt, tai, gáy và hạn chế ra nắng từ 10 giờ sáng đến 4 giờ chiều, lúc tia UV mạnh nhất.'),
   lb('Đã xác nhận', f'Khi trời rất nóng, trẻ nên vào chỗ mát thường xuyên để nghỉ và uống nước ({AAP_WATER}).'),
   lb('Đánh giá chuyên môn', 'Thẻ 3 ô treo cửa do daynentang.com thiết kế, nối với bình nước của bài T21.'), EXT]))
])

make('k22', 'Bài khoa học tuần 22: màu nào nóng hơn dưới nắng? Con đặt khối đá lên giấy đen và giấy trắng ngoài nắng, đo xem khối nào tan trước.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 22, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> đặt 2 khối đá giống nhau trên giấy đen và giấy trắng ngoài nắng, ghi phút nào mỗi khối tan hết (hoặc vẽ sau 10, 20 phút), và nói màu nào làm đá tan nhanh hơn.',
   '<strong>Con nhỏ:</strong> chạm tay vào khối đá và nói "lạnh".'])),
 sec(2,'Chuẩn bị (tối hôm trước + 5 phút)', ul([ICE, '1 tờ giấy đen (hoặc vải tối màu), 1 tờ giấy trắng, cùng cỡ.', '2 đĩa nhựa giống nhau, đồng hồ, sổ quan sát.', 'Một chỗ nắng chiếu đều cả 2 tờ giấy (sân, ban công).'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Trưa hè, áo đen và áo trắng, mặc áo nào thấy nóng hơn? Hôm nay khối đá sẽ trả lời giúp mình."</p>'),
 sec(4,'Hoạt động chính – Đoán → Thử → Quan sát → Kể lại', '<h3>Con lớn (25 phút)</h3>' + ol([
   '<strong>Đoán:</strong> khối đá trên giấy nào tan trước? Vẽ lời đoán.',
   '<strong>Thử công bằng:</strong> 2 tờ giấy đặt cạnh nhau, cùng nắng. Mỗi tờ một đĩa, mỗi đĩa một khối đá lấy ra cùng lúc. Chỉ đổi một thứ: màu giấy.',
   '<strong>Quan sát:</strong> 10 phút một lần, con vẽ cỡ 2 khối đá vào sổ. Giữa các lần, con vào chỗ râm uống nước.',
   '<strong>Chạm thử:</strong> bố mẹ chạm mu bàn tay vào 2 tờ giấy trước; nếu không quá nóng, con chạm nhẹ. Tờ nào ấm hơn?',
   '<strong>Kể lại:</strong> "Đá trên giấy … tan trước. Mình nghĩ vì …".']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Ngồi trong bóng râm, đưa em chạm khối đá: "Lạnh!"', 'Em nhìn nước chảy ra từ khối đá.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vì sao người ta hay mặc áo sáng màu vào mùa hè?', 'Mái nhà màu tối và mái nhà màu sáng, nhà nào nóng hơn? Con đoán.', 'Nếu đặt 2 khối đá trong bóng râm, có khác nhiều không? (để dành cho bài K24)'])),
 sec(6,'An toàn', ul(['Làm vào sáng sớm hoặc chiều, không làm giữa trưa. Con đội mũ (bài T22), ngồi chờ trong bóng râm.',
   'Bố mẹ chạm thử bề mặt trước con; không cho con chạm nền gạch, mặt kim loại để ngoài nắng lâu.', f'Con nhỏ không ngậm đá. {ICE}', SMALL])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('2 khối đá làm từ tối hôm trước, giấy đen, giấy trắng, 2 đĩa, đồng hồ. Tổng 25–30 phút.', [
   ('Phút 0–3 – Mở đầu và đoán.', 'Áo đen hay áo trắng nóng hơn?'),
   ('Phút 3–8 – Đặt đá.', 'Hai tờ giấy cạnh nhau, đá ra cùng lúc.'),
   ('Phút 8–25 – Quan sát.', 'Vẽ mỗi 10 phút; chờ trong bóng râm.'),
   ('Phút 25–30 – Kể lại.', 'Đá trên giấy nào tan trước?')], [
   ('Trời âm u:', 'kết quả có thể khác ít; ghi "trời âm u" và thử lại hôm nắng.'),
   ('Nhắn bố 1 câu:', 'khối đá nào thắng.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con chọn áo đi chơi trời nắng và nói vì sao.', '<strong>Sau 1 tuần:</strong> giữ bài vẽ để làm tiếp bài K24 "Mái che cho khối đá".'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn khoa học mẫu giáo của Mỹ yêu cầu trẻ quan sát ánh nắng làm ấm bề mặt Trái Đất, rồi làm vật che để giảm nóng ({NGSS_SUN}).'),
   lb('Đã xác nhận', f'Bề mặt sáng màu phản xạ nhiều ánh nắng hơn; bề mặt tối màu hấp thụ nhiều hơn ({NASA_ALB}).'),
   lb('Suy luận', 'Vì giấy đen hấp thụ nhiều ánh nắng hơn, khối đá trên giấy đen thường tan trước. Gió, bóng mây và độ dày giấy có thể làm kết quả khác đi.'), EXT]))
])

make('g22', 'Bài giá trị tuần 22: hỏi trước khi mượn. Con tập 3 bước: hỏi, chờ câu trả lời, trả lại đúng hẹn; và tập nghe câu "không" mà không giận.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 22, buổi 3', '15–20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> dùng câu "Cho mình mượn … đến … được không?" ít nhất 3 lần trong tuần, trả lại đúng hẹn, và khi bị từ chối thì nói "Ừ, để lúc khác".',
   '<strong>Con nhỏ:</strong> chìa tay và nói "cho em" thay vì giật.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Vài đồ chơi của 2 anh em.', 'Giấy vẽ 3 bước theo sơ đồ: Hỏi – Chờ – Trả.'])),
 sec(3,'Mở đầu (2 phút)', '<p>Bố mẹ cầm cây bút của con lên dùng mà không hỏi. Chờ con phản ứng. Hỏi: "Lúc đó con thấy thế nào?"</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (12–15 phút)</h3>' + ol([
   '<strong>Hỏi:</strong> "Cho mình mượn … đến … được không?" Câu có cả đồ gì và đến lúc nào.',
   '<strong>Chờ:</strong> chờ người kia trả lời. Chưa có "được" thì chưa cầm.',
   '<strong>Trả:</strong> trả đúng lúc đã hẹn, nói "Cảm ơn bạn".',
   'Đóng vai 4 lần: con mượn bố mẹ (bố mẹ nói "được"); con mượn bố mẹ (bố mẹ nói "không, mẹ đang dùng"); bố mẹ mượn con; con nói "không" với bố mẹ.',
   'Sau lần bị nói "không": con tập câu "Ừ, để lúc khác" và một việc khác con có thể làm.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Anh cầm ô tô đồ chơi. Em chìa tay, nói "cho em".', 'Anh đưa và hẹn "Em chơi xong trả anh nhé".'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Đồ của trường, của lớp có cần hỏi không?', 'Bạn không trả đúng hẹn, con nói gì?', 'Con có quyền nói "không" khi bạn hỏi mượn không?'])),
 sec(6,'An toàn', ul(['Con được nói "không" với đồ của mình. Bố mẹ không ép con cho em mượn mọi thứ; có thể cất riêng 1–2 món "của riêng anh".',
   'Nếu có người lấy đồ của con nhiều lần hoặc đe dọa con, con kể với bố mẹ hoặc cô giáo.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('vài đồ chơi, giấy 3 bước. Tổng 15 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Mẹ lấy bút của con không hỏi; hỏi con thấy thế nào.'),
   ('Phút 2–10 – 3 bước và đóng vai.', 'Hỏi – Chờ – Trả, tập cả câu "không".'),
   ('Phút 10–15 – Hai anh em.', 'Em chìa tay "cho em", anh hẹn giờ trả.')], [
   ('Khi hai con giành đồ:', 'mẹ chỉ vào tờ 3 bước, hỏi "Bước nào rồi?"'),
   ('Nhắn bố 1 câu:', 'một lần con hỏi mượn đúng cách.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi ngày:</strong> khen cụ thể khi thấy con hỏi trước khi lấy.', '<strong>Sau 1 tuần:</strong> con kể một lần bị nói "không" và con đã làm gì.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} xếp giao tiếp rõ ràng, hợp tác và giải quyết bất đồng một cách xây dựng vào nhóm kỹ năng quan hệ.'),
   lb('Đánh giá chuyên môn', 'Ba bước Hỏi – Chờ – Trả và việc tập nghe câu "không" do daynentang.com thiết kế; chưa có nghiên cứu đo riêng.'), EXT]))
])

# =================== TUẦN 23 ===================
make('t23', 'Bài thói quen tuần 23: con cùng bố mẹ làm lịch hè bằng hình, mỗi ngày có giờ ngủ dậy, việc nhà, đọc sách, chơi ngoài trời và một việc con chọn.',
 ['Mạch A – Thói quen (cả bàn tay)', 'Tuần 23, buổi 1', '25 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> cùng bố mẹ làm lịch 1 ngày hè bằng 5–6 thẻ hình, tự xếp thứ tự, dán ở chỗ dễ thấy và nói được việc tiếp theo trong ngày mà không cần hỏi.',
   '<strong>Con nhỏ:</strong> chỉ vào thẻ hình "ăn", "ngủ" khi được hỏi.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy cứng cắt thành 8–10 thẻ, bút sáp.', 'Một dải giấy dài hoặc cửa tủ lạnh để dán thẻ theo thứ tự.', 'Lịch nghỉ hè của trường (bố mẹ xem trước).'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Hè này không có chuông trường. Ai sẽ nhắc con việc tiếp theo? Hôm nay con làm cái đồng hồ bằng hình."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (18–20 phút)</h3>' + ol([
   'Cùng nói các việc một ngày hè: dậy, ăn sáng, việc nhà, đọc sách, chơi ngoài trời (sáng sớm hoặc chiều mát), nghỉ trưa, việc con chọn, đi ngủ.',
   'Con vẽ mỗi việc một thẻ, ghi giờ ước chừng ở góc nếu con đọc được giờ.',
   'Con tự xếp thẻ theo thứ tự trong ngày. Bố mẹ chỉ hỏi "Ăn sáng trước hay đọc sách trước?"',
   'Để một thẻ trống "Việc con chọn": mỗi ngày con tự quyết (vẽ, xếp hình, làm thí nghiệm).',
   'Dán dải thẻ ở chỗ dễ thấy. Làm xong việc nào, con lật thẻ đó lại.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Anh cho em xem thẻ "ăn" và thẻ "ngủ".', 'Em chỉ khi được hỏi: "Thẻ ăn đâu?"'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Việc nào con thích làm lúc sáng sớm mát trời?', 'Nếu trời mưa, thẻ "chơi ngoài trời" đổi thành gì?', 'Ngày bố đi công tác, lịch có thay đổi không?'])),
 sec(6,'An toàn', ul(['Giờ chơi ngoài trời xếp vào sáng sớm hoặc chiều mát (bài T22).', 'Lịch là để giúp con, không phải để phạt. Lỡ một việc thì làm tiếp việc sau.',
   'Thời gian dùng màn hình (nếu có) do bố mẹ quyết và ghi rõ trên một thẻ; không xếp trong 1 giờ trước khi ngủ.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy cứng cắt thẻ, bút sáp, băng dính. Tổng 25 phút.', [
   ('Phút 0–2 – Mở đầu.', '"Hè không có chuông trường."'),
   ('Phút 2–15 – Vẽ thẻ.', 'Mỗi việc một thẻ; để một thẻ "Việc con chọn".'),
   ('Phút 15–22 – Xếp và dán.', 'Con tự xếp, mẹ chỉ hỏi.'),
   ('Phút 22–25 – Thử.', 'Con nói việc tiếp theo bây giờ là gì.')], [
   ('Trong hè:', 'mẹ chỉ chỉ vào dải thẻ khi con hỏi "Giờ làm gì?"'),
   ('Nhắn bố 1 câu:', 'ảnh dải thẻ lịch hè của con.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tối trong hè:</strong> con lật lại thẻ cho ngày mai.', '<strong>Sau 2 tuần hè:</strong> cả nhà sửa lịch: việc nào bỏ, việc nào thêm.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{HARVARD} có hoạt động lập kế hoạch và tự theo dõi cho trẻ 5–7 tuổi để luyện chức năng điều hành.'),
   lb('Suy luận', 'Lịch bằng hình giúp trẻ chưa đọc giờ thạo biết việc tiếp theo. Chúng tôi chưa tìm được nghiên cứu đo riêng ở trẻ Việt Nam 7 tuổi.'),
   lb('Đánh giá chuyên môn', 'Thẻ "Việc con chọn" và cách lật thẻ do daynentang.com thiết kế.'), EXT]))
])

make('k23', 'Bài khoa học tuần 23: cầu giấy chở được bao nhiêu? Con làm 2 cây cầu bằng cùng một tờ giấy, một tờ phẳng, một tờ gấp nếp, rồi thử bằng thìa nước.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 23, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> làm 2 cầu giấy (phẳng và gấp nếp), thử mỗi cầu 2 lần bằng cách đổ từng thìa nước vào cốc nhựa đặt giữa cầu, ghi số thìa đến khi cầu võng chạm bàn, và nói cầu nào khỏe hơn, vì sao.',
   '<strong>Con nhỏ:</strong> đếm "một, hai" cùng anh khi đổ thìa nước.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['2 tờ giấy A4 giống nhau, 2 chồng sách cao bằng nhau đặt cách nhau khoảng 15 cm.', '1 cốc nhựa nhẹ, 1 bát nước, 1 thìa.', 'Bảng ghi: Cầu – Lần 1 – Lần 2.', 'Khăn lau.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Cùng một tờ giấy, làm sao cho nó chở được nhiều hơn? Kỹ sư làm cầu thử nhiều kiểu rồi mới chọn."</p>'),
 sec(4,'Hoạt động chính – Thiết kế → Thử → So sánh → Sửa', '<h3>Con lớn (25 phút)</h3>' + ol([
   '<strong>Cầu A:</strong> đặt tờ giấy phẳng nằm trên 2 chồng sách.',
   '<strong>Cầu B:</strong> gấp tờ giấy thứ hai thành nếp như quạt giấy (mỗi nếp khoảng 2 ngón tay), đặt nằm trên 2 chồng sách.',
   '<strong>Đoán:</strong> cầu nào chở được nhiều thìa nước hơn?',
   '<strong>Thử:</strong> đặt cốc nhựa giữa cầu, đổ từng thìa nước, đếm. Dừng khi cầu võng chạm bàn hoặc cốc đổ. Mỗi cầu thử 2 lần, ghi bảng.',
   '<strong>So sánh và sửa:</strong> cầu nào khỏe hơn? Con nghĩ ra cách làm cầu B khỏe hơn nữa (nếp nhỏ hơn, thêm một tờ) và thử lần 3.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Em ngồi cạnh, đếm cùng anh: "Một thìa, hai thìa".', 'Em vỗ tay khi cầu sập.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Cùng một tờ giấy, vì sao gấp nếp lại khỏe hơn?', 'Con thấy hình nếp gấp ở đâu trong nhà? (thùng các-tông, mái tôn)', 'Vì sao mỗi cầu phải thử 2 lần?'])),
 sec(6,'An toàn', ul(['Làm trên bàn có khăn lau; nước đổ thì lau ngay để không trơn sàn.', 'Không dùng đồng xu, bi, nắp chai làm vật nặng vì con nhỏ có thể nuốt.', SMALL])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('2 tờ A4, sách, 1 cốc nhựa, nước, thìa, khăn. Tổng 30 phút.', [
   ('Phút 0–3 – Mở đầu và đoán.', 'Phẳng hay gấp nếp khỏe hơn?'),
   ('Phút 3–10 – Làm 2 cầu.', 'Con gấp nếp như quạt giấy.'),
   ('Phút 10–25 – Thử.', 'Mỗi cầu 2 lần, con nhỏ đếm cùng.'),
   ('Phút 25–30 – Sửa và kể lại.', 'Con thử thêm một cách làm cầu khỏe hơn.')], [
   ('Kết quả 2 lần lệch nhau nhiều:', 'thử lần 3, rồi chọn số ở giữa.'),
   ('Nhắn bố 1 câu:', 'cầu nào chở được nhiều thìa nhất.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con chỉ cho ai đó nếp gấp trên thùng các-tông.', '<strong>Sau 1 tuần:</strong> con thử làm cầu bằng giấy báo, so với giấy A4.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn kỹ thuật lớp K–2 của Mỹ yêu cầu trẻ phân tích dữ liệu từ việc thử 2 vật được làm để giải cùng một vấn đề, so sánh điểm mạnh, điểm yếu của mỗi cái ({NGSS_ETS}).'),
   lb('Suy luận', 'Gấp nếp làm tờ giấy cứng hơn khi bị uốn, nên cầu gấp nếp thường chở được nhiều hơn. Kết quả phụ thuộc cách gấp và khoảng cách giữa 2 chồng sách.'),
   lb('Đánh giá chuyên môn', 'Dùng thìa nước làm vật nặng để tránh vật nhỏ con nhỏ có thể nuốt; cách này do daynentang.com chọn.'), EXT]))
])

make('g23', 'Bài giá trị tuần 23: kết thúc và bắt đầu. Hết năm lớp 2, con gọi tên cảm xúc khi chia tay, làm trang "Điều con nhớ về lớp 2" và chuẩn bị cho lớp mới.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 23, buổi 3', '20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> gọi tên được ít nhất 2 cảm xúc khi năm học sắp hết (vui, tiếc, lo…), làm 1 trang "Điều con nhớ về lớp 2" và nói 1 câu chào tạm biệt với cô hoặc bạn.',
   '<strong>Con nhỏ:</strong> vẫy tay "bye bye" khi chơi trò chào tạm biệt.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy, bút sáp, ảnh lớp (nếu có).', 'Thẻ cảm xúc của bài G7 "Thám tử cảm xúc" (nếu còn).'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Mọi thứ đều có lúc bắt đầu và lúc kết thúc: một ngày, một quyển truyện, một năm học. Kết thúc rồi lại có cái mới bắt đầu."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   '<strong>Gọi tên cảm xúc:</strong> "Nghĩ đến ngày cuối năm học, con thấy thế nào?" Con chọn thẻ hoặc vẽ mặt. Có thể có nhiều cảm xúc cùng lúc; tất cả đều được.',
   '<strong>Trang "Điều con nhớ về lớp 2":</strong> chia 3 ô theo sơ đồ: Một điều vui – Một điều con học được – Một người con muốn cảm ơn.',
   '<strong>Câu chào tạm biệt:</strong> con chọn 1 câu để nói với cô hoặc một bạn, ví dụ "Con cảm ơn cô năm nay đã…", "Hè vui nhé, lớp 3 gặp lại".',
   '<strong>Nhìn tới:</strong> "Lớp 3 có gì con mong? Có gì con lo?" Ghi điều lo vào một tờ riêng; bố mẹ giữ để cùng tìm cách trước khi vào năm học.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Chơi trò "chào tạm biệt": búp bê đi về, em vẫy tay "bye bye".', 'Búp bê quay lại, em vẫy "xin chào".'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vừa vui vừa tiếc cùng lúc có được không?', 'Khi kết thúc một việc, mình có thể mang theo điều gì?', 'Bạn nào trong lớp con muốn hè này vẫn gặp?'])),
 sec(6,'An toàn', ul(['Không hỏi dồn, không ép con nói cảm xúc. Con chưa muốn nói thì hẹn lúc khác.',
   'Bố mẹ không nhận xét cô, trường hay chương trình học trước mặt con; chỉ hỏi con thấy thế nào.',
   'Nếu con lo lắng nhiều, ngủ kém kéo dài vì chuyện lớp mới, nói chuyện với cô giáo hoặc người có chuyên môn.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy, bút sáp, thẻ cảm xúc nếu có. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', '"Kết thúc rồi lại bắt đầu."'),
   ('Phút 2–7 – Gọi tên cảm xúc.', 'Con chọn thẻ hoặc vẽ mặt.'),
   ('Phút 7–15 – Trang 3 ô.', 'Vui – Học được – Muốn cảm ơn.'),
   ('Phút 15–20 – Câu chào và nhìn tới.', 'Con chọn câu chào; ghi điều lo về lớp 3.')], [
   ('Con nói "con buồn":', 'nhắc lại "Con buồn vì sắp xa bạn", rồi im lặng ngồi cạnh con một chút.'),
   ('Nhắn bố 1 câu:', 'người con muốn cảm ơn nhất ở lớp 2.')])),
 sec(8,'Ôn lại', ul(['<strong>Ngày cuối năm học:</strong> con nói câu chào đã chọn.', '<strong>Cuối hè:</strong> mở lại tờ "điều lo", xem điều nào đã hết lo.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} xếp việc nhận ra và gọi tên cảm xúc của mình vào năng lực tự nhận thức.'),
   lb('Đánh giá chuyên môn', 'Trang "Điều con nhớ" 3 ô và tờ "điều lo" do daynentang.com thiết kế; chưa có nghiên cứu đo riêng.'), EXT]))
])

# =================== TUẦN 24 ===================
make('t24', 'Bài thói quen tuần 24: giữ giờ ngủ mùa hè. Nghỉ học không có nghĩa là thức khuya: con tự làm thẻ giờ đi ngủ và giờ dậy, và giữ đều cả tuần.',
 ['Mạch A – Thói quen (Ngón cái + Ngón giữa)', 'Tuần 24, buổi 1', '15 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> giữ giờ đi ngủ và giờ dậy như ngày đi học (lệch không quá khoảng nửa giờ) ít nhất 5/7 tối, tự tích thẻ ngủ mỗi sáng.',
   '<strong>Con nhỏ:</strong> cùng anh làm "3 việc trước khi ngủ": đánh răng, đọc truyện, tắt đèn.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Bìa cứng làm thẻ ngủ 7 ngày.', 'Đồng hồ (kim hoặc số) để con xem giờ.', 'Một quyển truyện cho giờ đọc trước khi ngủ.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Trong lúc con ngủ, cơ thể lớn lên và đầu óc cất bài học vào chỗ nhớ. Hè rồi, mình vẫn giữ giờ ngủ nhé."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (10–12 phút)</h3>' + ol([
   'Cùng con nhìn lại giờ ngủ và giờ dậy ngày đi học. Viết 2 giờ đó lên thẻ.',
   'Con đếm trên đồng hồ: từ giờ ngủ đến giờ dậy là bao nhiêu tiếng? (đếm từng tiếng một)',
   'Con chọn 3 việc trước khi ngủ theo sơ đồ (ví dụ: tắm, đánh răng, đọc truyện) và vẽ lên thẻ.',
   'Mỗi sáng: ngủ đúng giờ tối qua thì con tô một ô.',
   'Màn hình tắt ít nhất 1 giờ trước giờ ngủ; đây là việc của cả nhà, không riêng con.']) +
   '<h3>Con nhỏ (3 phút)</h3>' + ol(['Anh dắt em làm 3 việc: đánh răng, chọn truyện, tắt đèn.', 'Em nói "chúc ngủ ngon".'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Hôm nào ngủ muộn, sáng hôm sau con thấy thế nào?', 'Vì sao hè rồi vẫn nên dậy đúng giờ?', 'Nếu nhà có khách ở lại muộn, mình làm sao?'])),
 sec(6,'An toàn', ul(['Phòng ngủ mát, thoáng; quạt, điều hòa đặt ở chỗ an toàn.', 'Nếu con ngáy to, ngừng thở khi ngủ hoặc mệt kéo dài dù ngủ đủ, hỏi bác sĩ.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('bìa cứng, đồng hồ, một quyển truyện. Tổng 15 phút.', [
   ('Phút 0–2 – Mở đầu.', '"Ngủ là lúc cơ thể lớn lên."'),
   ('Phút 2–10 – Làm thẻ.', 'Ghi giờ ngủ, giờ dậy; vẽ 3 việc trước khi ngủ.'),
   ('Phút 10–15 – Tập.', 'Tối nay làm đúng 3 việc, sáng mai tô ô đầu tiên.')], [
   ('Ngày bố đi vắng:', 'giữ nguyên giờ; gọi video cho bố trước giờ tắt màn hình.'),
   ('Nhắn bố 1 câu:', 'tuần này con tô được mấy ô.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi sáng:</strong> tô ô ngủ.', '<strong>Suốt hè:</strong> giữ thẻ ngủ; 2 tuần trước khai giảng xem lại giờ dậy.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{AASM} khuyến nghị trẻ 6–12 tuổi ngủ 9–12 giờ mỗi 24 giờ, đều đặn; trẻ 1–2 tuổi ngủ 11–14 giờ, tính cả giấc ngày.'),
   lb('Suy luận', 'Giữ giờ ngủ gần như ngày đi học giúp con vào năm học mới dễ hơn. Mức lệch "khoảng nửa giờ" do chúng tôi chọn, chưa có nghiên cứu đo riêng.'),
   lb('Đánh giá chuyên môn', 'Thẻ ngủ 7 ô và "3 việc trước khi ngủ" do daynentang.com thiết kế.'), EXT]))
])

make('k24', 'Bài khoa học tuần 24: mái che cho khối đá. Con thiết kế và làm một mái che từ đồ có sẵn, rồi thử xem khối đá dưới mái che có tan chậm hơn khối đá ngoài nắng không.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 24, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> vẽ thiết kế, làm một mái che từ đồ có sẵn, thử với 2 khối đá (một dưới mái che, một ngoài nắng), ghi kết quả bằng hình và sửa mái che một lần.',
   '<strong>Con nhỏ:</strong> ngồi dưới mái che to (ô, chiếu căng) và nói "mát".'])),
 sec(2,'Chuẩn bị (tối hôm trước + 5 phút)', ul([ICE, 'Đồ làm mái che: bìa các-tông, giấy bạc, vải cũ, que đũa, đất nặn, lá to.', '2 đĩa nhựa giống nhau, đồng hồ, sổ quan sát, bài vẽ K22.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Tuần trước đá trên giấy đen tan nhanh. Hôm nay con là kỹ sư: làm sao giữ khối đá lâu nhất ngoài nắng?"</p>'),
 sec(4,'Hoạt động chính – Hỏi → Vẽ → Làm → Thử → Sửa', '<h3>Con lớn (25 phút)</h3>' + ol([
   '<strong>Hỏi:</strong> cái gì làm đá tan nhanh? (nắng chiếu thẳng). Vậy cần chặn cái gì?',
   '<strong>Vẽ:</strong> con vẽ mái che vào sổ trước khi làm: dùng gì, dựng thế nào, to bao nhiêu.',
   '<strong>Làm (10 phút):</strong> con tự dựng mái che che được cả đĩa.',
   '<strong>Thử:</strong> đặt 2 đĩa ra nắng cùng lúc, một đĩa dưới mái che. Sau 10 và 20 phút, vẽ cỡ 2 khối đá.',
   '<strong>Sửa:</strong> mái che có chỗ nào để nắng lọt vào? Con sửa một chỗ, ghi "bản 2".']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Căng một tấm chiếu hoặc mở ô che chỗ em ngồi.', 'Hỏi "Trong này nắng hay mát?" Em nói "mát".'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vật liệu nào che tốt nhất? Vì sao con nghĩ vậy?', 'Ngoài đời, người ta làm gì để che nắng? (mái hiên, ô, cây)', 'Nếu được trồng một cây cho nhà mình, con trồng ở đâu để có bóng mát?'])),
 sec(6,'An toàn', ul(['Làm vào sáng sớm hoặc chiều; con đội mũ, chờ trong bóng râm.', 'Que đũa có đầu nhọn: bố mẹ cắm hộ, để xa mặt con nhỏ.', f'Con nhỏ không ngậm đá. {SMALL}'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('2 khối đá làm từ tối hôm trước, bìa, giấy bạc hoặc vải, que, đất nặn, 2 đĩa. Tổng 30 phút.', [
   ('Phút 0–3 – Mở đầu.', 'Nhắc kết quả K22.'),
   ('Phút 3–8 – Vẽ thiết kế.', 'Con vẽ trước khi làm.'),
   ('Phút 8–18 – Làm và đặt đá.', 'Con dựng mái che; 2 đĩa ra nắng cùng lúc.'),
   ('Phút 18–30 – Thử và sửa.', 'Vẽ sau 10, 20 phút; sửa một chỗ.')], [
   ('Mái che đổ:', 'đó là thông tin để sửa, không phải thất bại; hỏi "Lần sau làm chân thế nào?"'),
   ('Nhắn bố 1 câu:', 'ảnh mái che bản 2 của con.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con chỉ ra 3 thứ che nắng trên đường đi.', '<strong>Trong hè:</strong> con làm mái che cho chậu cây con chăm (bài T9, T11) vào ngày nắng gắt.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn khoa học mẫu giáo của Mỹ yêu cầu trẻ dùng dụng cụ, vật liệu để thiết kế và làm vật che giảm sức nóng của ánh nắng lên một chỗ, ví dụ ô, mái che, lều ({NGSS_SUN}).'),
   lb('Đã xác nhận', f'Chuẩn kỹ thuật K–2 yêu cầu so sánh kết quả thử để thấy điểm mạnh, điểm yếu của thiết kế ({NGSS_ETS}).'),
   lb('Đánh giá chuyên môn', 'Bài nối với K22 (giấy đen, giấy trắng) do daynentang.com thiết kế.'), EXT]))
])

make('g24', 'Bài giá trị tuần 24: nhìn lại 24 tuần, chào hè. Cả nhà kể điều mình tự hào, con chọn 3 thói quen mang theo vào mùa hè, bố mẹ nhìn lại cả khóa.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 24, buổi 3', '20 phút + 15 phút bố mẹ nhìn lại'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> kể 1 điều con tự hào trong 24 tuần, chọn 3 thói quen mang theo vào hè và vẽ "Bàn tay mùa hè" của con.',
   '<strong>Con nhỏ:</strong> áp bàn tay lên giấy để anh vẽ quanh.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy to, bút sáp.', 'Sổ quan sát, các trang con vẽ trong khóa (nếu còn).', '<a href="/cong-cu/bang-quan-sat/">Bảng quan sát 0–1–2</a> nếu bố mẹ muốn chấm thêm.'])),
 sec(3,'Mở đầu (2 phút)', '<p>Cả nhà ngồi vòng tròn. Lần lượt mỗi người nói: "Từ hồi bắt đầu đến giờ, mình tự hào vì…". Bố mẹ nói trước.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   'Lật lại sổ quan sát và các trang đã vẽ. Con chọn 3 trang thích nhất, kể cho cả nhà.',
   'Vẽ quanh bàn tay con lên giấy to. Mỗi ngón ghi một thói quen mang vào hè (ví dụ: bình nước, 3 thứ trước khi ra nắng, giờ ngủ, sổ quan sát, hỏi trước khi mượn).',
   'Ngón còn trống: con tự đặt một điều muốn thử trong hè.',
   'Dán "Bàn tay mùa hè" cạnh lịch hè (bài T23).']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Vẽ quanh bàn tay em cạnh bàn tay anh.', 'Em dán hình mặt trời vào.']) +
   '<h3>Bố mẹ (sau buổi, 15 phút): nhìn lại 24 tuần</h3>' + ol([
   'Thói quen nào con đã tự làm không cần nhắc? Thói quen nào cần dạy lại?',
   'Nếu muốn, chấm bảng quan sát cột tuần 24 và so với tuần 12, 20.',
   'Đếm lại số lần khen cụ thể và la mắng trong 3 ngày.',
   'Chọn cho hè: nghỉ, dạy lại các tuần con thích, hay chuyển sang khóa khác.',
   'Nếu muốn, <a href="/chia-se/?bai=g3-g24#gui">chia sẻ</a> kết quả (ẩn danh hoặc công khai).'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Việc nào lúc đầu khó, giờ con làm được?', 'Hè này con muốn học thêm điều gì?', 'Ai đã giúp con nhiều nhất trong năm học?'])),
 sec(6,'An toàn', ul(['Bàn tay mùa hè chỉ để con tự nhắc mình, không phải bảng thưởng phạt.', 'Kết quả bảng quan sát chỉ để gia đình tự theo dõi, không so sánh các con với nhau.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy to, bút sáp, sổ quan sát. Tổng 20 phút + 15 phút nhìn lại.', [
   ('Phút 0–3 – Vòng tự hào.', 'Mẹ nói trước, rồi đến con.'),
   ('Phút 3–8 – Lật sổ.', 'Con kể 3 trang thích nhất.'),
   ('Phút 8–20 – Bàn tay mùa hè.', 'Vẽ quanh tay, ghi thói quen, dán cạnh lịch hè.'),
   ('Sau buổi – Nhìn lại.', 'Mẹ ghi 3 dòng, gửi bố để cùng bàn kế hoạch hè.')], [
   ('Bố đi vắng:', 'gửi bố ảnh "Bàn tay mùa hè" và hẹn con kể qua điện thoại.'),
   ('Nhắn bố 1 câu:', 'điều con tự hào nhất.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tuần trong hè:</strong> con chạm từng ngón "Bàn tay mùa hè", tự hỏi đã làm chưa.', '<strong>Trước khai giảng:</strong> cả nhà nhìn lại bàn tay, chọn thói quen mang vào lớp 3.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} đưa việc nhận ra điểm mạnh của mình và đặt mục tiêu cá nhân vào nhóm năng lực tự nhận thức và tự quản lý.'),
   lb('Đánh giá chuyên môn', '"Bàn tay mùa hè" do daynentang.com thiết kế; chưa có nghiên cứu đo riêng cho trẻ 2–8 tuổi.'),
   lb('Đánh giá chuyên môn', 'Một gia đình tự so sánh trước và sau 24 tuần, không có nhóm đối chứng; thay đổi có thể do con lớn lên.'), EXT]))
])
print('weeks 21-24 built')
