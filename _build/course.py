from common import page, HELP_BOX, PRINT_ROW
import illus2  # noqa: F401
from illus import figure_block

BASE = '/khoa-hoc/gia-dinh-2-8/'

WEEKS = [
 ('1','<a href="tuan-1/t1-minh-tu-lam-duoc/">Mình tự làm được</a>','<a href="tuan-1/k1-noi-hay-chim/">Nổi hay chìm?</a>','<a href="tuan-1/g1-noi-that-long-nhe/">Nói thật, lòng nhẹ</a>','7t: tự làm việc đã chọn ≥4/7 ngày. 2t: cất 3 món đồ chơi khi nhắc'),
 ('2','<a href="tuan-2/t2-thu-sai-thu-lai/">Thử – sai – thử lại</a>','<a href="tuan-2/k2-nuoc-rot-dong-tham/">Nước: rót, đong, thấm</a>','<a href="tuan-2/g2-ba-dieu-cam-on/">Ba điều cảm ơn</a>','7t: nói "con thử cách khác". 2t: tự rót nước từ bình nhỏ'),
 ('3','<a href="tuan-3/t3-nhin-dich-roi-di/">Nhìn đích rồi đi</a>','<a href="tuan-3/k3-hat-dau-nay-mam/">Hạt đậu nảy mầm</a>','<a href="tuan-3/g3-viec-tot-bi-mat/">Việc tốt bí mật</a>','7t: tự đặt 1 mục tiêu và tự kiểm. 2t: chọn 1 trong 2 tranh việc'),
 ('4','<a href="tuan-4/t4-truoc-trong-sau/">Trước – Trong – Sau</a>','<a href="tuan-4/k4-mam-cao-bao-nhieu/">Mầm cao bao nhiêu?</a>','<a href="tuan-4/g4-dung-tho-noi/">Dừng – Thở – Nói</a>','7t: vẽ kế hoạch 3 bước. 2t: chỉ đúng 2 gương mặt cảm xúc'),
 ('5','<a href="tuan-5/t5-viec-quan-trong-lam-truoc/">Việc quan trọng làm trước</a>','<a href="tuan-5/k5-anh-sang-va-bong/">Ánh sáng và bóng</a>','<a href="tuan-5/g5-viec-nha-cua-con/">Việc nhà của con</a>','7t: làm việc chính trước ≥4/7 ngày. 2t: cất đồ khi có bài hát'),
 ('6','<a href="tuan-6/t6-den-do-den-xanh/">Đèn đỏ – Đèn xanh</a>','<a href="tuan-6/k6-doc-va-luc/">Dốc và lực</a>','<a href="tuan-6/g6-nhan-loi-va-sua-loi/">Nhận lỗi và sửa lỗi</a>','7t: dừng đúng tín hiệu ≥8/10. 2t: ≥5/10'),
 ('7','<a href="tuan-7/t7-gay-noi-chuyen/">Gậy nói chuyện</a>','<a href="tuan-7/k7-tui-bi-an/">Túi bí ẩn</a>','<a href="tuan-7/g7-tham-tu-cam-xuc/">Thám tử cảm xúc</a>','7t: nhắc lại ý người khác. 2t: chờ lượt nói 1 lần'),
 ('8','<a href="tuan-8/t8-anh-huong-dan-em/">Anh hướng dẫn em</a>','<a href="tuan-8/k8-thoi-tiet/">Thời tiết quanh nhà</a>','<a href="tuan-8/g8-cam-on-nguoi-lao-dong/">Cảm ơn người lao động</a>','7t: hướng dẫn em 1 việc. 2t: làm theo anh 1 bước'),
 ('9','<a href="tuan-9/t9-cham-cay-cua-minh/">Chăm cây của mình: ngủ, ăn, vận động</a>','<a href="tuan-9/k9-khung-long-va-hoa-thach/">Khủng long và hóa thạch</a>','<a href="tuan-9/g9-di-cham-an-cham/">Đi chậm, ăn chậm</a>','Giờ ngủ đều ≥5/7 ngày (cả hai bé)'),
 ('10','<a href="tuan-10/t10-goc-binh-tinh/">Góc bình tĩnh khi giận</a>','<a href="tuan-10/k10-thiet-ke-thuyen/">Thiết kế thuyền chở nhiều đồ nhất</a>','<a href="tuan-10/g10-giu-loi-hua/">Giữ lời hứa nhỏ</a>','7t: tự dùng góc bình tĩnh 1 lần. 2t: chấp nhận ôm hoặc thở cùng'),
 ('11','<a href="tuan-11/t11-chau-rau-gia-dinh/">Cả bàn tay: chậu rau gia đình</a>','<a href="tuan-11/k11-con-hoi-con-thu/">Con hỏi – con thử</a>','<a href="tuan-11/g11-tu-te-voi-chinh-minh/">Tử tế với chính mình</a>','7t: tự đặt câu hỏi và dự đoán. 2t: gọi tên 3 bộ phận cây'),
 ('12','<a href="tuan-12/t12-le-ban-tay-nen-tang/">Lễ Bàn tay nền tảng</a>','<a href="tuan-12/k12-trien-lam-khoa-hoc/">Triển lãm khoa học gia đình</a>','<a href="tuan-12/g12-on-gia-tri-va-uoc-nguyen/">Ôn 4 giá trị, vẽ ước nguyện</a>','Đánh giá sau 12 tuần'),
]
EXT_WEEKS = [
 ('13','<a href="tuan-13/t13-tu-xep-tui-di-choi/">Tự xếp túi đi chơi</a>','<a href="tuan-13/k13-dien-thoai-coc-giay/">Điện thoại cốc giấy</a>','<a href="tuan-13/g13-thay-phien/">Đến lượt ai? Thay phiên</a>','7t: tự xếp túi theo danh sách 2 lần. 2t: cho 2 món vào túi'),
 ('14','<a href="tuan-14/t14-mot-phut-dai-bao-lau/">Một phút dài bao lâu?</a>','<a href="tuan-14/k14-tan-hay-khong-tan/">Tan hay không tan?</a>','<a href="tuan-14/g14-ai-dang-can-giup/">Ai đang cần giúp?</a>','7t: tự giúp người 2 lần. 2t: nhặt đồ rơi đưa lại'),
 ('15','<a href="tuan-15/t15-can-hay-muon/">Cần hay muốn?</a>','<a href="tuan-15/k15-khong-khi-co-that-khong/">Không khí có thật không?</a>','<a href="tuan-15/g15-rac-nha-minh-di-dau/">Rác nhà mình đi đâu?</a>','7t: chờ 7 ngày cho món "muốn"; tắt vòi khi đánh răng ≥5/7 ngày'),
 ('16','<a href="tuan-16/t16-ke-hoach-theo-ban-tay/">Kế hoạch theo bàn tay</a>','<a href="tuan-16/k16-thu-cong-bang/">Thử công bằng</a>','<a href="tuan-16/g16-thu-cam-on/">Thư cảm ơn, nhìn lại 16 tuần</a>','Đánh giá sau 16 tuần'),
]
EXT2_WEEKS = [
 ('17','<a href="tuan-17/t17-so-quan-sat-2-phut/">Sổ quan sát 2 phút mỗi tối</a>','<a href="tuan-17/k17-ai-song-quanh-nha/">Ai sống quanh nhà mình?</a>','<a href="tuan-17/g17-moi-nguoi-mot-khac/">Mỗi người một khác</a>','7t: ghi sổ quan sát ≥5/7 tối. 2t: chỉ trăng hoặc mây'),
 ('18','<a href="tuan-18/t18-viec-to-cat-nho/">Việc to, cắt nhỏ</a>','<a href="tuan-18/k18-hat-bay-xa/">Hạt bay xa: chong chóng giấy</a>','<a href="tuan-18/g18-can-dam-nho/">Can đảm nhỏ</a>','7t: tự chia bước cho 2 việc to. 2t: cất đồ theo từng rổ'),
 ('19','<a href="tuan-19/t19-tu-doc-lai-tu-sua/">Tự đọc lại, tự sửa</a>','<a href="tuan-19/k19-dat-nao-giu-nuoc/">Đất nào giữ nước cho cây?</a>','<a href="tuan-19/g19-vui-khi-ban-lam-duoc/">Vui khi bạn làm được</a>','7t: tự sửa trước khi nộp 3 lần; 3 lời khen cụ thể'),
 ('20','<a href="tuan-20/t20-con-lam-thay-giao/">Con làm thầy giáo</a>','<a href="tuan-20/k20-so-quan-sat-ke-gi/">Sổ quan sát kể gì?</a>','<a href="tuan-20/g20-mon-qua-khong-can-mua/">Món quà không cần mua, nhìn lại 20 tuần</a>','Nhìn lại sau 20 tuần'),
]
EXT3_WEEKS = [
 ('21','<a href="tuan-21/t21-binh-nuoc-cua-con/">Bình nước của con</a>','<a href="tuan-21/k21-nuoc-bay-di-dau/">Nước bay đi đâu?</a>','<a href="tuan-21/g21-gan-nuoc-co-nguoi-lon/">Gần nước luôn có người lớn</a>','7t: uống đủ 4 mốc ≥5/7 ngày; nói lại 3 luật nước. 2t: gọi "Mẹ ơi" khi thấy chậu nước'),
 ('22','<a href="tuan-22/t22-mu-bong-ram-nuoc/">Mũ, bóng râm, nước</a>','<a href="tuan-22/k22-mau-nao-nong-hon/">Màu nào nóng hơn dưới nắng?</a>','<a href="tuan-22/g22-hoi-truoc-khi-muon/">Hỏi trước khi mượn</a>','7t: tự kiểm 3 thứ trước khi ra nắng 5 lần; hỏi mượn đúng cách 3 lần'),
 ('23','<a href="tuan-23/t23-lich-he-cua-con/">Lịch hè của con</a>','<a href="tuan-23/k23-cau-giay/">Cầu giấy chở được bao nhiêu?</a>','<a href="tuan-23/g23-ket-thuc-va-bat-dau/">Kết thúc và bắt đầu</a>','7t: tự nói việc tiếp theo theo lịch hè; gọi tên 2 cảm xúc khi chia tay lớp'),
 ('24','<a href="tuan-24/t24-giu-gio-ngu-mua-he/">Giữ giờ ngủ mùa hè</a>','<a href="tuan-24/k24-mai-che-cho-vien-da/">Mái che cho khối đá</a>','<a href="tuan-24/g24-nhin-lai-24-tuan/">Nhìn lại 24 tuần, chào hè</a>','Nhìn lại sau 24 tuần'),
]
rows = ''.join(f'<tr><td>{w}</td><td>{t}</td><td>{k}</td><td>{g}</td><td>{m}</td></tr>' for w,t,k,g,m in WEEKS)
ext_rows = ''.join(f'<tr><td>{w}</td><td>{t}</td><td>{k}</td><td>{g}</td><td>{m}</td></tr>' for w,t,k,g,m in EXT_WEEKS)
ext2_rows = ''.join(f'<tr><td>{w}</td><td>{t}</td><td>{k}</td><td>{g}</td><td>{m}</td></tr>' for w,t,k,g,m in EXT2_WEEKS)
ext3_rows = ''.join(f'<tr><td>{w}</td><td>{t}</td><td>{k}</td><td>{g}</td><td>{m}</td></tr>' for w,t,k,g,m in EXT3_WEEKS)

