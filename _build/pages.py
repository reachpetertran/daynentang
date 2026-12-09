from common import page, HELP_BOX, PRINT_ROW

# ---------------- Trang chủ (giao diện "Nền", 09/12/2026) ----------------
from html import escape as _e
U28 = '/khoa-hoc/gia-dinh-2-8/'
NGON = [  # năm ngón = năm thói quen của khóa 2–8 (xem course.py)
 ('Ngón cái', 'Mình tự làm được', 'Tuần 1. Con tự làm một việc đã chọn.', '#f5b700', 86, 200, 118, -40, U28 + 'tuan-1/t1-minh-tu-lam-duoc/'),
 ('Ngón trỏ', 'Nhìn đích rồi đi', 'Tuần 3. Con tự đặt một mục tiêu nhỏ và tự kiểm.', '#e8506e', 112, 62, 176, -8, U28 + 'tuan-3/t3-nhin-dich-roi-di/'),
 ('Ngón giữa', 'Việc quan trọng làm trước', 'Tuần 5. Đá to vào hộp trước, giấy vụn sau.', '#12a08a', 170, 36, 196, 0, U28 + 'tuan-5/t5-viec-quan-trong-lam-truoc/'),
 ('Ngón áp út', 'Nghe – hiểu – cùng vui', 'Tuần 7. Nghe hết, nhắc lại ý người khác, rồi mới nói ý mình.', '#4fa3d1', 226, 58, 180, 7, U28 + 'tuan-7/t7-gay-noi-chuyen/'),
 ('Ngón út', 'Chăm cây của mình', 'Tuần 9. Ngủ, ăn, vận động, bình tĩnh: chăm cơ thể như chăm cây.', '#4c9a2a', 280, 110, 130, 16, U28 + 'tuan-9/t9-cham-cay-cua-minh/'),
]
ngon_svg = ''.join(
  f'<g transform="rotate({r} {x+25} {y+h})"><g class="ngon d{i+1}" data-i="{i}" data-ten="{_e(t)}" data-tq="{_e(q)}" data-mo="{_e(m)}" data-mau="{c}" data-link="{l}" tabindex="0" role="button" aria-label="{_e(t)}: {_e(q)}">'
  f'<rect x="{x}" y="{y}" width="50" height="{h+20}" rx="25" fill="{c}" stroke="#1f2a48" stroke-width="5"/>'
  f'<rect x="{x+14}" y="{y+12}" width="22" height="16" rx="8" fill="#fff" opacity=".55"/></g></g>'
  for i,(t,q,m,c,x,y,h,r,l) in enumerate(NGON))
t0,q0,m0,c0,*_ ,l0 = NGON[2]

MAU = {'sun':('#f5b700','#fff1c2'),'coral':('#e8506e','#fde3e9'),'teal':('#12a08a','#d3f2ec'),'plum':('#8a5cc7','#efe4fb'),'grass':('#4c9a2a','#e2f4d6')}
def bia(hinh, m):
    a, b = MAU[m]
    if hinh == 'tay':
        inner = ''.join(f'<rect x="{110+i*18}" y="{18+abs(2-i)*10}" width="14" height="70" rx="7" fill="{a}" stroke="#1f2a48" stroke-width="3"/>' for i in range(5))
        return f'<svg viewBox="0 0 300 96" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="300" height="96" fill="{b}"/>{inner}</svg>'
    if hinh == 'song':
        inner = ''.join(f'<path d="M0 {40+i*18} q37 -18 75 0 t75 0 75 0 75 0" fill="none" stroke="{a}" stroke-width="6"/>' for i in range(3))
        return f'<svg viewBox="0 0 300 96" preserveAspectRatio="none" aria-hidden="true"><rect width="300" height="96" fill="{b}"/>{inner}</svg>'
    if hinh == 'soc':
        inner = ''.join(f'<rect x="{i*24-10}" y="0" width="10" height="96" fill="{a}" opacity=".5" transform="skewX(-20)"/>' for i in range(15))
        return f'<svg viewBox="0 0 300 96" preserveAspectRatio="none" aria-hidden="true"><rect width="300" height="96" fill="{b}"/>{inner}</svg>'
    if hinh == 'tim':
        return (f'<svg viewBox="0 0 300 96" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="300" height="96" fill="{b}"/>'
                f'<path d="M150 80s-34-20-34-42a17 17 0 0 1 34-6 17 17 0 0 1 34 6c0 22-34 42-34 42z" fill="{a}" stroke="#1f2a48" stroke-width="3"/></svg>')
    if hinh == 'xu':
        inner = ''.join(f'<circle cx="{95+i*55}" cy="{56-i*8}" r="22" fill="{a}" stroke="#1f2a48" stroke-width="3"/><circle cx="{95+i*55}" cy="{56-i*8}" r="10" fill="none" stroke="#1f2a48" stroke-width="2"/>' for i in range(3))
        return f'<svg viewBox="0 0 300 96" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="300" height="96" fill="{b}"/>{inner}</svg>'
    inner = ''.join(f'<circle cx="{30+i*40}" cy="{30+(i%2)*36}" r="9" fill="{a}" stroke="#1f2a48" stroke-width="2.5"/>' for i in range(7))
    return f'<svg viewBox="0 0 300 96" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="300" height="96" fill="{b}"/>{inner}</svg>'

