import illus5  # noqa: F401  (tạo hình tuần 17–20 trước khi dựng trang)
from lessons import lesson, sec, JOURNAL

# Phần mở rộng 2 "Bàn tay quan sát" (tuần 17–20), soạn 10/12/2026, bản chưa dạy thử.
# Con dùng năm ngón tay để nhìn kỹ, ghi lại, tự sửa và dạy lại: sổ quan sát, sinh vật nhỏ, hạt bay, đất và nước.
# Nguồn tra ngày 10/12/2026.

U = '/khoa-hoc/gia-dinh-2-8/'
def url(w, slug): return f'{U}tuan-{w}/{slug}/'
HARVARD = '<a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Harvard Center on the Developing Child</a>'
WATER = '<a href="https://www.cpsc.gov/Newsroom/News-Releases/2012/In-Home-Danger-CPSC-Warns-of-Children-Drowning-in-Bathtubs-Bath-Seats-and-Buckets-More-than-400-deaths-estimated-over-a-five-year-period/">CPSC, Hoa Kỳ</a>'
CASEL = '<a href="https://casel.org/what-is-sel/">CASEL</a>'
NGSS_LS4 = '<a href="https://nextgenscience.org/pe/2-ls4-1-biological-evolution-unity-and-diversity">NGSS 2-LS4-1</a>'
NGSS_PS12 = '<a href="https://www.nextgenscience.org/pe/2-ps1-2-matter-and-its-interactions">NGSS 2-PS1-2</a>'
NGSS_ETS = '<a href="https://www.nextgenscience.org/pe/k-2-ets1-3-engineering-design">NGSS K-2-ETS1-3</a>'
MD10 = '<a href="https://www2.cde.ca.gov/cacs/id/web/327">chuẩn Toán lớp 2 Common Core 2.MD.10 (bản của bang California)</a>'
BUGS = '<a href="https://yardandgarden.extension.iastate.edu/article/2021/01/distinguishing-insect-relatives">Iowa State University Extension</a>'
SAMARA = '<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC8103264">Nave và cộng sự 2021, <em>Biomimetics</em></a>'
MOON = '<a href="https://science.nasa.gov/moon-phases/">NASA – Moon Phases</a>'
TEACH = '<a href="https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-learning-by-teaching-fiorella.pdf">Fiorella, "Learning by Teaching"</a>'
SMALL = 'Mọi vật trong tầm với của con nhỏ phải to hơn lõi giấy vệ sinh.'

L = {
 't17': (17, 't17-so-quan-sat-2-phut', 'T17', 'Sổ quan sát 2 phút mỗi tối'),
 'k17': (17, 'k17-ai-song-quanh-nha', 'K17', 'Ai sống quanh nhà mình?'),
 'g17': (17, 'g17-moi-nguoi-mot-khac', 'G17', 'Mỗi người một khác'),
 't18': (18, 't18-viec-to-cat-nho', 'T18', 'Việc to, cắt nhỏ'),
 'k18': (18, 'k18-hat-bay-xa', 'K18', 'Hạt bay xa: chong chóng giấy'),
 'g18': (18, 'g18-can-dam-nho', 'G18', 'Can đảm nhỏ'),
 't19': (19, 't19-tu-doc-lai-tu-sua', 'T19', 'Tự đọc lại, tự sửa'),
 'k19': (19, 'k19-dat-nao-giu-nuoc', 'K19', 'Đất nào giữ nước cho cây?'),
 'g19': (19, 'g19-vui-khi-ban-lam-duoc', 'G19', 'Vui khi bạn làm được'),
 't20': (20, 't20-con-lam-thay-giao', 'T20', 'Con làm thầy giáo'),
 'k20': (20, 'k20-so-quan-sat-ke-gi', 'K20', 'Sổ quan sát kể gì?'),
 'g20': (20, 'g20-mon-qua-khong-can-mua', 'G20', 'Món quà không cần mua và nhìn lại 20 tuần'),
}
ORDER = ['t17','k17','g17','t18','k18','g18','t19','k19','g19','t20','k20','g20']
def link(k):
    w, slug, code, title = L[k]; return (url(w, slug), f'{code} – {title}')
def make(k, desc, meta, sections):
    w, slug, code, title = L[k]; i = ORDER.index(k)
    prev = link(ORDER[i-1]) if i else (U + 'tuan-16/g16-thu-cam-on/', 'G16 – Thư cảm ơn và nhìn lại 16 tuần')
    nxt = link(ORDER[i+1]) if i < len(ORDER)-1 else (U + 'tuan-21/t21-binh-nuoc-cua-con/', 'T21 – Bình nước của con')
    lesson(slug, code, title, '', desc, meta, sections, prev=prev, nxt=nxt, week=w, draft=True)
def mom(need, steps, notes):
    li = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in steps)
    nt = ''.join(f'<p><strong>{a}</strong> {b}</p>' for a, b in notes)
    return f'<div class="mom"><p><em>Mẹ chỉ cần: {need}</em></p><ol>{li}</ol>{nt}</div>'
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def lb(label, text): return f'<span class="label">[{label}]</span> {text}'
EXT = lb('Đánh giá chuyên môn', 'Tuần 17–20 là phần mở rộng thứ hai "Bàn tay quan sát" do daynentang.com soạn thêm: con nhìn kỹ, ghi lại, tự sửa và dạy lại. Chưa dạy thử.')