page(BASE, 'Gia đình 2–8 tuổi: Bàn tay nền tảng',
 'Khóa 12 tuần (thêm 12 tuần mở rộng) miễn phí cho bố mẹ: dạy con 2–8 tuổi thói quen tự chủ, khám phá khoa học và giá trị tử tế bằng đồ có sẵn trong nhà.',
f'''
<p class="eyebrow">Gia đình · Khóa G3 · Đang thử nghiệm</p>
<h1>Gia đình 2–8 tuổi: Bàn tay nền tảng</h1>
<p class="lead">Bố mẹ, kể cả khi chỉ một người dạy, xây cho con ba nền tảng qua 30 phút chơi có chủ đích:
thói quen tự chủ, tư duy khám phá và giá trị tử tế. Đồng thời giảm la mắng trong nhà.</p>

<div class="table-wrap"><table>
<tbody>
<tr><th>Dành cho</th><td>Bố mẹ, ông bà, người chăm sóc trẻ 2–8 tuổi</td></tr>
<tr><th>Thời lượng</th><td>12 tuần chính + 12 tuần mở rộng, mỗi tuần 3 buổi × 30 phút. Bố mẹ chuẩn bị khoảng 30 phút mỗi tuần</td></tr>
<tr><th>Cần có</th><td>Đồ có sẵn trong nhà, giấy, bút sáp to. Trẻ không cần màn hình</td></tr>
<tr><th>Tình trạng</th><td>Đủ 24 tuần (tuần 2–24 là bản chưa dạy thử, sẽ sửa theo nhật ký dạy thật)</td></tr>
</tbody></table></div>

<div class="two">
  <div class="card"><h3>Giúp ngay (1–2 tuần)</h3>
    <ul><li>Mỗi ngày có một khoảng chơi vui cùng con.</li><li>Con tự làm được ít nhất 1 việc nhỏ.</li><li>Bố mẹ có câu nói mẫu thay cho la mắng.</li></ul></div>
  <div class="card"><h3>Xây lâu dài</h3>
    <ul><li>Chức năng điều hành: chú ý, ghi nhớ, tự kiểm soát.</li><li>Thói quen hỏi, đoán và tự kiểm chứng.</li><li>Trung thực, biết ơn, tử tế, trách nhiệm.</li></ul></div>
</div>

<h2>Bàn tay nền tảng</h2>
<p>Năm ngón tay là năm thói quen. Con nhìn bàn tay mình là nhớ.</p>
{figure_block('KHOA')}
<div class="table-wrap"><table>
<thead><tr><th>Ngón</th><th>Thói quen</th></tr></thead>
<tbody>
<tr><td>Ngón cái</td><td>Mình tự làm được</td></tr>
<tr><td>Ngón trỏ</td><td>Nhìn đích rồi đi</td></tr>
<tr><td>Ngón giữa</td><td>Việc quan trọng làm trước</td></tr>
<tr><td>Ngón áp út</td><td>Nghe – hiểu – cùng vui</td></tr>
<tr><td>Ngón út</td><td>Chăm cây của mình (ngủ, ăn, vận động, bình tĩnh)</td></tr>
</tbody></table></div>

<h2>Lịch 12 tuần</h2>
<p>Mỗi tuần 3 buổi: <strong>T</strong> Thói quen, <strong>K</strong> Khoa học bằng tay (Quan sát → Đoán → Thử → Kể lại), <strong>G</strong> Giá trị và chánh niệm.</p>
<div class="table-wrap"><table>
<thead><tr><th>Tuần</th><th>T – Thói quen</th><th>K – Khoa học</th><th>G – Giá trị</th><th>Mục tiêu đo được</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<h3>Mở rộng 4 tuần: Bàn tay đi xa (tuần 13–16)</h3>
<p>Sau Lễ Bàn tay nền tảng, con mang năm thói quen ra những việc mới: đi chơi, thời gian, tiền, đồ dùng chung và người khác. Làm tiếp ngay hoặc nghỉ vài tuần rồi làm đều được.</p>
<div class="table-wrap"><table>
<thead><tr><th>Tuần</th><th>T – Thói quen</th><th>K – Khoa học</th><th>G – Giá trị</th><th>Mục tiêu đo được</th></tr></thead>
<tbody>{ext_rows}</tbody></table></div>
<h3>Mở rộng 4 tuần: Bàn tay quan sát (tuần 17–20)</h3>
<p>Con nhìn kỹ, ghi lại, tự sửa và dạy lại: sổ quan sát mỗi tối, sinh vật nhỏ quanh nhà, hạt bay, đất và nước. Tuần 20 con đọc lại sổ bằng biểu đồ.</p>
<div class="table-wrap"><table>
<thead><tr><th>Tuần</th><th>T – Thói quen</th><th>K – Khoa học</th><th>G – Giá trị</th><th>Mục tiêu đo được</th></tr></thead>
<tbody>{ext2_rows}</tbody></table></div>
<h3>Mở rộng 4 tuần: Bàn tay mùa hè (tuần 21–24)</h3>
<p>Những tuần cuối năm học, khi trời bắt đầu nóng: bình nước, luật nước an toàn, che nắng, giờ ngủ, lịch hè và chia tay lớp học. Hai bài khoa học dùng khối đá để thấy sức nóng của nắng.</p>
<div class="table-wrap"><table>
<thead><tr><th>Tuần</th><th>T – Thói quen</th><th>K – Khoa học</th><th>G – Giá trị</th><th>Mục tiêu đo được</th></tr></thead>
<tbody>{ext3_rows}</tbody></table></div>
<p class="small muted">7t = con khoảng 7 tuổi; 2t = con khoảng 2 tuổi. Điều chỉnh theo tuổi con nhà bạn.</p>

<h2>Một buổi 30 phút</h2>
<ol>
<li><strong>Kết nối</strong> (0–3'): chào, ngồi gần. Bé 2 tuổi ngồi lòng bố mẹ.</li>
<li><strong>Thở 1 phút</strong> (3–5'): "ngửi hoa – thổi nến".</li>
<li><strong>Hoạt động chính</strong> (5–20'): hai mức độ, cho con lớn và con nhỏ.</li>
<li><strong>Con kể lại</strong> (20–25'): bé 2 tuổi chỉ, gọi tên hoặc bắt chước.</li>
<li><strong>Mang vào đời sống</strong> (25–30'): chọn 1 việc làm trong tuần, dán sticker.</li>
</ol>
<p>Bé 2 tuổi tham gia 10–15 phút rồi chơi song song gần đó. Không ép ngồi đủ 30 phút.</p>

<h2>Chia sẻ khi thực hành</h2>
<p>Gặp khó khăn hay nghĩ ra cách hay? <a href="/chia-se/?bai=chung#gui">Chia sẻ</a> ẩn danh hoặc công khai. Chia sẻ của các gia đình giúp chúng tôi sửa bài sát thực tế hơn.</p>

<h2>Theo dõi tiến bộ</h2>
<p>Chấm <a href="/cong-cu/bang-quan-sat/">bảng quan sát</a> ở tuần 0, 6 và 12 (và tuần 16, 20, 24 nếu làm phần mở rộng): 0 = chưa, 1 = cần nhắc, 2 = tự làm.
Ghi thêm số lần bố mẹ khen cụ thể và số lần la mắng trong 3 ngày. Đây là cách tự theo dõi, không phải bài kiểm tra.</p>

<h2>Căn cứ phương pháp</h2>
<div class="table-wrap"><table>
<thead><tr><th>Nguồn</th><th>Chúng tôi mượn ý tưởng gì</th><th>Bằng chứng</th></tr></thead>
<tbody>
<tr><td><a href="https://www.who.int/teams/social-determinants-of-health/parenting-for-lifelong-health">Parenting for Lifelong Health</a> (WHO/UNICEF)</td><td>Chơi một – một, khen cụ thể, hướng dẫn rõ, hậu quả không bạo lực</td><td><span class="label">[Đã xác nhận]</span> Thử nghiệm ngẫu nhiên ở Nam Phi (296 người chăm sóc): hành vi nuôi dạy tích cực quan sát được tăng 39% sau 4–5 tháng (Ward et al. 2019)</td></tr>
<tr><td><a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Hướng dẫn hoạt động chức năng điều hành</a> (Harvard)</td><td>Trò chơi theo tuổi 18–36 tháng và 5–7 tuổi</td><td><span class="label">[Đã xác nhận]</span> Hướng dẫn chuyên gia, không phải thử nghiệm ngẫu nhiên</td></tr>
<tr><td><a href="https://casel.org/what-is-sel/">CASEL</a></td><td>Đặt tên mục tiêu theo 5 năng lực cảm xúc – xã hội</td><td><span class="label">[Đã xác nhận]</span> Phân tích gộp 424 nghiên cứu (Cipriano et al. 2023), chủ yếu ở trường học</td></tr>
<tr><td><a href="https://reachupandlearn.com/resources/">Reach Up</a></td><td>Chơi bằng đồ tự làm cho trẻ nhỏ</td><td><span class="label">[Đã xác nhận]</span> Theo dõi dài hạn ở Jamaica (Gertler et al.)</td></tr>
<tr><td>Lee, Talwar et al. 2014, <em>Psychological Science</em></td><td>Kể chuyện khen người nói thật</td><td><span class="label">[Đã xác nhận]</span> 268 trẻ 3–7 tuổi; tác dụng ngắn hạn</td></tr>
</tbody></table></div>
<div class="box warn">
  <h3>Giới hạn, nói thật</h3>
  <p><span class="label">[Suy luận]</span> Các chương trình trên phần lớn được thử theo nhóm, có người hướng dẫn. Tự học tại nhà chưa được chứng minh cho hiệu quả tương đương.
  Khóa này đang được dạy thử trong một gia đình, không có nhóm so sánh. Chúng tôi không hứa về điểm số hay chỉ số IQ.</p>
</div>

<h2>Xem trước khi dạy</h2>
<ul>
<li><a href="https://developingchild.harvard.edu/resources/videos/how-to-5-steps-for-brain-building-serve-and-return/">5 bước "Giao và đáp" – Harvard Center on the Developing Child</a> (video, tiếng Anh)</li>
<li><a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Hướng dẫn hoạt động chức năng điều hành – Harvard</a> (tài liệu PDF, tiếng Anh)</li>
<li><a href="https://reachupandlearn.com/resources/">Reach Up – tài nguyên và video</a> (tiếng Anh)</li>
</ul>

<h2>An toàn cho mọi buổi</h2>
<ul>
<li>Bé dưới 3 tuổi: không để vật nhỏ trong tầm với. Mẹo nhà: vật lọt qua lõi giấy vệ sinh là quá nhỏ.</li>
<li>Không dùng pin cúc áo, nam châm nhỏ, túi nilon, dao kéo sắc gần bé nhỏ.</li>
<li>Chơi với nước: người lớn luôn trong tầm tay; đổ nước ngay sau buổi.</li>
</ul>
{HELP_BOX}
''', current='/gia-dinh/')