KHOA = [  # tên, số tuần, mô tả, nhóm tuổi, màu, hình, link
 ('Gia đình 2–8 tuổi: Bàn tay nền tảng', 12, '3 buổi mỗi tuần, 30 phút. Thói quen tự chủ, tư duy khám phá, giá trị tử tế bằng đồ có sẵn trong nhà. Trẻ không cần màn hình.', '2-8', 'sun', 'tay', U28),
 ('Gia đình 0–2 tuổi – Giao và Đáp', 8, '5 phút mỗi ngày: đáp lại lời "giao" của em bé, đọc sách từ sớm, vận động, ngủ an toàn.', '0-2', 'coral', 'cham', '/khoa-hoc/gia-dinh-0-2/'),
 ('Gia đình có con 10–14', 7, 'Thời gian riêng, lắng nghe để con muốn kể, điện thoại và mạng xã hội, áp lực bạn bè.', '10-14', 'plum', 'song', '/khoa-hoc/gia-dinh-10-14/'),
 ('Giá trị nhà mình', 4, 'Chọn 3–5 giá trị, biến thành việc làm, đặt nội quy và họp gia đình 15 phút mỗi tuần.', 'ca-nha', 'coral', 'tim', '/khoa-hoc/gia-tri-nha-minh/'),
 ('Tiền nhà mình', 6, 'Ghi thu chi, quỹ khẩn cấp, tránh tín dụng đen. Con học cần – muốn và hũ ba ngăn.', 'ca-nha 2-8', 'teal', 'xu', '/khoa-hoc/tien-nha-minh/'),
 ('Việc nhà chia đều', 4, 'Nhìn thấy mọi việc nhà kể cả phần nghĩ, chia lại cho công bằng, dạy con làm việc theo tuổi.', 'ca-nha 2-8', 'sun', 'soc', '/khoa-hoc/viec-nha-chia-deu/'),
 ('Vợ chồng đồng lòng', 6, 'Hai người một đội khi nuôi con, mở lời nhẹ khi bất đồng, tạm dừng khi giận, không kéo con vào.', 'ca-nha', 'plum', 'tim', '/khoa-hoc/vo-chong-dong-long/'),
 ('Nhà gọn, nhà an toàn', 4, 'Rà soát an toàn từng phòng, phòng cháy và sạc xe điện, lịch bảo trì, sơ cứu bỏng.', 'ca-nha 0-2 2-8', 'grass', 'soc', '/khoa-hoc/nha-gon-nha-an-toan/'),
 ('Gia đình và cộng đồng', 4, 'Ông bà và chuyện gia đình, mạng lưới giúp nhau, kế hoạch màn hình gia đình, cả nhà làm việc tốt.', 'ca-nha', 'teal', 'cham', '/khoa-hoc/gia-dinh-va-cong-dong/'),
]
khoa_html = ''.join(
  f'<a class="khoa" href="{l}" data-tuoi="{t}"><span class="bia">{bia(h, m)}</span><span class="noi"><h3>{_e(n)}</h3><p>{_e(d)}</p>'
  f'<span class="chan"><span class="tag">Đang thử nghiệm · đủ {w} tuần</span></span></span></a>'
  for n,w,d,t,m,h,l in KHOA)