# =================== TUẦN 17 ===================
make('t17', 'Bài thói quen tuần 17: mỗi tối con ghi 2 phút vào sổ quan sát (trời, trăng, một cái cây). Ghi đều mỗi ngày, rồi tuần 20 đọc lại xem sổ kể gì.',
 ['Mạch A – Thói quen (Ngón cái + Ngón trỏ)', 'Tuần 17, buổi 1', '15 phút + 2 phút mỗi tối'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> tự làm sổ quan sát, ghi mỗi tối 1 dòng hoặc 1 hình (trời, trăng, một cái cây), ít nhất 5/7 tối trong tuần.',
   '<strong>Con nhỏ:</strong> chỉ tay lên trời và nói "trăng" hoặc "mây" khi được bế ra cửa sổ.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['1 cuốn vở mỏng hoặc 8 tờ giấy gấp đôi, ghim lại.', 'Bút chì, bút sáp.', 'Một chỗ nhìn được bầu trời phía tây lúc chập tối (cửa sổ, ban công có lan can, sân).', 'Một cái cây hoặc chậu cây con nhìn thấy mỗi ngày.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Nhà khoa học không nhớ hết mọi thứ. Họ ghi lại. Hôm nay con có cuốn sổ của nhà khoa học."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (10–12 phút)</h3>' + ol([
   'Con trang trí bìa sổ và viết tên sổ (ví dụ "Sổ quan sát của …").',
   'Mỗi trang kẻ 3 ô theo sơ đồ: <strong>Trời</strong> (nắng, mây, mưa) – <strong>Trăng</strong> (vẽ hình con thấy, hoặc ghi "không thấy") – <strong>Cây</strong> (một điều mới: lá non, hoa, quả).',
   'Ghi thử trang đầu ngay hôm nay. Ghi ngày ở góc trang.',
   'Chọn giờ ghi cố định, gắn với một việc có sẵn: ví dụ ngay sau bữa tối, trước giờ tắm.',
   'Đặt sổ và bút ở một chỗ cố định, dễ thấy.']) +
   '<h3>Con nhỏ (3 phút)</h3>' + ol(['Bế con ra cửa sổ, cùng nhìn trời: "Trăng đâu? Mây đâu?"', 'Con vẽ một vệt sáp vào góc trang của anh.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Nếu không ghi, sau 1 tuần con có nhớ hôm thứ 3 trời thế nào không?', 'Trăng hôm nay giống hay khác hôm qua?', 'Con muốn ghi thêm điều gì vào sổ?'])),
 sec(6,'An toàn', ul(['Ban công, cửa sổ tầng cao: con chỉ đứng nhìn khi có người lớn bên cạnh; không trèo lên ghế, lan can.', 'Không nhìn thẳng vào Mặt Trời. Ghi trời buổi sáng thì nhìn mây, không nhìn chỗ chói.',
   'Ghi sổ 2 phút rồi đi tắm, đi ngủ đúng giờ. Sổ không làm trễ giờ ngủ.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('1 cuốn vở mỏng, bút chì, bút sáp. Tổng 15 phút hôm đầu, 2 phút các tối sau.', [
   ('Phút 0–2 – Mở đầu.', '"Nhà khoa học ghi lại."'),
   ('Phút 2–10 – Làm sổ.', 'Con lớn trang trí bìa, kẻ 3 ô cho trang đầu.'),
   ('Phút 10–15 – Ghi trang đầu.', 'Cùng nhìn trời, ghi. Con nhỏ vẽ một vệt sáp.'),
   ('Các tối sau – 2 phút.', 'Mẹ chỉ nhắc "Đến giờ sổ quan sát", không ghi hộ.')], [
   ('Lỡ một tối:', 'bỏ qua, không ghi bù. Sổ có ô trống cũng là dữ liệu thật.'),
   ('Nhắn bố 1 câu:', 'ảnh một trang sổ con thích.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tối:</strong> 2 phút ghi sổ.', '<strong>Sau 1 tuần:</strong> đếm số tối con đã ghi. Mục tiêu: 5/7. Giữ sổ đến tuần 20 để làm bài K20.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{HARVARD} có hoạt động luyện chức năng điều hành cho trẻ 5–7 tuổi, gồm tự theo dõi và ghi nhớ việc mình làm.'),
   lb('Đã xác nhận', f'Mặt Trăng đổi hình dạng nhìn thấy theo một chu kỳ khoảng 29,5 ngày ({MOON}). Vài tối sau ngày trăng non (mùng 1 âm lịch), trăng lưỡi liềm hiện ở trời phía tây lúc chập tối.'),
   lb('Suy luận', 'Gắn việc mới vào một việc có sẵn (sau bữa tối) giúp dễ nhớ hơn. Chúng tôi chưa tìm được nghiên cứu đo riêng cách này ở trẻ 7 tuổi.'),
   lb('Đánh giá chuyên môn', 'Sổ 3 ô "trời – trăng – cây" do daynentang.com thiết kế.'), EXT]))
])

make('k17', 'Bài khoa học tuần 17: ai sống quanh nhà mình? Con đi tìm sinh vật nhỏ, đếm chân, phân biệt côn trùng và nhện, nhìn mà không bắt.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 17, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> tìm và vẽ ít nhất 4 sinh vật nhỏ ở 2 chỗ khác nhau (bồn cây và chân tường), đếm chân để chia nhóm "6 chân" và "8 chân", và nói chỗ nào có nhiều loại hơn.',
   '<strong>Con nhỏ:</strong> chỉ vào một con kiến hoặc con bướm và nói "con".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Kính lúp (nếu có), giấy, bút chì.', 'Bảng 2 cột: Chỗ 1 – Chỗ 2. Mỗi con vật con thấy, vẽ một hình nhỏ.', 'Mũ, dép kín mũi.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Ngoài kia có bao nhiêu con vật nhỏ mà mình chưa từng để ý? Con đoán một con số."</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20–25 phút)</h3>' + ol([
   '<strong>Đoán:</strong> chỗ nào có nhiều loại con vật hơn, bồn cây hay chân tường?',
   '<strong>Quan sát chỗ 1:</strong> ngồi yên 3 phút nhìn bồn cây. Thấy con nào, vẽ vào cột 1. Bố mẹ lật một viên gạch hay hòn đá, lật về phía mình để con vật chạy ra phía kia; xem xong đặt lại đúng chỗ.',
   '<strong>Quan sát chỗ 2:</strong> làm như vậy ở chân tường hoặc gốc cây khác.',
   '<strong>Đếm chân:</strong> với con nào đứng yên, đếm chân bằng kính lúp. 6 chân xếp nhóm côn trùng (kiến, bọ, bướm); 8 chân xếp nhóm nhện.',
   '<strong>Kể lại:</strong> chỗ nào nhiều loại hơn? Vì sao con nghĩ vậy? (có lá, có ẩm, có thức ăn)']) +
   '<h3>Con nhỏ (5–10 phút)</h3>' + ol(['Bế con ngồi xem đàn kiến đi thành hàng.', 'Nói nhỏ: "Kiến đi về nhà." Con chỉ theo.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Con vật nào làm con bất ngờ?', 'Vì sao mình đặt viên gạch lại đúng chỗ cũ?', 'Giun đất có chân không? Nó xếp vào nhóm nào? (không phải côn trùng, không phải nhện)'])),
 sec(6,'An toàn', ul(['Chỉ nhìn, không chạm tay. Tránh xa ong, kiến lửa, rết, bọ cạp, sâu róm (lông gây ngứa, rát).',
   'Bố mẹ lật đá, gạch; con không thò tay vào hốc, khe tối.', 'Đi dép kín mũi; rửa tay bằng xà phòng sau buổi.', SMALL])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy, bút chì, kính lúp nếu có. Tổng 25 phút ở sân hoặc công viên gần nhà.', [
   ('Phút 0–3 – Mở đầu.', 'Con đoán sẽ thấy mấy con.'),
   ('Phút 3–18 – Hai chỗ.', 'Mỗi chỗ ngồi yên 3 phút, vẽ con vật thấy được. Mẹ lật gạch về phía mình rồi đặt lại.'),
   ('Phút 18–25 – Đếm chân và kể lại.', 'Chia nhóm 6 chân, 8 chân. Rửa tay.')], [
   ('Không thấy con nào:', 'thử lại sau mưa hoặc lúc chiều mát. "Không thấy" cũng là kết quả, ghi lại.'),
   ('Nhắn bố 1 câu:', 'con vật con thích nhất.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con kể lại cách phân biệt côn trùng và nhện.', '<strong>Sau 1 tuần:</strong> ghi vào sổ quan sát một con vật nhỏ con gặp trong tuần.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn khoa học lớp 2 của Mỹ yêu cầu trẻ quan sát thực vật và động vật để so sánh sự đa dạng của sự sống ở những nơi sống khác nhau ({NGSS_LS4}).'),
   lb('Đã xác nhận', f'Côn trùng trưởng thành có 3 đôi chân (6 chân); nhện, ve, mạt thuộc nhóm hình nhện, có 4 đôi chân (8 chân) và không có râu ({BUGS}).'),
   lb('Đánh giá chuyên môn', 'Cách lật đá về phía mình và đặt lại chỗ cũ là thói quen thường dạy trong hoạt động tìm sinh vật ngoài trời, được daynentang.com viết lại.'), EXT]))
])