page('/', 'Dạy Nền Tảng – nền tảng làm người, tự học miễn phí – daynentang.com',
 'Khóa học miễn phí, dựa trên bằng chứng, giúp gia đình và mỗi người tự học năng lực, đạo đức, tinh thần, thể chất.',
 f'''
<section class="hero-nen band"><div class="rong">
  <div>
    <h1>Nền tảng làm người, bắt đầu từ gia đình</h1>
    <p class="lead">daynentang.com giúp mỗi gia đình và mỗi người tự học bốn nền tảng: năng lực, đạo đức, tinh thần, thể chất.
    Mỗi bài dựa trên bằng chứng và dùng được ngay, kể cả khi không có tiền, không có thầy.</p>
    <div class="cta">
      <a class="btn primary" href="/gia-dinh/">Tôi là bố mẹ</a>
      <a class="btn" href="/ca-nhan/">Tôi tự học</a>
      <a class="btn warm" href="/can-giup-ngay/">Tôi cần giúp ngay</a>
    </div>
  </div>
  <figure class="tay-khung" aria-label="Bàn tay nền tảng: bấm từng ngón để xem thói quen">
    <svg class="tay" viewBox="0 0 400 400" role="group" aria-label="Năm ngón tay là năm thói quen">
      <ellipse cx="205" cy="384" rx="120" ry="10" fill="#1f2a48" opacity=".12"/>
      <g id="cacNgon">{ngon_svg}</g>
      <rect x="104" y="196" width="200" height="176" rx="74" fill="#fff" stroke="#1f2a48" stroke-width="5"/>
      <path d="M170 306q34 26 68 0" fill="none" stroke="#1f2a48" stroke-width="5" stroke-linecap="round"/>
      <circle cx="172" cy="270" r="7" fill="#1f2a48"/><circle cx="236" cy="270" r="7" fill="#1f2a48"/>
      <circle cx="150" cy="296" r="10" fill="#e8506e" opacity=".35"/><circle cx="258" cy="296" r="10" fill="#e8506e" opacity=".35"/>
    </svg>
    <div class="loi-tay" id="loiTay" aria-live="polite"><span class="so">3</span><b>{_e(q0)}</b><span>{_e(t0)} · {_e(m0)} <a href="{l0}">Xem bài</a></span></div>
    <p class="small muted">Bàn tay nền tảng của khóa Gia đình 2–8 tuổi. Bấm từng ngón tay.</p>
  </figure>
</div></section>

<section class="band"><div class="rong">
  <h2>Mỗi khóa hứa hai điều</h2>
  <div class="hua">
    <div class="card"><svg viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="32" fill="#fde3e9" stroke="#1f2a48" stroke-width="3"/><path d="M38 14 24 40h12l-4 18 16-28H36z" fill="#e8506e" stroke="#1f2a48" stroke-width="3" stroke-linejoin="round"/></svg>
      <div><h3>Giúp ngay</h3><p>Một kết quả thực tế bạn thấy được trong 1–2 tuần.</p></div></div>
    <div class="card"><svg viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="32" fill="#d3f2ec" stroke="#1f2a48" stroke-width="3"/><path d="M36 58V30M36 38c-10 0-14-8-14-14 8 0 14 4 14 14zM36 32c0-10 6-16 16-16 0 8-6 16-16 16z" fill="#12a08a" stroke="#1f2a48" stroke-width="3" stroke-linejoin="round"/></svg>
      <div><h3>Xây lâu dài</h3><p>Một cách nghĩ và một kỹ năng dùng được nhiều năm.</p></div></div>
  </div>
</div></section>

<section class="band dai-khoa" id="khoa-hoc"><div class="rong">
  <h2>Khóa đang mở cho gia đình</h2>
  <div class="loc" role="group" aria-label="Lọc theo tuổi con" id="locKhoa" hidden>
    <span class="small muted">Con nhà bạn:</span>
    <button type="button" aria-pressed="true" data-loc="tat">Tất cả</button><button type="button" aria-pressed="false" data-loc="0-2">0–2 tuổi</button>
    <button type="button" aria-pressed="false" data-loc="2-8">2–8 tuổi</button><button type="button" aria-pressed="false" data-loc="10-14">10–14 tuổi</button><button type="button" aria-pressed="false" data-loc="ca-nha">Cả nhà</button>
  </div>
  <div class="luoi" id="luoiKhoa">{khoa_html}</div>
</div></section>

<section class="band"><div class="rong">
  <h2>Bốn trụ cột</h2>
  <div class="tru">
    <div class="card mau-T"><div class="dau-tru"><svg viewBox="0 0 24 24"><path d="M4 20h16M7 16l3-8 4 5 3-9"/></svg></div><h3>Năng lực</h3><p>Tự phục vụ, lập kế hoạch, ưu tiên, quản lý tiền và việc nhà.</p></div>
    <div class="card mau-G"><div class="dau-tru"><svg viewBox="0 0 24 24"><path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.5-7 10-7 10z"/></svg></div><h3>Đạo đức</h3><p>Trung thực, biết ơn, tử tế, trách nhiệm, tinh thần lao động.</p></div>
    <div class="card mau-K"><div class="dau-tru"><svg viewBox="0 0 24 24"><path d="M3 12h4l2-5 4 10 2-5h6"/></svg></div><h3>Tinh thần</h3><p>Gọi tên cảm xúc, thở ngắn, bình tĩnh khi giận, biết khi nào cần giúp.</p></div>
    <div class="card mau-X"><div class="dau-tru"><svg viewBox="0 0 24 24"><circle cx="12" cy="5" r="2"/><path d="M12 7v6M8 21l4-8 4 8M7 10h10"/></svg></div><h3>Thể chất</h3><p>Giấc ngủ, vận động, bữa cơm chung, an toàn trong nhà.</p></div>
  </div>
  <div class="box">
    <h3>Cách chúng tôi làm</h3>
    <p>Mỗi bài ghi nguồn và nhãn mức độ chắc chắn. Chúng tôi chỉ mượn ý tưởng từ chương trình có bản quyền và viết lại hoàn toàn.
    Bài được gia đình người soạn dạy thử trước khi đăng. <a href="/gioi-thieu/">Đọc nguyên tắc</a>.</p>
  </div>
</div></section>
''', current='/', full=True, scripts=('/assets/trang-chu.js',))

# ---------------- Gia đình ----------------
FAMILY = [
 ('G3','Gia đình 2–8 tuổi','Thói quen tự chủ, khám phá khoa học, giá trị tử tế qua 30 phút chơi.','12 tuần','/khoa-hoc/gia-dinh-2-8/',True),
 ('G1','Giá trị nhà mình','Cả nhà thống nhất 3–5 giá trị và nội quy; họp gia đình 15 phút mỗi tuần.','4 tuần','/khoa-hoc/gia-tri-nha-minh/',True),
 ('G6','Tiền nhà mình','Bảng thu chi tháng, quỹ khẩn cấp, dạy con làm – tiết kiệm – chi.','6 tuần','/khoa-hoc/tien-nha-minh/',True),
 ('G7','Việc nhà chia đều','Phân công việc nhà công bằng; bảng việc nhà theo tuổi cho con.','4 tuần','/khoa-hoc/viec-nha-chia-deu/',True),
 ('G2','Gia đình 0–2 tuổi','Tương tác "giao và đáp" 5 phút mỗi ngày để xây gắn bó và ngôn ngữ.','8 tuần','/khoa-hoc/gia-dinh-0-2/',True),
 ('G4','Gia đình có con 10–14','Đồng hành tuổi dậy thì: trò chuyện, ranh giới, tự lập.','7 tuần','/khoa-hoc/gia-dinh-10-14/',True),
 ('G5','Vợ chồng đồng lòng','Cùng một đội khi nuôi con; nói chuyện khi bất đồng.','6 tuần','/khoa-hoc/vo-chong-dong-long/',True),
 ('G8','Nhà gọn, nhà an toàn','Rà soát an toàn nhà, thực đơn tuần, lịch bảo trì.','4 tuần','/khoa-hoc/nha-gon-nha-an-toan/',True),
 ('G9','Gia đình và cộng đồng','Ông bà, họ hàng, hàng xóm, quy tắc màn hình gia đình.','4 tuần','/khoa-hoc/gia-dinh-va-cong-dong/',True),
]
cards = ''
for code,name,desc,dur,href,live in FAMILY:
    tag = '<span class="tag">Đang mở</span>' if live else '<span class="tag soon">Đang soạn</span>'
    inner = f'{tag}<h3>{name}</h3><p>{desc}</p><p class="small muted">{dur}</p>'
    cards += f'<a class="card" href="{href}">{inner}</a>' if href else f'<div class="card">{inner}</div>'