make('g17', 'Bài giá trị tuần 17: mỗi người một khác. Con tìm điều giống và điều khác giữa mình và người khác, và tập nói "khác không phải là sai".',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 17, buổi 3', '15–20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> nói được 2 điều giống và 2 điều khác giữa con và một người trong nhà, và dùng câu "Bạn thích… còn mình thích…, không sao cả" ít nhất 1 lần trong tuần.',
   '<strong>Con nhỏ:</strong> chỉ vào bàn tay mình và bàn tay anh: "to" và "nhỏ".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy, bút sáp. Hai vòng tròn giao nhau vẽ sẵn (sơ đồ giống – khác).', 'Vài quả hoặc đồ vật cùng loại nhưng khác nhau (2 quả chuối to nhỏ, 2 chiếc lá).'])),
 sec(3,'Mở đầu (2 phút)', '<p>Đưa con 2 chiếc lá cùng cây: "Hai lá này giống nhau không? Tìm thử một chỗ khác." Không có hai chiếc lá giống hệt nhau.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (12–15 phút)</h3>' + ol([
   'Con chọn một người trong nhà để so. Hai người cùng trả lời: món ăn thích nhất, màu thích, việc làm giỏi, điều sợ.',
   'Ghi câu trả lời vào sơ đồ hai vòng tròn: giống nhau ghi ở giữa, khác nhau ghi hai bên.',
   'Hỏi con: "Bố thích ăn cay, con không thích. Ai đúng?" Chờ con trả lời. Nói: "Khác không phải là sai."',
   'Đổi vai: con kể một bạn ở lớp khác mình ở điểm nào (không nói tên nếu con không muốn), và một điều bạn làm giỏi.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Áp bàn tay con nhỏ lên bàn tay anh: "Tay anh to, tay em nhỏ."', 'Cùng vẽ quanh hai bàn tay trên một tờ giấy.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Nếu ai cũng giống hệt nhau, chơi có vui không?', 'Khi bạn thích điều mình không thích, mình nói gì cho tử tế?', 'Có điều khác nào làm con thấy khó? Mình làm gì?'])),
 sec(6,'An toàn', ul(['Không so sánh hai con theo kiểu "anh giỏi hơn em". So để hiểu, không xếp hạng.', 'Nếu con kể bạn bị chê vì khác, nghe con hết rồi mới nói; hỏi "Lúc đó con làm gì? Ai có thể giúp?"'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('2 chiếc lá, giấy vẽ 2 vòng tròn. Tổng 15 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Tìm chỗ khác trên 2 chiếc lá.'),
   ('Phút 2–10 – Hai vòng tròn.', 'Mẹ và con lớn trả lời 4 câu, ghi giống ở giữa, khác hai bên.'),
   ('Phút 10–15 – Bàn tay.', 'Vẽ quanh tay anh và tay em.')], [
   ('Câu mẫu khi hai con khác ý:', '"Con thích đỏ, em thích xanh. Cả hai đều được."'),
   ('Nhắn bố 1 câu:', 'một điều con thấy mình giống bố.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi bữa tối:</strong> một người kể một điều mình thích mà người khác không thích, cả nhà nói "không sao cả".', '<strong>Sau 1 tuần:</strong> con kể một lần con nói "khác không phải là sai".'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} mô tả nhận thức xã hội là khả năng hiểu góc nhìn và đồng cảm với người khác, kể cả người có hoàn cảnh, văn hóa khác mình; gồm cả việc nhận ra điểm mạnh của người khác.'),
   lb('Đánh giá chuyên môn', 'Sơ đồ hai vòng tròn và câu "khác không phải là sai" do daynentang.com chọn cho lứa tuổi này.'), EXT]))
])

# =================== TUẦN 18 ===================
make('t18', 'Bài thói quen tuần 18: việc to, cắt nhỏ. Con chia một việc lớn (dọn góc đồ chơi) thành 3–4 bước nhỏ, làm từng bước và tích.',
 ['Mạch A – Thói quen (Ngón giữa + Ngón trỏ)', 'Tuần 18, buổi 1', '20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> tự chia một việc to thành 3–4 bước nhỏ, vẽ thành dải bước, làm và tích từng bước; làm được ở 2 việc khác nhau trong tuần.',
   '<strong>Con nhỏ:</strong> cất đồ theo từng rổ khi được đưa rổ: "Rổ xe trước, rổ khối sau."'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Một việc to thật: góc đồ chơi bừa, chồng sách lộn xộn, hoặc giỏ đồ sạch cần gấp.', 'Dải giấy dài chia 4 ô, bút sáp.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Ăn một cái bánh chưng to thì làm sao? Ăn cả cái một lúc, hay cắt thành miếng?" Nghe con trả lời.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   'Đứng nhìn việc to. Hỏi con: "Nhìn cả đống thì thấy thế nào?" (ngại, mệt, không biết bắt đầu)',
   'Cắt nhỏ: con tự nghĩ 3–4 bước. Ví dụ dọn góc đồ chơi: nhặt sách lên giá – xe vào rổ xe – khối vào hộp – lau sàn.',
   'Vẽ mỗi bước vào một ô trên dải giấy.',
   'Làm bước 1, tích. Nghỉ 10 giây, thở một hơi. Làm bước 2. Cứ thế đến hết.',
   'Hỏi lại: "Làm từng bước nhỏ thấy thế nào so với nhìn cả đống?"']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Đưa con rổ xe: "Em cất xe vào đây."', 'Xong rổ xe mới đưa rổ khối.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Bước nào khó nhất? Có cần cắt nhỏ hơn nữa không?', 'Ở trường, việc nào to mà con có thể cắt nhỏ? (bài tập dài, trực nhật)', 'Bố mẹ có việc to nào cần cắt nhỏ không?'])),
 sec(6,'An toàn', ul(['Đồ nặng, đồ trên cao: con gọi người lớn, không trèo.', 'Mỗi bước vừa sức; việc to quá với tuổi con (dọn cả nhà) thì bố mẹ làm phần lớn.', SMALL])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('một góc đồ chơi bừa, dải giấy 4 ô, bút sáp. Tổng 20 phút.', [
   ('Phút 0–2 – Mở đầu.', 'Câu hỏi cái bánh chưng.'),
   ('Phút 2–7 – Cắt nhỏ.', 'Con lớn tự nghĩ và vẽ 3–4 bước. Mẹ chỉ hỏi "Rồi sao nữa?"'),
   ('Phút 7–18 – Làm và tích.', 'Con lớn làm từng bước. Con nhỏ cất theo rổ.'),
   ('Phút 18–20 – Hỏi lại.', '"Làm từng bước thấy thế nào?"')], [
   ('Nếu con bỏ dở giữa chừng:', 'khen bước đã xong, hẹn làm tiếp bước sau vào giờ cụ thể. Dải giấy giữ chỗ cho con.'),
   ('Nhắn bố 1 câu:', 'việc to con đã cắt nhỏ.')])),
 sec(8,'Ôn lại', ul(['<strong>Trong tuần:</strong> con tự cắt nhỏ thêm 1 việc (gấp đồ, xếp cặp).', '<strong>Sau 1 tuần:</strong> đếm số việc con tự chia bước. Mục tiêu: 2 việc.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} xếp kỹ năng lập kế hoạch và sắp xếp công việc vào nhóm năng lực tự quản lý.'),
   lb('Đã xác nhận', f'{HARVARD} có hoạt động luyện lập kế hoạch theo từng bước cho trẻ 5–7 tuổi.'),
   lb('Đánh giá chuyên môn', 'Dải bước 4 ô và câu "việc to, cắt nhỏ" do daynentang.com thiết kế.'), EXT]))
])