page('/gia-dinh/', 'Gia đình', 'Khóa học miễn phí cho bố mẹ: nuôi dạy con, giá trị gia đình, tiền, việc nhà, nhà cửa, quan hệ.',
f'''
<p class="eyebrow">Trọng tâm chính</p>
<h1>Gia đình</h1>
<p class="lead">Các khóa giúp bố mẹ có cách nghĩ, kỹ năng và công cụ để xây một gia đình có giá trị rõ, chăm chỉ, chính trực và tử tế.
Với trẻ nhỏ, bố mẹ là người hướng dẫn và đồng hành cùng con.</p>
<div class="grid">{cards}</div>
<p class="small muted">Khóa "Đang soạn" sẽ mở dần. Mỗi khóa chỉ đăng sau khi được dạy thử và có góp ý của các gia đình khác.</p>
''', current='/gia-dinh/')

# ---------------- Cá nhân ----------------
PERSONAL = [
 ('Lớn lên an toàn','Bạn 10–14 tuổi, có người lớn đồng hành'),('Hiểu mình','Bạn 13–17 tuổi tự học'),('Tự học – tự quản','Học sinh lớp 12 và sinh viên'),
 ('Vững nghề','Người học nghề 15–24 tuổi'),('15 phút mỗi ngày','Công nhân, lao động phổ thông'),('Tự tin – an toàn','Phụ nữ, trẻ em gái'),
 ('Tự lập từng bước','Người khuyết tật và gia đình'),('Chăm tâm trí cơ bản','Người gặp khó khăn tâm lý'),
 ('Vận động an toàn','Người yếu sức'),('Nền tảng không cần điện','Nơi thiếu điện, nước, trường học'),
]
OPEN_P = {'Lớn lên an toàn': '/khoa-hoc/lon-len-an-toan/', 'Hiểu mình': '/khoa-hoc/hieu-minh/', 'Tự học – tự quản': '/khoa-hoc/tu-hoc-tu-quan/', 'Vững nghề': '/khoa-hoc/vung-nghe/', '15 phút mỗi ngày': '/khoa-hoc/15-phut-moi-ngay/', 'Tự tin – an toàn': '/khoa-hoc/tu-tin-an-toan/', 'Tự lập từng bước': '/khoa-hoc/tu-lap-tung-buoc/', 'Chăm tâm trí cơ bản': '/khoa-hoc/cham-tam-tri-co-ban/', 'Vận động an toàn': '/khoa-hoc/van-dong-an-toan/', 'Nền tảng không cần điện': '/khoa-hoc/nen-tang-khong-can-dien/'}
pc = ''.join((f'<a class="card" href="{OPEN_P[n]}"><span class="tag">Đang mở</span><h3>{n}</h3><p class="muted">{a}</p></a>' if n in OPEN_P else f'<div class="card"><span class="tag soon">Đang soạn</span><h3>{n}</h3><p class="muted">{a}</p></div>') for n,a in PERSONAL)
page('/ca-nhan/', 'Cá nhân', 'Khóa tự học miễn phí theo từng đối tượng: thiếu niên, sinh viên, người lao động, người khuyết tật và nhiều nhóm khác.',
f'''
<h1>Cá nhân</h1>
<p class="lead">Khóa cho người tự học, theo từng hoàn cảnh. Các khóa này sẽ mở sau trọng tâm Gia đình.</p>
<div class="grid">{pc}</div>
<div class="box"><p>Muốn đi sâu về tinh thần (Khắc kỷ, Phật giáo, thiền và lối sống kỷ luật)? Phần chuyên sâu sẽ có ở trang chị em <strong>tamhonkhoe.com</strong>.</p></div>
{HELP_BOX}
''', current='/ca-nhan/')

# ---------------- Cần giúp ngay ----------------
page('/can-giup-ngay/', 'Cần giúp ngay', 'Số điện thoại hỗ trợ khẩn cấp tại Việt Nam: 111 bảo vệ trẻ em, 115 cấp cứu, Đường dây Ngày Mai.',
'''
<h1>Cần giúp ngay</h1>
<p class="lead">Nếu bạn hoặc người khác đang gặp nguy hiểm, hãy gọi ngay. Trang web này không thay thế bác sĩ, nhà tâm lý hay cơ quan chức năng.</p>
<div class="table-wrap"><table>
<thead><tr><th>Số</th><th>Khi nào gọi</th><th>Thời gian</th></tr></thead>
<tbody>
<tr><td><strong>115</strong></td><td>Cấp cứu y tế</td><td>24/7</td></tr>
<tr><td><strong>111</strong></td><td>Tổng đài quốc gia bảo vệ trẻ em: trẻ bị xâm hại, bạo lực, bỏ rơi hoặc cần tư vấn</td><td>24/7, miễn phí</td></tr>
<tr><td><strong>096 306 1414</strong></td><td>Đường dây nóng Ngày Mai: người đang trầm cảm, có ý nghĩ tự hại, và người thân</td><td>13:00–20:30, thứ Tư đến Chủ nhật</td></tr>
<tr><td><strong>117</strong></td><td>Tổng đài quốc gia về phòng, chống bạo lực gia đình: tư vấn, hỗ trợ, kết nối dịch vụ (vận hành từ 9/2026)</td><td>24/7</td></tr>
<tr><td><strong>112</strong></td><td>Tìm kiếm, cứu nạn</td><td>24/7</td></tr>
<tr><td><strong>113 / 114</strong></td><td>Công an / Cứu hỏa</td><td>24/7</td></tr>
</tbody></table></div>
<p class="small muted">Thông tin tra ngày 28/10/2026 từ tongdai111.vn và duongdaynongngaymai.vn. Chúng tôi kiểm tra lại mỗi quý. Nếu một số không gọi được, hãy gọi 115 hoặc đến cơ sở y tế gần nhất. Bộ Y tế đã đề xuất gộp các số khẩn cấp thành một số chung; khi có thay đổi chính thức, chúng tôi sẽ cập nhật.</p>
<h2>Trong lúc chờ</h2>
<ul>
<li>Ở cạnh người đang gặp nguy hiểm, nếu bạn an toàn.</li>
<li>Cất vật nguy hiểm ra xa: dao, thuốc, dây.</li>
<li>Nói chậm, nghe nhiều. Không cần nói đúng; chỉ cần ở đó.</li>
</ul>
''', current=None)