make('k18', 'Bài khoa học tuần 18: hạt bay xa. Con làm chong chóng giấy giống hạt có cánh, thử cánh dài và cánh ngắn, xem cái nào rơi chậm hơn.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 18, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> làm 2 chong chóng giấy (cánh dài, cánh ngắn), thả mỗi cái 3 lần từ cùng một độ cao, ghi kết quả và nói cái nào rơi chậm hơn, vì sao điều đó giúp hạt bay xa.',
   '<strong>Con nhỏ:</strong> nhìn chong chóng xoay và nói "quay".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['2 dải giấy A4 cắt dọc (bố mẹ cắt sẵn), 2 kẹp giấy.', 'Theo sơ đồ: cắt một đường giữa ở đầu trên làm 2 cánh, gấp 2 cánh ra hai phía; gấp đầu dưới, kẹp kẹp giấy.', 'Chong chóng 1 cánh dài 8 cm, chong chóng 2 cánh dài 4 cm. Phần thân như nhau.', 'Nếu nhặt được hạt có cánh hoặc quả khô có lông ở công viên, mang về so.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Cây không đi được. Vậy làm sao hạt của cây đến được chỗ xa để mọc cây mới?" Nghe con đoán (gió, chim, nước, người).</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20–25 phút)</h3>' + ol([
   '<strong>Quan sát:</strong> thả một tờ giấy vo tròn và một chong chóng cùng lúc. Cái nào chạm đất trước?',
   '<strong>Đoán:</strong> chong chóng cánh dài hay cánh ngắn rơi chậm hơn?',
   '<strong>Thử công bằng:</strong> đứng cùng một chỗ, giơ tay cao như nhau, thả (không ném). Mỗi cái 3 lần. Bố mẹ đếm "một, hai, ba…" đến khi chạm đất.',
   '<strong>Ghi:</strong> bảng 2 cột, 3 dòng. Khoanh lần rơi lâu nhất.',
   '<strong>Kể lại:</strong> rơi càng chậm, gió càng có thời gian đẩy hạt đi xa. Thử bật quạt nhẹ: chong chóng nào bị đẩy xa hơn?']) +
   '<h3>Con nhỏ (5–10 phút)</h3>' + ol(['Anh thả chong chóng, em nhìn nó xoay: "Quay, quay!"', 'Em nhặt chong chóng đưa lại cho anh.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Vì sao mỗi cái phải thả 3 lần?', 'Nếu thả cánh dài từ cao hơn, có còn công bằng không?', 'Ngoài gió, hạt còn đi xa nhờ ai? (chim ăn quả, nước cuốn, quả dính vào lông con vật)'])),
 sec(6,'An toàn', ul(['Đứng trên sàn mà thả, không đứng lên ghế, bàn hay ban công.', 'Bố mẹ dùng kéo; kẹp giấy cất ngay sau buổi, để xa con nhỏ.',
   'Quạt: để ở số nhỏ, con không thò tay vào lồng quạt.', 'Hạt, quả nhặt ngoài trời: chỉ xem, không cho vào miệng; rửa tay sau buổi.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('2 dải giấy, 2 kẹp giấy, kéo (mẹ cầm). Tổng 25 phút.', [
   ('Trước buổi – Làm chong chóng.', 'Mẹ cắt theo sơ đồ: một cái cánh dài, một cái cánh ngắn.'),
   ('Phút 0–3 – Mở đầu.', 'Hỏi "hạt đi xa bằng cách nào?"'),
   ('Phút 3–18 – Thả và đếm.', 'Con lớn đoán rồi thả mỗi cái 3 lần, mẹ đếm. Con nhỏ xem.'),
   ('Phút 18–25 – Kể lại.', 'Khoanh lần rơi lâu nhất; cất kẹp giấy.')], [
   ('Nếu kết quả gần giống nhau:', 'thử thả cao hơn một chút (người lớn giơ tay), cả hai cái cùng độ cao. Kết quả "gần bằng" cũng là kết quả thật.'),
   ('Nhắn bố 1 câu:', 'cái nào rơi chậm hơn.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con làm chong chóng thứ ba theo ý mình và thử.', '<strong>Sau 1 tuần:</strong> đi dạo, tìm một loại hạt hoặc quả đi xa nhờ gió, nhờ con vật; vẽ vào sổ quan sát.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn K–2 của Mỹ yêu cầu trẻ phân tích dữ liệu thử nghiệm của hai vật được thiết kế cho cùng một việc để so điểm mạnh, điểm yếu ({NGSS_ETS}).'),
   lb('Đã xác nhận', f'Phát tán nhờ gió là cách phổ biến của nhiều loài cây. Quả có cánh của cây phong (samara) xoay khi rơi, rơi chậm nên gió đưa đi xa hơn ({SAMARA}).'),
   lb('Suy luận', 'Chong chóng giấy là mô hình đơn giản, không giống hệt hạt thật; nhiều loại hạt ở Việt Nam đi xa nhờ con vật hoặc nước. Bố mẹ quan sát cây quanh nhà cùng con.'),
   lb('Đánh giá chuyên môn', 'Kích thước 8 cm và 4 cm, ba lần thả và bảng 2 cột do daynentang.com chọn để nối với bài K16 Thử công bằng.'), EXT]))
])

make('g18', 'Bài giá trị tuần 18: can đảm nhỏ. Can đảm là làm điều đúng hoặc điều mới dù hơi sợ, không phải làm điều nguy hiểm.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 18, buổi 3', '15–20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> tự chọn 1 việc "can đảm nhỏ" trên thang 3 nấc, làm trong tuần và kể lại; phân biệt được "can đảm" và "liều".',
   '<strong>Con nhỏ:</strong> thử một việc mới nhỏ có bố mẹ bên cạnh (chạm vào lá cây, nếm một miếng quả mới).'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy vẽ cái thang 3 nấc.', '6 thẻ tình huống viết sẵn (xem phần hoạt động).'])),
 sec(3,'Mở đầu (2 phút)', '<p>Bố mẹ kể một lần mình sợ mà vẫn làm (lần đầu nói trước đông người, lần đầu đi bơi). "Lúc đó bụng bố thế nào? Bố làm gì?"</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (12–15 phút)</h3>' + ol([
   'Đọc 6 thẻ, con xếp vào 2 nhóm: <strong>can đảm</strong> hay <strong>liều</strong>. Can đảm: giơ tay hỏi cô; nói "con không biết, cô giảng lại được không ạ"; nói thật khi làm vỡ đồ; thử ăn một miếng món mới. Liều: trèo lên lan can; nhảy xuống nước khi không biết bơi.',
   'Nói rõ: "Can đảm là hơi sợ mà vẫn làm điều đúng. Liều là làm điều nguy hiểm để được khen."',
   'Có chuyện làm con sợ hoặc khó chịu, con kể với bố mẹ. Kể ra là can đảm, không phải mách lẻo.',
   'Con vẽ thang 3 nấc: nấc 1 dễ, nấc 3 khó. Mỗi nấc ghi một việc can đảm nhỏ của con. Chọn một việc để làm trong tuần.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Đưa con một miếng quả mới, bố mẹ ăn trước: "Mẹ thử rồi, con thử không?"', 'Con không muốn cũng không sao. Nói: "Lần sau mình thử."'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Lúc sợ, cơ thể con thấy thế nào?', 'Làm sao biết một việc là can đảm hay liều?', 'Ai giúp con can đảm hơn?'])),
 sec(6,'An toàn', ul(['Không thách con làm việc nguy hiểm để "chứng tỏ can đảm".', 'Không chê "nhát" khi con chưa dám. Con chọn nấc của mình.',
   'Con nhỏ chỉ nếm thức ăn bố mẹ đã cắt nhỏ, phù hợp tuổi; không cho ăn hạt cứng, quả tròn nguyên quả.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('6 thẻ tình huống, giấy vẽ thang. Tổng 15 phút.', [
   ('Phút 0–3 – Mở đầu.', 'Mẹ kể một lần mẹ sợ mà vẫn làm.'),
   ('Phút 3–10 – Can đảm hay liều.', 'Con lớn xếp 6 thẻ.'),
   ('Phút 10–15 – Thang can đảm.', 'Con vẽ 3 nấc, chọn một việc. Con nhỏ thử quả mới.')], [
   ('Khen nỗ lực, không khen kết quả:', '"Con đã giơ tay dù hơi run" quan trọng hơn câu trả lời đúng hay sai.'),
   ('Nhắn bố 1 câu:', 'việc can đảm con chọn.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tối:</strong> hỏi "Hôm nay con có can đảm nhỏ nào không?"', '<strong>Sau 1 tuần:</strong> con kể việc đã làm và chọn nấc tiếp theo.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} xếp "can đảm để chủ động" vào nhóm năng lực tự quản lý.'),
   lb('Đánh giá chuyên môn', 'Thang 3 nấc và cách phân biệt "can đảm – liều" do daynentang.com thiết kế, chưa có nghiên cứu đo riêng.'), EXT]))
])

# =================== TUẦN 19 ===================
make('t19', 'Bài thói quen tuần 19: tự đọc lại, tự sửa. Trước khi nói "xong", con dùng 3 câu hỏi để tự kiểm và sửa một lỗi của mình.',
 ['Mạch A – Thói quen (Ngón cái + Ngón giữa)', 'Tuần 19, buổi 1', '20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> dùng 3 câu hỏi tự kiểm trước khi nộp một bài viết hoặc bài tập, và tự tìm, tự sửa ít nhất 1 chỗ, làm 3 lần trong tuần.',
   '<strong>Con nhỏ:</strong> tự xếp lại tháp khối khi tháp đổ, có bố mẹ ngồi cạnh.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Một đoạn viết ngắn của con (3–4 câu) hoặc một trang bài tập.', 'Thẻ "3 câu hỏi" theo sơ đồ, bút màu khác màu bút con viết.'])),
 sec(3,'Mở đầu (2 phút)', '<p>Bố mẹ viết một câu cố ý có 2 lỗi (thiếu dấu chấm, sai một chữ). "Con làm thám tử, tìm lỗi của bố nhé."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   'Đọc to 3 câu hỏi: <strong>1.</strong> Mình đã làm đủ chưa? <strong>2.</strong> Đọc to lại, có chỗ nào nghe lạ không? <strong>3.</strong> Đầu câu viết hoa, cuối câu có dấu chấm chưa?',
   'Con đọc to bài của mình, ngón tay chỉ theo từng chữ.',
   'Chỗ nào con thấy cần sửa, con sửa bằng bút màu khác. Bố mẹ không chỉ lỗi trước.',
   'Sau khi con xong, bố mẹ khen một chỗ viết tốt, rồi mới chỉ thêm (nếu có) một chỗ cần sửa.',
   'Dán thẻ "3 câu hỏi" ở góc học tập.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Xếp tháp 4 khối cùng con. Tháp đổ: "Ôi, đổ rồi. Mình xếp lại."', 'Con xếp lại, bố mẹ chỉ giữ khối dưới cùng.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Tự tìm ra lỗi của mình thấy thế nào, so với bị người khác chỉ?', 'Vì sao đọc to lại dễ thấy lỗi hơn?', 'Người lớn có cần tự đọc lại không? Khi nào?'])),
 sec(6,'An toàn', ul(['Bài tập ở trường: tôn trọng cách cô giáo yêu cầu. Thẻ 3 câu hỏi chỉ giúp con tự kiểm, không thay lời cô.', 'Giữ nhẹ nhàng: không bắt con chép lại cả bài vì một lỗi. Hôm nào bài trường quá 20 phút, dùng bản 10 phút.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('bài viết ngắn của con, bút màu khác, thẻ 3 câu hỏi. Tổng 15 phút.', [
   ('Phút 0–3 – Mở đầu.', 'Câu cố ý có lỗi, con làm thám tử.'),
   ('Phút 3–12 – Tự kiểm.', 'Con lớn đọc to bài mình, dùng 3 câu hỏi, sửa bằng bút màu.'),
   ('Phút 12–15 – Khen và dán thẻ.', 'Khen một chỗ tốt trước.')], [
   ('Mẹ không giỏi chính tả cũng được:', 'câu hỏi 2 "đọc to có chỗ nào lạ" không cần mẹ biết đáp án.'),
   ('Nhắn bố 1 câu:', 'lỗi con tự tìm ra.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi lần làm bài tập:</strong> con tự dùng thẻ 3 câu hỏi trước khi nói "xong".', '<strong>Sau 1 tuần:</strong> đếm số lần con tự sửa trước khi nộp. Mục tiêu: 3 lần.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{HARVARD} xem tự theo dõi và tự điều chỉnh là phần của chức năng điều hành, có hoạt động luyện cho trẻ 5–7 tuổi.'),
   lb('Suy luận', 'Đọc to giúp trẻ dễ nhận ra chỗ thiếu chữ hoặc câu chưa trọn; đây là kinh nghiệm dạy viết, chúng tôi chưa tìm được nghiên cứu đo riêng ở trẻ 7 tuổi.'),
   lb('Đánh giá chuyên môn', 'Thẻ 3 câu hỏi do daynentang.com thiết kế.'), EXT]))
])