# ---------------- Giới thiệu ----------------
page('/gioi-thieu/', 'Giới thiệu', 'Sứ mệnh, nguyên tắc, chính sách quyền riêng tư và giấy phép của daynentang.com.',
'''
<h1>Giới thiệu</h1>
<h2>Sứ mệnh</h2>
<p>daynentang.com giúp mỗi gia đình và mỗi người tự học miễn phí bốn nền tảng làm người: năng lực, đạo đức, tinh thần, thể chất.
Mỗi bài dựa trên bằng chứng và dùng được ngay, kể cả khi không có tiền, không có thầy.</p>
<p><strong>Tầm nhìn:</strong> mọi gia đình Việt, dù nghèo hay ở xa, đều có một bộ nền tảng tin cậy để tự đứng vững và giúp người khác.</p>

<h2>Sáu nguyên tắc</h2>
<ol>
<li><strong>Bằng chứng.</strong> Mỗi bài ghi nguồn và một trong bốn nhãn: Đã xác nhận, Suy luận, Đánh giá chuyên môn, Cần kiểm chứng.</li>
<li><strong>Miễn phí thật.</strong> Không thu phí, không quảng cáo, không bán dữ liệu.</li>
<li><strong>Riêng tư cho trẻ.</strong> Không đăng tên, ảnh hay giọng nói của trẻ.</li>
<li><strong>An toàn.</strong> Mỗi bài có mục An toàn. Bài về tâm lý luôn có số đường dây nóng.</li>
<li><strong>Dễ tiếp cận.</strong> Có bản in, chữ rõ, dùng được trên điện thoại yếu và mạng chậm.</li>
<li><strong>Liêm chính.</strong> Không phóng đại hiệu quả, không dùng thương hiệu của người khác, sửa lỗi công khai.</li>
</ol>

<h2>Ai soạn bài?</h2>
<p>Người soạn là một người cha làm công việc đánh giá và đào tạo. Bài được soạn cùng trợ lý AI, kiểm chứng nguồn, rồi dạy thử với chính gia đình trước khi đăng.
Kết quả dạy thử trong một gia đình chưa phải bằng chứng khoa học; chúng tôi ghi rõ điều đó trong từng khóa.</p>

<h2 id="rieng-tu">Quyền riêng tư</h2>
<ul>
<li>Trang không dùng cookie, không có công cụ theo dõi, không có quảng cáo.</li>
<li>Trang không tải phông chữ hay mã từ bên ngoài.</li>
<li>Các công cụ trên trang (nếu có) chỉ lưu dữ liệu trên máy của bạn, không gửi đi đâu.</li>
<li>Khi bạn chọn ngôn ngữ (Tiếng Việt hoặc English), trình duyệt ghi nhớ lựa chọn đó trên máy bạn. Trang không gửi lựa chọn này đi đâu.</li>
<li>Nếu trình duyệt không dùng tiếng Việt, trang hỏi Cloudflare một câu: lượt truy cập này có từ Việt Nam không? Câu trả lời chỉ là có hoặc không, dùng một lần để quyết định có gợi ý tiếng Anh hay không. Không lưu lại.</li>
<li>Nhà cung cấp hạ tầng (Cloudflare) có thể ghi nhật ký kỹ thuật cơ bản để vận hành và chống tấn công.</li>
</ul>

<h2 id="chia-se">Dữ liệu ở trang Chia sẻ</h2>
<ul>
<li><strong>Chúng tôi lưu:</strong> nội dung bạn viết, loại chia sẻ, bài học liên quan, chế độ hiển thị, ngày gửi; và nếu bạn tự điền: tên hiển thị, tỉnh/thành, tuổi con.</li>
<li><strong>Chúng tôi không lưu:</strong> địa chỉ IP, email, số điện thoại, tài khoản hay cookie của bạn.</li>
<li><strong>Duyệt trước khi đăng:</strong> mọi bài được người quản lý trang đọc trước. Bài có thông tin nhận diện trẻ em, quảng cáo, xúc phạm hoặc nội dung nguy hại sẽ bị sửa bỏ phần đó hoặc không đăng.</li>
<li><strong>Riêng tư:</strong> bài chọn "Riêng tư" chỉ người quản lý trang đọc, dùng để sửa bài học, không bao giờ đăng.</li>
<li><strong>Dùng để làm gì:</strong> sửa và cải thiện bài học; tổng hợp ẩn danh (ví dụ: "12 gia đình gặp khó ở bước 3") cho trang web, video và ứng dụng sau này. Không bán, không chia sẻ cho bên thứ ba.</li>
<li><strong>Lưu trữ:</strong> dữ liệu nằm trên dịch vụ cơ sở dữ liệu Cloudflare D1.</li>
<li><strong>Xin xóa bài:</strong> gửi một chia sẻ loại "Góp ý cho bài", ghi "Xin xóa bài #mã" (mã hiện ra sau khi bạn gửi). Chúng tôi xóa khi nhận được.</li>
<li>Chỉ người từ 18 tuổi được gửi chia sẻ.</li>
</ul>

<h2 id="giay-phep">Giấy phép</h2>
<p>Nội dung tự viết trên trang được chia sẻ theo giấy phép <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.vi">CC BY-NC-SA 4.0</a>:
bạn được in, chia sẻ, chỉnh sửa cho mục đích phi thương mại, ghi nguồn daynentang.com và giữ cùng giấy phép.
Tài liệu của tổ chức khác thuộc quyền của họ; chúng tôi chỉ dẫn link.</p>

<h2>Trang chị em</h2>
<ul>
<li><a href="https://tienganhcanban.com">tienganhcanban.com</a> – học tiếng Anh.</li>
<li>tamhonkhoe.com – tinh thần chuyên sâu: Khắc kỷ, Phật giáo, thiền, lối sống kỷ luật (sắp ra mắt).</li>
<li>trachnhiemxahoi.com – trách nhiệm xã hội, quyền con người, quyền lao động (sắp ra mắt).</li>
<li>hocsauhocrong.com – kiến thức học thuật (sắp ra mắt).</li>
</ul>

<h2>Nhật ký sửa đổi</h2>
<ul>
<li>03/11/2026: Mở khóa Nền tảng không cần điện: 11 bài in một lần, dùng không cần điện, cho bố mẹ ở nơi thiếu điều kiện và người tự học từ 15 tuổi, có phần làm cùng con, kèm 24 hình và Sổ nền tảng không cần điện. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa Vận động an toàn: 10 bài cho người cao tuổi, người mới ốm dậy, người có bệnh mạn tính đã ổn định và người ít vận động, mỗi động tác có 3 mức, kèm 25 hình và Sổ vận động an toàn. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa Chăm tâm trí cơ bản: 10 bài cho người từ 15 tuổi đang căng thẳng, buồn, lo kéo dài, kèm 22 hình và Sổ chăm tâm trí có Kế hoạch giữ vững. Mỗi bài có khối Cần giúp ngay ở đầu trang. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa Tự lập từng bước: 10 bài cho người khuyết tật từ 15 tuổi và người thân, có phần dễ đọc và bảng điều chỉnh theo dạng khuyết tật, kèm 22 hình và Sổ tự lập từng bước. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Thêm bản tiếng Anh cho trang chủ, Gia đình, Cá nhân, Giới thiệu, Cần giúp ngay, Bằng chứng và tuần 1 khóa Gia đình 2–8 tuổi. Chỉ khách truy cập từ nước ngoài, dùng trình duyệt không phải tiếng Việt, mới thấy dải gợi ý chuyển sang tiếng Anh. Trang luôn mở bằng tiếng Việt.</li>
<li>03/11/2026: Mở khóa Tự tin – an toàn: 10 bài cho bạn nữ từ 13 tuổi và phụ nữ, kèm 23 hình và Kế hoạch an toàn của tôi. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa 15 phút mỗi ngày: 20 bài cho người lao động từ 15 tuổi, kèm 42 hình và Sổ 15 phút. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa Vững nghề: 10 bài cho người học nghề 15–24 tuổi, kèm 22 hình và Sổ tay nghề của tôi. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa Tự học – tự quản: 10 bài cho học sinh lớp 12 và sinh viên, kèm 22 hình và Sổ tự quản học kỳ. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa Hiểu mình (13–17): 8 bài cho bạn 13–17 tuổi tự học, kèm 19 hình và Hồ sơ hiểu mình. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>03/11/2026: Mở khóa Cá nhân đầu tiên, Lớn lên an toàn (10–14): 8 bài cho bạn 10–14 tuổi tự đọc, kèm 20 hình và Bản đồ an toàn của tôi. Bản chưa dạy thử, chưa có chuyên gia duyệt.</li>
<li>28/10/2026: Mở khóa Nhà gọn, nhà an toàn và khóa Gia đình và cộng đồng (mỗi khóa 4 tuần, bản chưa dạy thử) kèm 20 hình, Phiếu rà soát nhà và Sổ tay cộng đồng. Đủ 9 khóa Gia đình.</li>
<li>28/10/2026: Mở khóa Vợ chồng đồng lòng (6 tuần, 6 bài, bản chưa dạy thử) kèm 14 hình và Sổ tay vợ chồng. Thêm Tổng đài 117 vào trang Cần giúp ngay.</li>
<li>28/10/2026: Mở khóa Gia đình có con 10–14 (7 tuần, 7 bài, bản chưa dạy thử) kèm 16 hình và Thỏa thuận gia đình.</li>
<li>28/10/2026: Mở khóa Gia đình 0–2 tuổi – Giao và Đáp (8 tuần, 8 bài, bản chưa dạy thử) kèm 18 hình và Nhật ký giao và đáp.</li>
<li>28/10/2026: Mở khóa Việc nhà chia đều (4 tuần, 8 bài, bản chưa dạy thử) kèm 18 hình và Bảng việc nhà.</li>
<li>28/10/2026: Mở khóa Tiền nhà mình (6 tuần, 12 bài, bản chưa dạy thử) kèm 26 hình, Bảng thu chi và Hũ ba ngăn.</li>
<li>28/10/2026: Mở khóa Giá trị nhà mình (4 tuần, 8 bài, bản chưa dạy thử) kèm 26 hình, Phiếu giá trị và Biên bản họp gia đình.</li>
<li>28/10/2026: Thêm bài tuần 9–12 (bản chưa dạy thử) kèm 36 hình; khóa Gia đình 2–8 đủ 12 tuần.</li>
<li>28/10/2026: Thêm bài tuần 5–8 (bản chưa dạy thử) kèm 36 hình, có sơ đồ quy trình và sơ đồ nguyên lý; thêm 3 sơ đồ ở trang khóa học.</li>
<li>28/10/2026: Thêm 36 hình minh họa tự vẽ cho 12 bài học (cùng giấy phép CC BY-NC-SA 4.0; nhân vật là con vật tự sáng tác, không dùng ảnh trẻ em).</li>
<li>28/10/2026: Thêm trang Chia sẻ (ẩn danh hoặc công khai, duyệt trước khi đăng). Thêm bài tuần 2–4 của khóa Gia đình 2–8 (bản chưa dạy thử).</li>
<li>28/10/2026: Ra mắt trang. Mở khóa Gia đình 2–8 tuổi, tuần 1.</li>
</ul>
''', current='/gioi-thieu/')