make('k19', 'Bài khoa học tuần 19: đất nào giữ nước cho cây? Con rót nước qua cát, đất vườn và sỏi, đo nước chảy ra, rồi chọn loại đất cho chậu cây.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 19, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> đoán trước, thử 3 loại đất bằng cách rót cùng một lượng nước, đo nước chảy ra, xếp từ "giữ nước nhiều" đến "giữ nước ít" và chọn đất cho một chậu cây, nói "vì…".',
   '<strong>Con nhỏ:</strong> sờ cát khô và đất ẩm, nói "khô" và "ướt".'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['3 chai nhựa 1,5 lít: bố mẹ cắt đôi, úp phần cổ chai (có lót một miếng vải hoặc giấy ăn ở cổ) vào phần đáy làm phễu.',
   'Mỗi phễu một loại, cùng một lượng (khoảng 1 cốc): cát, đất vườn, sỏi nhỏ.', '1 cốc đong nước, thìa, giấy ghi.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Tưới cây xong, nước đi đâu?" Nghe con đoán. "Hôm nay mình tìm loại đất giữ nước cho cây uống."</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20–25 phút)</h3>' + ol([
   '<strong>Quan sát:</strong> sờ, nhìn 3 loại đất khi còn khô. Hạt to hay nhỏ?',
   '<strong>Đoán:</strong> con xếp trước 3 loại từ "giữ nước nhiều" đến "giữ nước ít".',
   '<strong>Thử công bằng:</strong> rót cùng một cốc nước vào mỗi phễu, rót chậm như nhau. Chờ 2 phút.',
   '<strong>Đo:</strong> nhìn mực nước chảy xuống đáy chai, vạch dấu bút lên chai. Phễu nào nước chảy ra ít nhất là đất giữ nước nhiều nhất.',
   '<strong>Kể lại:</strong> so với lúc đoán. Chọn loại đất (hoặc trộn) cho chậu cây và nói "vì…". Hỏi thêm: đất giữ quá nhiều nước thì rễ cây có thở được không?']) +
   '<h3>Con nhỏ (5–10 phút)</h3>' + ol(['Con nhỏ bốc cát khô cho chảy qua tay.', 'Con sờ đất vườn đã ướt: "ướt rồi!"'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Loại nào làm con bất ngờ?', 'Vì sao phải rót cùng một lượng nước, cùng tốc độ?', 'Vì sao chậu cây thường có lỗ ở đáy?'])),
 sec(6,'An toàn', ul(['Bố mẹ cắt chai; mép cắt dán băng dính cho khỏi sắc.', 'Không dùng đất có phân bón, thuốc trừ sâu; rửa tay bằng xà phòng sau khi chạm đất.',
   'Con nhỏ không ăn đất, cát, sỏi: sỏi nhỏ dễ hóc. ' + SMALL, f'Nước đổ đi ngay sau buổi; có xô chậu thì người lớn trong tầm tay ({WATER}).'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('3 chai nhựa cắt đôi, cát, đất vườn, sỏi, 1 cốc đong. Tổng 25 phút.', [
   ('Trước buổi – Làm phễu.', 'Mẹ cắt chai, dán mép, lót vải ở cổ chai.'),
   ('Phút 0–3 – Mở đầu.', 'Hỏi "nước tưới cây đi đâu?"'),
   ('Phút 3–18 – Rót và đo.', 'Con lớn đoán, rót cùng lượng nước, vạch dấu. Con nhỏ sờ cát, đất.'),
   ('Phút 18–25 – Kể lại và chọn đất.', 'Con chọn đất cho chậu cây; rửa tay.')], [
   ('Nếu đất vườn chảy ra nước đục:', 'đó là hạt đất nhỏ trôi theo. Ghi lại, đó cũng là quan sát hay.'),
   ('Nhắn bố 1 câu:', 'loại đất con chọn và vì sao.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 2–3 ngày:</strong> sờ lại 3 phễu. Loại nào còn ẩm lâu nhất?', '<strong>Sau 1 tuần:</strong> trồng một hạt đậu vào loại đất con chọn (nối với bài K3), ghi vào sổ quan sát.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Chuẩn khoa học lớp 2 của Mỹ yêu cầu trẻ phân tích dữ liệu thử nghiệm các vật liệu khác nhau để chọn vật liệu có tính chất hợp với một mục đích ({NGSS_PS12}).'),
   lb('Suy luận', 'Cát hạt to thường để nước chảy qua nhanh; đất có nhiều hạt mịn thường giữ nước lâu hơn. Kết quả ở nhà còn tùy loại đất, độ nén và lượng nước; con thử rồi mới kết luận.'),
   lb('Đánh giá chuyên môn', 'Phễu chai nhựa và cách vạch dấu mực nước do daynentang.com chọn vì đồ có sẵn trong nhà.'), EXT]))
])

make('g19', 'Bài giá trị tuần 19: vui khi bạn làm được. Con tập nhận ra điểm mạnh của người khác và nói lời khen cụ thể, kể cả khi mình chưa làm được.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 19, buổi 3', '15–20 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> nói 3 lời khen cụ thể cho 3 người khác nhau trong tuần ("Bạn… giỏi ở chỗ…"), và gọi tên được cảm giác khi thấy người khác làm được việc mình chưa làm được.',
   '<strong>Con nhỏ:</strong> vỗ tay khi anh xếp xong tháp.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy cắt hình ngôi sao, bút.', 'Một trò chơi ngắn cả nhà cùng chơi (ném bóng giấy vào rổ, xếp tháp).'])),
 sec(3,'Mở đầu (2 phút)', '<p>Chơi 2 phút ném bóng giấy vào rổ. Ai ném trúng nhiều, cả nhà vỗ tay. Hỏi con: "Lúc mẹ ném trúng mà con chưa trúng, con thấy thế nào?"</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (12–15 phút)</h3>' + ol([
   'Gọi tên cảm giác: hơi buồn, hơi ghen tị, hoặc vui cho người kia. Nói: "Cảm giác nào cũng bình thường. Mình chọn việc mình làm."',
   'Tập lời khen cụ thể theo sơ đồ: "Bạn… giỏi ở chỗ…". So "Giỏi quá!" với "Mẹ ném trúng vì mẹ nhìn rổ trước khi ném."',
   'Mỗi người viết hoặc vẽ một ngôi sao khen một người trong nhà. Đọc to rồi trao.',
   'Hỏi: "Ở lớp, bạn nào giỏi một việc mà con muốn học? Con có thể hỏi bạn cách làm không?"']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Anh xếp tháp xong, bố mẹ vỗ tay. Con nhỏ vỗ tay theo.', 'Anh nói: "Cảm ơn em."'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Được khen cụ thể khác gì được khen "giỏi quá"?', 'Khi bạn làm được việc con chưa làm được, con có thể học gì từ bạn?', 'Vui cho người khác có làm mình mất gì không?'])),
 sec(6,'An toàn', ul(['Không so sánh con với anh chị em hay bạn để thúc con ("sao không được như bạn").', 'Không ép con khen khi con đang buồn; chờ con bình tĩnh rồi nói chuyện.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('bóng giấy, rổ, giấy hình ngôi sao. Tổng 15 phút.', [
   ('Phút 0–3 – Mở đầu.', 'Ném bóng giấy 2 phút.'),
   ('Phút 3–10 – Cảm giác và lời khen.', 'Gọi tên cảm giác; tập câu "giỏi ở chỗ…".'),
   ('Phút 10–15 – Ngôi sao khen.', 'Mỗi người trao một ngôi sao. Con nhỏ vỗ tay.')], [
   ('Mẹ làm mẫu:', 'trong tuần, mẹ khen cụ thể một người trước mặt con (bà, cô giáo, người bán hàng).'),
   ('Nhắn bố 1 câu:', 'lời khen con viết cho người trong nhà.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi bữa tối:</strong> một người kể một điểm mạnh của người khác hôm nay.', '<strong>Sau 1 tuần:</strong> đếm số lời khen cụ thể con nói. Mục tiêu: 3.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} đưa "nhận ra điểm mạnh của người khác" và "thể hiện sự đồng cảm" vào nhóm năng lực nhận thức xã hội.'),
   lb('Đánh giá chuyên môn', 'Câu mẫu "giỏi ở chỗ…" và ngôi sao khen do daynentang.com thiết kế.'), EXT]))
])

# =================== TUẦN 20 ===================
make('t20', 'Bài thói quen tuần 20: con làm thầy giáo. Con chọn một bài đã học, chuẩn bị và dạy lại cho bố mẹ hoặc ông bà trong 10 phút.',
 ['Mạch A – Thói quen (Cả bàn tay)', 'Tuần 20, buổi 1', '25 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> chọn một bài trong 20 tuần, tự chuẩn bị đồ và 3 bước dạy, dạy lại cho người lớn trong khoảng 10 phút, và đặt cho "học trò" 1 câu hỏi.',
   '<strong>Con nhỏ:</strong> làm "học trò nhỏ", làm theo anh một bước.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Đồ của bài con chọn (ví dụ điện thoại cốc giấy, chong chóng giấy, hai rổ cần – muốn).', 'Giấy ghi "giáo án" 3 ô: Mở đầu – Làm – Hỏi lại.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Hôm nay con là thầy giáo. Bố mẹ là học trò. Thầy giáo phải hiểu bài thật kỹ đấy."</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (20 phút)</h3>' + ol([
   '<strong>Ngón trỏ – chọn đích:</strong> con chọn bài thích nhất và nói "Học xong, học trò sẽ biết…".',
   '<strong>Ngón cái – tự chuẩn bị:</strong> con tự lấy đồ, viết hoặc vẽ giáo án 3 ô.',
   '<strong>Ngón giữa – dạy:</strong> con dạy 10 phút. Học trò làm theo, có lúc cố ý làm sai một chút để con sửa.',
   '<strong>Ngón áp út – hỏi lại:</strong> con đặt 1 câu hỏi cho học trò và nghe trả lời.',
   '<strong>Ngón út – nghỉ và nhìn lại:</strong> con nói một điều sẽ đổi nếu dạy lần nữa.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Con nhỏ ngồi cạnh bố mẹ làm học trò.', 'Anh chỉ một bước dễ cho em làm (đặt cốc, thả chong chóng).'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Lúc chuẩn bị dạy, con có hiểu bài kỹ hơn không?', 'Học trò hỏi câu nào con chưa trả lời được? Mình tìm ở đâu?', 'Dạy em nhỏ khác dạy bố mẹ thế nào?'])),
 sec(6,'An toàn', ul(['Bài có nước, kéo, dây: người lớn vẫn giữ các bước an toàn như bài gốc.', 'Dạy em nhỏ luôn có bố mẹ ngồi cạnh trông em.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('đồ của bài con chọn, giấy ghi giáo án 3 ô. Tổng 25 phút.', [
   ('Phút 0–2 – Mở đầu.', '"Hôm nay con là thầy giáo."'),
   ('Phút 2–8 – Chuẩn bị.', 'Con lớn chọn bài, lấy đồ, ghi giáo án. Mẹ không làm hộ.'),
   ('Phút 8–20 – Dạy.', 'Mẹ và con nhỏ làm học trò. Mẹ cố ý làm sai một chút.'),
   ('Phút 20–25 – Hỏi lại và nhìn lại.', 'Con hỏi một câu; nói một điều sẽ đổi.')], [
   ('Gọi video cho bố:', 'nếu bố đi vắng, con có thể dạy bố qua video 5 phút.'),
   ('Nhắn bố 1 câu:', 'bài con chọn dạy.')])),
 sec(8,'Ôn lại', ul(['<strong>Trong tuần:</strong> con dạy lại cùng bài cho ông bà hoặc một người khác.', '<strong>Mỗi tháng:</strong> một buổi "con làm thầy giáo" với một bài mới.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Nghiên cứu về "học bằng cách dạy" cho thấy chuẩn bị để dạy và giải thích cho người khác có thể giúp người dạy hiểu bài hơn ({TEACH}). Các thí nghiệm chủ yếu làm với sinh viên, không phải trẻ 7 tuổi.'),
   lb('Suy luận', 'Với trẻ nhỏ, dạy lại là cách ôn vui; chúng tôi không hứa tác dụng giống như ở người lớn.'),
   lb('Đánh giá chuyên môn', 'Giáo án 3 ô và năm bước theo năm ngón tay do daynentang.com thiết kế.'), EXT]))
])

make('k20', 'Bài khoa học tuần 20: sổ quan sát kể gì? Con đếm các trang đã ghi từ tuần 17, vẽ biểu đồ cột và tìm ra điều sổ cho biết.',
 ['Mạch B – Khoa học bằng tay', 'Tuần 20, buổi 2', '30 phút'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> đếm số ngày nắng, mây, mưa trong sổ, vẽ biểu đồ cột (mỗi ô một ngày), trả lời 2 câu hỏi từ biểu đồ, và xếp các hình trăng theo thứ tự ngày.',
   '<strong>Con nhỏ:</strong> dán một miếng giấy vào cột "nắng" khi anh đếm.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Sổ quan sát từ bài T17.', 'Giấy kẻ ô vuông (hoặc tự kẻ), 3 màu bút sáp.', 'Các miếng giấy nhỏ hình vuông (to hơn lõi giấy vệ sinh nếu đưa cho con nhỏ).'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Con đã ghi sổ gần một tháng. Sổ biết những điều mà trí nhớ của mình có thể quên. Hôm nay mình hỏi sổ."</p>'),
 sec(4,'Hoạt động chính – Quan sát → Đoán → Thử → Kể lại', '<h3>Con lớn (20–25 phút)</h3>' + ol([
   '<strong>Đoán:</strong> chưa mở sổ, con đoán có mấy ngày mưa.',
   '<strong>Đếm:</strong> lật từng trang, gạch đếm ngày nắng, ngày mây, ngày mưa, ngày không ghi.',
   '<strong>Vẽ biểu đồ:</strong> mỗi loại một cột, mỗi ngày tô một ô. Ghi tên cột và tên biểu đồ.',
   '<strong>Hỏi biểu đồ:</strong> loại nào nhiều nhất? Nắng nhiều hơn mưa mấy ngày? Con đoán có đúng không?',
   '<strong>Trăng:</strong> cắt hoặc vẽ lại các hình trăng con đã ghi, xếp theo ngày. Trăng to dần hay nhỏ dần?']) +
   '<h3>Con nhỏ (5–10 phút)</h3>' + ol(['Anh đếm "một ngày nắng", em dán một miếng giấy vào cột nắng.', 'Cùng đếm to số miếng.'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Điều gì sổ biết mà con đã quên?', 'Ngày không ghi làm biểu đồ thiếu gì?', 'Nếu ghi tiếp đến mùa mưa, con đoán biểu đồ sẽ đổi thế nào?'])),
 sec(6,'An toàn', ul(['Kéo: bố mẹ cắt, hoặc con dùng kéo đầu tròn có người lớn bên cạnh.', SMALL])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('sổ quan sát, giấy kẻ ô, bút sáp. Tổng 25 phút.', [
   ('Phút 0–3 – Mở đầu và đoán.', 'Con đoán số ngày mưa.'),
   ('Phút 3–12 – Đếm.', 'Con lớn lật sổ, gạch đếm. Con nhỏ dán giấy.'),
   ('Phút 12–20 – Biểu đồ.', 'Tô ô, ghi tên cột.'),
   ('Phút 20–25 – Hỏi biểu đồ và trăng.', 'Hai câu hỏi; xếp hình trăng.')], [
   ('Sổ có nhiều ô trống:', 'không sao. Đếm cột "không ghi" và hỏi con "Lần sau làm sao để nhớ ghi?"'),
   ('Nhắn bố 1 câu:', 'ảnh biểu đồ của con.')])),
 sec(8,'Ôn lại', ul(['<strong>Sau 1 ngày:</strong> con giải thích biểu đồ cho một người trong nhà.', '<strong>Sau 1 tháng:</strong> nếu con muốn ghi tiếp, làm biểu đồ tháng sau và so hai tháng.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'Theo {MD10}, học sinh lớp 2 vẽ biểu đồ tranh và biểu đồ cột (mỗi ô là 1) cho dữ liệu có tối đa 4 nhóm, rồi giải bài toán so sánh từ biểu đồ.'),
   lb('Đã xác nhận', f'Chu kỳ pha Mặt Trăng khoảng 29,5 ngày ({MOON}); ghi gần một tháng có thể thấy trăng to dần rồi nhỏ dần.'),
   lb('Đánh giá chuyên môn', 'Bài nối sổ quan sát (T17) với biểu đồ do daynentang.com thiết kế.'), EXT]))
])

make('g20', 'Bài giá trị tuần 20: món quà không cần mua. Con tặng thời gian và việc làm cho một người, rồi cả nhà nhìn lại 20 tuần.',
 ['Mạch C – Giá trị và chánh niệm', 'Tuần 20, buổi 3', '20 phút + 10 phút bố mẹ nhìn lại'], [
 sec(1,'Mục tiêu', ul(['<strong>Con lớn:</strong> làm một "phiếu quà" (ví dụ "15 phút đọc truyện cho em", "bóp vai cho bà") và tự trao, thực hiện trong tuần.',
   '<strong>Con nhỏ:</strong> cùng anh trao phiếu quà và ôm người nhận.'])),
 sec(2,'Chuẩn bị (5 phút)', ul(['Giấy màu cắt thành phiếu, bút sáp.', '<a href="/cong-cu/bang-quan-sat/">Bảng quan sát 0–1–2</a> nếu bố mẹ muốn chấm thêm.'])),
 sec(3,'Mở đầu (2 phút)', '<p>"Món quà nào con nhớ nhất? Món đó có phải mua không?" Nghe con kể.</p>'),
 sec(4,'Hoạt động chính', '<h3>Con lớn (15 phút)</h3>' + ol([
   'Con chọn người nhận và nghĩ: người đó thích gì, cần gì?',
   'Viết hoặc vẽ phiếu quà theo sơ đồ: "Tặng… – Con sẽ… – Lúc…".',
   'Con tự trao phiếu, nói một câu vì sao chọn quà này.',
   'Trong tuần, con thực hiện đúng lời trên phiếu. Người nhận ký vào phiếu khi xong.']) +
   '<h3>Con nhỏ (5 phút)</h3>' + ol(['Con nhỏ dán hình trái tim lên phiếu của anh.', 'Cùng anh trao phiếu và ôm người nhận.']) +
   '<h3>Bố mẹ (sau buổi, 10 phút): nhìn lại 20 tuần</h3>' + ol([
   'Thói quen nào của 4 tuần "Bàn tay quan sát" con còn giữ (sổ quan sát, cắt nhỏ việc, tự đọc lại)?',
   'Nếu muốn, chấm bảng quan sát cột tuần 20 và so với tuần 16.',
   'Đếm lại số lần khen cụ thể và la mắng trong 3 ngày.',
   'Chọn: nghỉ vài tuần, dạy lại tuần con thích, hay chuyển sang khóa khác.',
   'Nếu muốn, <a href="/chia-se/?bai=g3-g20#gui">chia sẻ</a> kết quả (ẩn danh hoặc công khai).'])),
 sec(5,'Câu hỏi trò chuyện', ol(['Người nhận làm gì khi nhận phiếu?', 'Quà bằng việc làm khác quà mua thế nào?', 'Trong 20 tuần, con thích buổi nào nhất? Vì sao?'])),
 sec(6,'An toàn', ul(['Phiếu quà phải vừa sức con: không hứa việc nguy hiểm (nấu bếp, trông em một mình).', 'Kết quả bảng quan sát chỉ để gia đình tự theo dõi, không so sánh các con với nhau.'])),
 sec(7,'Cho mẹ dạy (khi bố đi vắng)', mom('giấy màu, bút sáp. Tổng 20 phút + 10 phút nhìn lại.', [
   ('Phút 0–3 – Mở đầu.', 'Hỏi món quà con nhớ nhất.'),
   ('Phút 3–15 – Làm phiếu quà.', 'Con lớn chọn người, viết phiếu. Con nhỏ dán trái tim.'),
   ('Phút 15–20 – Trao quà.', 'Trao tận tay hoặc gửi ảnh phiếu cho người ở xa.'),
   ('Sau buổi – Nhìn lại.', 'Mẹ ghi 3 dòng, gửi bố để cùng bàn.')], [
   ('Phiếu tặng bố:', 'nếu bố đi vắng, phiếu có thể là "Con kể bố nghe một chuyện ở trường qua điện thoại".'),
   ('Nhắn bố 1 câu:', 'người con chọn tặng quà.')])),
 sec(8,'Ôn lại', ul(['<strong>Mỗi tháng:</strong> một phiếu quà cho một người.', '<strong>Sau 3 tháng:</strong> chấm lại bảng quan sát nếu cả nhà muốn.'])),
 sec(9,'Nhật ký sau buổi', JOURNAL),
 sec(10,'Nguồn và nhãn', ul([
   lb('Đã xác nhận', f'{CASEL} đưa "thể hiện sự đồng cảm và quan tâm đến cảm xúc của người khác" vào nhóm năng lực nhận thức xã hội.'),
   lb('Đánh giá chuyên môn', 'Phiếu quà ba phần do daynentang.com thiết kế; chưa có nghiên cứu đo riêng cho trẻ 2–8 tuổi.'),
   lb('Đánh giá chuyên môn', 'Một gia đình tự so sánh trước và sau 20 tuần, không có nhóm đối chứng; thay đổi có thể do con lớn lên.'), EXT]))
])
print('weeks 17-20 built')
