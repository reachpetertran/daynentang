# Bản tiếng Anh – daynentang.com
# Dịch từ trang tiếng Việt. Khi hai bản khác nhau, bản tiếng Việt là bản gốc.
import os, html
from common import page, ROOT, PRINT_ROW_EN, HELP_BOX_EN

V, I, E, C = ('<span class="label">[Verified]</span>', '<span class="label">[Inference]</span>',
              '<span class="label">[Expert judgement]</span>', '<span class="label">[Needs checking]</span>')

# ======================= Hình minh họa tiếng Anh =======================
FIG_SRC = os.path.join(ROOT, 'assets', 'minh-hoa')
FIG_OUT = os.path.join(FIG_SRC, 'en')
os.makedirs(FIG_OUT, exist_ok=True)

# Chuỗi trong SVG gốc -> chuỗi tiếng Anh (thay trong >…</text>, <title> và aria-label)
FIG_TEXT = {
 'khoa-1.svg': {'Bàn tay nền tảng': 'The Foundation Hand', 'Ngón cái': 'Thumb', 'Tự làm được': 'I can do it',
                'Ngón trỏ': 'Index', 'Nhìn đích': 'See the goal', 'Ngón giữa': 'Middle',
                'Việc quan trọng trước': 'Important things first', 'Áp út': 'Ring', 'Cùng vui': 'Fun together',
                'Ngón út': 'Little', 'Chăm cây': 'Grow well'},
 'khoa-2.svg': {'Chu trình Khoa học bằng tay': 'Hands-on science cycle', 'Khoa học bằng tay': 'Hands-on science',
                '1. Quan sát': '1. Look', '2. Đoán': '2. Guess', '3. Thử': '3. Try', '4. Kể lại': '4. Tell'},
 'khoa-3.svg': {'Một buổi 30 phút': 'A 30-minute session', 'Kết nối': 'Connect', 'Thở': 'Breathe',
                'Hoạt động': 'Activity', 'Kể lại': 'Retell', 'Mang về': 'Use it',
                'Mệt thì dừng ở bước đang làm': 'Tired? Stop at the current step'},
 't1-1.svg': {'Bảng buổi sáng': 'Morning chart', 'Bảng buổi sáng của con': 'My morning chart', 'Dậy': 'Get up',
              'Đánh răng': 'Teeth', 'Mặc đồ': 'Dress', 'Ăn sáng': 'Breakfast', 'Xếp cặp': 'Pack bag',
              'Con khoanh 1 việc sẽ tự làm tuần này': 'Circle 1 job you will do yourself this week'},
 't1-2.svg': {'Trò Người máy': 'Robot game', '"Bố giơ tay trái lên!"': '"Robot, lift your left arm!"',
              'Trò "Người máy": làm đúng từng lời con nói': 'Robot game: do exactly what the child says'},
 't1-3.svg': {'Cất đồ chơi vào rổ': 'Toys back in the basket', '"Đồ chơi về nhà…"': '"Toys go home…"'},
 'k1-1.svg': {'Chậu nước thử nổi chìm': 'Float-or-sink tub', 'Nổi hay chìm?': 'Float or sink?', 'nổi': 'floats', 'chìm': 'sinks'},
 'k1-2.svg': {'Chai rỗng và chai đầy nước': 'Empty bottle and full bottle',
              'Hai chai giống nhau – vì sao khác?': 'Same bottles – why different?',
              'chai rỗng': 'empty bottle', 'chai đầy nước (nằm thấp)': 'full bottle (sits low)'},
 'k1-3.svg': {'Bảng ghi Vật – Đoán – Kết quả': 'Record sheet: Object – Guess – Result', 'Vật': 'Object',
              'Con đoán': 'My guess', 'Kết quả': 'Result', 'Thìa': 'Spoon', 'Chai rỗng': 'Empty bottle',
              'Quả cam': 'Orange', 'Khối gỗ': 'Wood block', 'C': 'S', 'N': 'F'},
 'g1-1.svg': {'Khủng long Tí làm vỡ chậu cây': 'Ti the Dinosaur breaks a flower pot',
              'Tí lỡ quẫy đuôi làm vỡ chậu cây': 'Ti’s tail knocks over the flower pot'},
 'g1-2.svg': {'Tí nói thật với bà': 'Ti tells Grandma the truth', '"Bà ơi, cháu xin lỗi"': '"Grandma, I’m sorry"',
              '"Cảm ơn cháu nói thật"': '"Thanks for telling me"'},
 'g1-3.svg': {'Ba bước Dừng – Thở – Nói': 'Three steps: Stop – Breathe – Tell', 'Dừng – Thở – Nói': 'Stop – Breathe – Tell',
              'DỪNG': 'STOP', '1. Dừng lại': '1. Stop', '2. Thở 1 hơi': '2. One breath', '3. Nói thật': '3. Tell the truth'},
 # Tuần 3, 5, 7, 9 – bài T (dịch 10/12/2026)
 't3-1.svg': {'Ném tất vào rổ': 'Sock toss', 'Nhìn đích trước rồi mới ném': 'Look at the goal, then throw'},
 't3-2.svg': {'Bảng đích ngày mai': 'Tomorrow’s goal chart', 'Đích: tự xếp cặp': 'Goal: pack my bag',
              'Bước 1: để cặp cạnh bàn': 'Step 1: bag by the desk', 'Bước 2: xếp theo thời khóa biểu': 'Step 2: pack by timetable',
              'Đích ngày mai': 'Tomorrow’s goal'},
 't3-3.svg': {'Hai tranh để con nhỏ chọn': 'Two pictures for the toddler', 'Cất dép': 'Put shoes away',
              'Tưới cây': 'Water the plant', 'Con chọn việc nào?': 'Which job will you do?'},
 't5-1.svg': {'Nguyên lý đá to vào trước': 'Big rocks first', 'Đá to vào trước': 'Big rocks first',
              'Đá to trước: vừa hết': 'Rocks first: all fit', 'Sỏi trước: đá không vừa': 'Pebbles first: no room'},
 't5-2.svg': {'Thứ tự trong ngày': 'Order of the day', 'Thứ tự của con hôm nay': 'My order today',
              '1. Việc chính': '1. Main job', '(bài, xếp cặp)': '(homework)', '2. Việc nhà': '2. Housework',
              '(cất đồ)': '(tidy up)', '3. Chơi': '3. Play', '(thật vui!)': '(have fun!)'},
 't5-3.svg': {'Đầu tiên – rồi': 'First – then', 'Đầu tiên: xếp cặp': 'First: pack bag', 'Rồi: chơi xe': 'Then: toy car',
              '"Đầu tiên… rồi…"': '"First… then…"'},
 't7-1.svg': {'Vòng gậy nói chuyện': 'The talking-stick circle', 'Gậy nói chuyện': 'Talking stick', 'Cầm gậy': 'Hold stick',
              'thì nói': 'and talk', 'Người khác': 'Others', 'nghe': 'listen', 'Nhắc lại': 'Repeat', 'ý bạn': 'the idea',
              'Chuyền': 'Pass', 'gậy': 'the stick'},
 't7-2.svg': {'Nghe bằng cả cơ thể': 'Whole-body listening', 'Mắt nhìn người nói': 'Eyes on the speaker',
              'Tai nghe': 'Ears listen', 'Miệng chờ': 'Mouth waits', 'Tay yên': 'Hands still', 'Chân đứng yên': 'Feet still'},
 't7-3.svg': {'Cả nhà ngồi vòng tròn': 'The family sits in a circle', '"Con nghĩ là…"': '"I think…"',
              'Ai cầm gậy thì nói': 'Hold the stick to talk'},
 't9-1.svg': {'Cây cần gì – con cần gì': 'What plants need – what I need', 'Cây': 'Plant', 'Con': 'Me',
              'Nước': 'Water', 'Ăn uống': 'Food', 'Nắng': 'Sunlight', 'Vận động': 'Movement', 'Đất tốt': 'Good soil', 'Giấc ngủ': 'Sleep'},
 't9-2.svg': {'Nếp trước giờ ngủ': 'Bedtime routine', 'Tắm,': 'Bath,', 'thay đồ': 'pyjamas', 'Đánh': 'Brush', 'răng': 'teeth',
              'Đọc': 'Read', 'truyện': 'a story', 'Tắt đèn,': 'Lights off,', 'chúc ngủ': 'say good', 'ngon': 'night',
              'Cùng giờ mỗi tối, kể cả cuối tuần': 'Same time every night, weekends too'},
 'k3-1.svg': {'Hai cốc thí nghiệm ngày 0': 'Two test cups on day 0', 'Có nước': 'Water', 'Không nước': 'No water',
              'Ngày 0: gieo hạt, chỉ khác nước': 'Day 0: same cups, only water differs'},
 'k3-2.svg': {'Đếm hạt đậu': 'Counting the beans', 'Người lớn': 'An adult', 'giữ túi hạt': 'holds the bag',
              'Đếm hạt trước và sau buổi': 'Count the beans before and after', '8 hạt mỗi cốc': '8 beans per cup'},
 'k3-3.svg': {'Nhật ký mầm': 'Sprout diary', 'Ngày 0': 'Day 0', 'Ngày 1': 'Day 1', 'Ngày 2': 'Day 2', 'Ngày 3': 'Day 3', 'Ngày 4': 'Day 4',
              'Nhật ký mầm: mỗi ngày vẽ 1 hình': 'Sprout diary: draw 1 picture a day'},
 'g3-1.svg': {'Mèo Mướp xếp dép': 'Muop the Cat lines up the slippers', 'Mướp xếp dép cho ông': 'Muop tidies slippers'},
 'g3-2.svg': {'Sổ việc tốt bí mật': 'Secret good-deed notebook', 'Sổ bí mật': 'Secret notebook', 'Xếp dép cho ông': 'Grandpa’s slippers',
              'Gấp khăn cho mẹ': 'Fold Mum’s towel', 'Rót nước cho bố': 'Water for Dad'},
 'g3-3.svg': {'Con nhỏ giúp mang khăn': 'The toddler carries a towel', '"Cảm ơn con đã giúp!"': '"Thank you for helping!"'},
 't9-3.svg': {'Số giờ ngủ khuyến nghị theo tuổi': 'Recommended sleep by age', 'Ngủ bao lâu mỗi ngày?': 'How much sleep a day?',
              '1–2 tuổi': 'Age 1–2', '11–14 giờ': '11–14 hours', '3–5 tuổi': 'Age 3–5', '10–13 giờ': '10–13 hours',
              '6–12 tuổi': 'Age 6–12', '9–12 giờ': '9–12 hours',
              'Theo khuyến nghị AASM 2016 (có tính giấc trưa cho trẻ nhỏ)': 'AASM 2016 (naps count for young children)'},
}

def _fig_text(fn, mapping):
    s = open(os.path.join(FIG_SRC, fn), encoding='utf-8').read()
    for vi, en in mapping.items():
        ev, ee = html.escape(vi, quote=False), html.escape(en, quote=False)
        s = s.replace(f'>{ev}</text>', f'>{ee}</text>').replace(f'<title>{ev}</title>', f'<title>{ee}</title>')
        s = s.replace(f'aria-label="{html.escape(vi)}"', f'aria-label="{html.escape(en)}"')
    s = s.replace('<svg ', '<svg xml:lang="en" ', 1)
    open(os.path.join(FIG_OUT, fn), 'w', encoding='utf-8').write(s)

for _fn, _m in FIG_TEXT.items():
    _fig_text(_fn, _m)

FIGS_EN = {
 'KHOA': [('khoa-1.svg', 'The Foundation Hand', 'Five fingers, five habits. Children look at their hand and remember.'),
          ('khoa-2.svg', 'Hands-on science cycle', 'Every science session: look, guess, try, then tell what happened.'),
          ('khoa-3.svg', 'A 30-minute session', 'Connect 3′, breathe 1′, activity 15′, retell 5′, use it in daily life 5′.')],
 'T1': [('t1-1.svg', 'Morning chart', 'The child draws 4–5 morning jobs and circles one to do alone.'),
        ('t1-2.svg', 'Robot game', 'The parent plays a robot; the child gives step-by-step orders.'),
        ('t1-3.svg', 'Toys back in the basket', 'The toddler puts big toys in the basket while you sing.')],
 'K1': [('k1-1.svg', 'Float-or-sink tub', 'Drop each object into a shallow tub. An adult always sits close.'),
        ('k1-2.svg', 'Empty bottle and full bottle', 'Surprise test: the empty bottle floats high, the full one sits much lower.'),
        ('k1-3.svg', 'Record sheet', 'Write F (float) or S (sink) before dropping. A wrong guess gets a question mark.')],
 'G1': [('g1-1.svg', 'Ti the Dinosaur breaks a flower pot', 'Ti breaks Grandma’s flower pot and thinks about running away.'),
        ('g1-2.svg', 'Ti tells Grandma the truth', 'Grandma hugs Ti and thanks Ti for telling the truth.'),
        ('g1-3.svg', 'Stop – Breathe – Tell', 'Three steps after a mistake: stop, take one breath, tell the truth.')],
 'T3': [('t3-1.svg', 'Sock toss', 'Round 1 eyes closed, round 2 look at the basket first. Which round scores more?'),
        ('t3-2.svg', 'Tomorrow’s goal chart', 'The child draws a goal and 2 steps to reach it, then marks it the next evening.'),
        ('t3-3.svg', 'Two pictures for the toddler', 'The toddler picks 1 of 2 pictures and does that job straight away.')],
 'K3': [('k3-1.svg', 'Two test cups on day 0', 'Two identical cups with only one difference: water or no water.'),
        ('k3-2.svg', 'Counting the beans', 'Dry beans are small objects: an adult holds the bag and counts before and after.'),
        ('k3-3.svg', 'Sprout diary', 'The child draws one picture a day to see how the beans change.')],
 'G3': [('g3-1.svg', 'Muop the Cat lines up the slippers', 'Muop quietly lines up Grandpa’s slippers, with no need for praise.'),
        ('g3-2.svg', 'Secret good-deed notebook', 'The older child writes down 3 secret good deeds for 3 days.'),
        ('g3-3.svg', 'The toddler carries a towel', 'The toddler carries something light to someone and is thanked.')],
 'T5': [('t5-1.svg', 'Big rocks first', 'Important things are like big rocks: put them in first and everything fits. Leave them to last and there is no room.'),
        ('t5-2.svg', 'Order of the day', 'Each day: main job first, housework next, then play time.'),
        ('t5-3.svg', 'First – then', 'For the toddler: one job to do, then something they like.')],
 'T7': [('t7-1.svg', 'The talking-stick circle', 'Whoever holds the stick talks; the others listen and repeat the idea before their turn.'),
        ('t7-2.svg', 'Whole-body listening', 'Five signs of someone who is listening. The child checks each one.'),
        ('t7-3.svg', 'The family sits in a circle', 'Use a wooden spoon or a big pen as the “talking stick”.')],
 'T9': [('t9-1.svg', 'What plants need – what I need', 'Plants need water, sunlight and good soil. Children need food, movement and enough sleep.'),
        ('t9-2.svg', 'Bedtime routine', 'The same four steps every night help children fall asleep on time.'),
        ('t9-3.svg', 'Recommended sleep by age', 'Recommended hours of sleep per 24 hours, from the American Academy of Sleep Medicine (AASM).')],
}
def figure_block_en(code):
    items = ''.join(f'<figure><img src="/assets/minh-hoa/en/{fn}" alt="{html.escape(alt)}" width="320" height="200" loading="lazy">'
                    f'<figcaption>{cap}</figcaption></figure>' for fn, alt, cap in FIGS_EN.get(code, []))
    return f'<div class="figs">{items}</div>' if items else ''

VI_ONLY = ' <span class="vi-only">(Vietnamese)</span>'

# ======================= Trang chủ (giao diện "Nền", cùng khung với trang chủ tiếng Việt) =======================
from nen_home import ban_tay, bia
U28E, U28V = '/en/courses/family-2-8/', '/khoa-hoc/gia-dinh-2-8/'
NGON_EN = [  # cùng thứ tự với NGON trong pages.py; cả 5 ngón đã có bài tiếng Anh (10/12/2026)
 ('Thumb', 'I can do it myself', 'Week 1. Your child does one chosen job alone.', U28E + 'week-1/t1-i-can-do-it-myself/'),
 ('Index finger', 'See the goal, then go', 'Week 3. Your child sets one small goal and checks it.', U28E + 'week-3/t3-look-at-the-goal-then-go/'),
 ('Middle finger', 'Important things first', 'Week 5. Big rocks into the box first, paper scraps after.', U28E + 'week-5/t5-important-things-first/'),
 ('Ring finger', 'Listen, understand, have fun together', 'Week 7. Listen to the end, repeat the other person’s idea, then give yours.', U28E + 'week-7/t7-the-talking-stick/'),
 ('Little finger', 'Look after my plant', 'Week 9. Sleep, food, movement, calm: look after your body like a plant.', U28E + 'week-9/t9-look-after-my-plant/'),
]
tay_en = ban_tay(NGON_EN, 'The Foundation Hand: tap each finger to see a habit', 'Five fingers, five habits',
                 'The Foundation Hand of the Family 2–8 course. Tap each finger.', 'See the lesson')

KHOA_EN = [  # tên, số tuần, mô tả, nhóm tuổi, màu, hình, link EN (None = chỉ có tiếng Việt), link VI
 ('Family 2–8: The Foundation Hand', 12, 'Three sessions a week, 30 minutes each. Self-reliant habits, hands-on science and kind values with things you already have at home. No screens for the child.', '2-8', 'sun', 'tay', U28E, U28V),
 ('Family 0–2: Serve and return', 8, 'Five minutes a day: answer your baby’s “serve”, read early, move together, sleep safely.', '0-2', 'coral', 'cham', None, '/khoa-hoc/gia-dinh-0-2/'),
 ('Families with children 10–14', 7, 'One-to-one time, listening so your child wants to talk, phones and social media, peer pressure.', '10-14', 'plum', 'song', None, '/khoa-hoc/gia-dinh-10-14/'),
 ('Our family values', 4, 'Choose 3–5 values, turn them into actions, set house rules and hold a 15-minute family meeting each week.', 'ca-nha', 'coral', 'tim', None, '/khoa-hoc/gia-tri-nha-minh/'),
 ('Our family money', 6, 'Track income and spending, build an emergency fund, avoid loan sharks. Children learn needs and wants and the three-jar system.', 'ca-nha 2-8', 'teal', 'xu', None, '/khoa-hoc/tien-nha-minh/'),
 ('Sharing housework fairly', 4, 'See every household task, including the thinking part, share it fairly and teach children jobs that fit their age.', 'ca-nha 2-8', 'sun', 'soc', None, '/khoa-hoc/viec-nha-chia-deu/'),
 ('Parents as one team', 6, 'One team when raising children: start gently when you disagree, pause when angry, keep children out of it.', 'ca-nha', 'plum', 'tim', None, '/khoa-hoc/vo-chong-dong-long/'),
 ('A tidy, safe home', 4, 'Room-by-room safety check, fire safety and e-bike charging, a maintenance calendar, first aid for burns.', 'ca-nha 0-2 2-8', 'grass', 'soc', None, '/khoa-hoc/nha-gon-nha-an-toan/'),
 ('Family and community', 4, 'Grandparents and family stories, a network of help, a family screen plan, good deeds as a family.', 'ca-nha', 'teal', 'cham', None, '/khoa-hoc/gia-dinh-va-cong-dong/'),
]
def _khoa_en(n, w, d, t, m, h, le, lv):
    href, extra = (le, '') if le else (lv, ' hreflang="vi"')
    tag = f'Trial version · {w} weeks' + (' · Some lessons in English' if le else ' · Vietnamese only')
    return (f'<a class="khoa" href="{href}"{extra} data-tuoi="{t}"><span class="bia">{bia(h, m)}</span><span class="noi"><h3>{html.escape(n)}</h3><p>{html.escape(d)}</p>'
            f'<span class="chan"><span class="tag">{tag}</span></span></span></a>')
khoa_en = ''.join(_khoa_en(*k) for k in KHOA_EN)

page('/en/', 'Day Nen Tang – foundations for life, free self-study – daynentang.com',
 'Free, evidence-based courses that help families and individuals learn four foundations: skills, character, mind and body.',
 f"""
<section class="hero-nen band"><div class="rong">
  <div>
    <h1>Foundations for life, starting at home</h1>
    <p class="lead">daynentang.com helps every family and every person learn four foundations for free: skills, character, mind and body.
    Each lesson is based on evidence and can be used right away, even with no money and no teacher.</p>
    <div class="cta">
      <a class="btn primary" href="/en/family/">I am a parent</a>
      <a class="btn" href="/en/personal/">I study on my own</a>
      <a class="btn warm" href="/en/get-help/">I need help now</a>
    </div>
  </div>
  {tay_en}
</div></section>

<section class="band"><div class="rong">
  <div class="box">
    <h3>About the English pages</h3>
    <p>The site is written in Vietnamese for Vietnamese families. We are translating it step by step.
    In English so far: <a href="/en/courses/family-2-8/">Family 2–8</a>, weeks 1 and 3, and the habits lessons of weeks 5, 7 and 9 (the five fingers of the Foundation Hand).
    Pages marked <span class="vi-only">(Vietnamese)</span> or “Vietnamese only” are not translated yet; your browser’s Translate option can help with those.</p>
  </div>
  <h2>Every course makes two promises</h2>
  <div class="hua">
    <div class="card"><svg viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="32" fill="#fde3e9" stroke="#1f2a48" stroke-width="3"/><path d="M38 14 24 40h12l-4 18 16-28H36z" fill="#e8506e" stroke="#1f2a48" stroke-width="3" stroke-linejoin="round"/></svg>
      <div><h3>Help now</h3><p>A real result you can see within 1–2 weeks.</p></div></div>
    <div class="card"><svg viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="32" fill="#d3f2ec" stroke="#1f2a48" stroke-width="3"/><path d="M36 58V30M36 38c-10 0-14-8-14-14 8 0 14 4 14 14zM36 32c0-10 6-16 16-16 0 8-6 16-16 16z" fill="#12a08a" stroke="#1f2a48" stroke-width="3" stroke-linejoin="round"/></svg>
      <div><h3>Build for the long term</h3><p>One way of thinking and one skill you can use for years.</p></div></div>
  </div>
</div></section>

<section class="band dai-khoa" id="courses"><div class="rong">
  <h2>Courses open for families</h2>
  <div class="loc" role="group" aria-label="Filter by your child’s age" id="locKhoa" hidden>
    <span class="small muted">Your child:</span>
    <button type="button" aria-pressed="true" data-loc="tat">All</button><button type="button" aria-pressed="false" data-loc="0-2">0–2 years</button>
    <button type="button" aria-pressed="false" data-loc="2-8">2–8 years</button><button type="button" aria-pressed="false" data-loc="10-14">10–14 years</button><button type="button" aria-pressed="false" data-loc="ca-nha">Whole family</button>
  </div>
  <div class="luoi" id="luoiKhoa">{khoa_en}</div>
</div></section>

<section class="band"><div class="rong">
  <h2>Four pillars</h2>
  <div class="tru">
    <div class="card mau-T"><div class="dau-tru"><svg viewBox="0 0 24 24"><path d="M4 20h16M7 16l3-8 4 5 3-9"/></svg></div><h3>Skills</h3><p>Looking after yourself, planning, putting first things first, managing money and housework.</p></div>
    <div class="card mau-G"><div class="dau-tru"><svg viewBox="0 0 24 24"><path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.5-7 10-7 10z"/></svg></div><h3>Character</h3><p>Honesty, gratitude, kindness, responsibility, a good work ethic.</p></div>
    <div class="card mau-K"><div class="dau-tru"><svg viewBox="0 0 24 24"><path d="M3 12h4l2-5 4 10 2-5h6"/></svg></div><h3>Mind</h3><p>Naming feelings, short breathing, staying calm when angry, knowing when to ask for help.</p></div>
    <div class="card mau-X"><div class="dau-tru"><svg viewBox="0 0 24 24"><circle cx="12" cy="5" r="2"/><path d="M12 7v6M8 21l4-8 4 8M7 10h10"/></svg></div><h3>Body</h3><p>Sleep, movement, family meals, safety at home.</p></div>
  </div>
  <div class="box">
    <h3>How we work</h3>
    <p>Every lesson lists its sources and a label for how certain each claim is. We borrow only ideas from copyrighted programmes and rewrite everything.
    Lessons are tried first in the author’s own family. <a href="/en/about/">Read our principles</a>.</p>
  </div>
</div></section>
""", current='/en/', lang='en', full=True, scripts=('/assets/trang-chu.js',))

# ======================= Gia đình =======================
FAM = [
 ('Family 2–8: The Foundation Hand', 'Self-reliant habits, hands-on science and kind values through 30 minutes of play.', '24 weeks', '/en/courses/family-2-8/', '/khoa-hoc/gia-dinh-2-8/', 'Some lessons in English'),
 ('Our family values', 'Agree on 3–5 family values and house rules; a 15-minute family meeting each week.', '4 weeks', None, '/khoa-hoc/gia-tri-nha-minh/', ''),
 ('Our family money', 'A monthly budget, an emergency fund, teaching children to earn, save and spend.', '6 weeks', None, '/khoa-hoc/tien-nha-minh/', ''),
 ('Sharing housework fairly', 'Divide housework fairly; age-appropriate chore charts for children.', '4 weeks', None, '/khoa-hoc/viec-nha-chia-deu/', ''),
 ('Family 0–2: Serve and return', 'Five minutes of “serve and return” play a day to build attachment and language.', '8 weeks', None, '/khoa-hoc/gia-dinh-0-2/', ''),
 ('Families with children 10–14', 'Supporting early adolescence: talking, boundaries, independence.', '7 weeks', None, '/khoa-hoc/gia-dinh-10-14/', ''),
 ('Parents as one team', 'One team when raising children; talking through disagreements.', '6 weeks', None, '/khoa-hoc/vo-chong-dong-long/', ''),
 ('A tidy, safe home', 'Home safety check, weekly menu, maintenance calendar.', '4 weeks', None, '/khoa-hoc/nha-gon-nha-an-toan/', ''),
 ('Family and community', 'Grandparents, relatives, neighbours, a family screen plan.', '4 weeks', None, '/khoa-hoc/gia-dinh-va-cong-dong/', ''),
]
cards = ''
for name, desc, dur, en_href, vi_href, tag in FAM:
    if en_href:
        cards += f'<a class="card" href="{en_href}"><span class="tag">{tag}</span><h3>{name}</h3><p>{desc}</p><p class="small muted">{dur}</p></a>'
    else:
        cards += (f'<a class="card" href="{vi_href}" hreflang="vi"><span class="tag soon">Vietnamese only</span><h3>{name}</h3>'
                  f'<p>{desc}</p><p class="small muted">{dur}</p></a>')
page('/en/family/', 'Family', 'Free courses for parents: raising children, family values, money, housework, home and relationships.',
f'''
<p class="eyebrow">Main focus</p>
<h1>Family</h1>
<p class="lead">These courses give parents a mindset, skills and tools to build a family with clear values, hard work, integrity and kindness.
With young children, the parent guides and learns alongside the child.</p>
<div class="grid">{cards}</div>
<p class="small muted">All courses are free. Courses marked “Vietnamese only” open the Vietnamese page; your browser can translate it.
Every course is still a trial version that we revise after real families use it.</p>
''', current='/en/family/', lang='en')


# ======================= Cá nhân =======================
PERS = [
 ('Growing up safe', 'Ages 10–14, with an adult alongside', '/khoa-hoc/lon-len-an-toan/'),
 ('Knowing myself', 'Ages 13–17, self-study', '/khoa-hoc/hieu-minh/'),
 ('Self-study, self-management', 'Final-year secondary and university students', '/khoa-hoc/tu-hoc-tu-quan/'),
 ('Solid in my trade', 'Vocational learners aged 15–24', '/khoa-hoc/vung-nghe/'),
 ('15 minutes a day', 'Factory and shift workers', '/khoa-hoc/15-phut-moi-ngay/'),
 ('Confident and safe', 'Girls and women', '/khoa-hoc/tu-tin-an-toan/'),
 ('Independent, step by step', 'People with disabilities and their families', None),
 ('Basic care for the mind', 'People facing emotional difficulties', None),
 ('Safe movement', 'People with low strength or mobility', None),
 ('Foundations without electricity', 'Places short of power, water or schools', None),
]
pc = ''.join(
 (f'<a class="card" href="{h}" hreflang="vi"><span class="tag soon">Vietnamese only</span><h3>{n}</h3><p class="muted">{a}</p></a>' if h
  else f'<div class="card"><span class="tag soon">In preparation</span><h3>{n}</h3><p class="muted">{a}</p></div>') for n, a, h in PERS)
page('/en/personal/', 'Personal', 'Free self-study courses by audience: young people, students, workers, people with disabilities and other groups.',
f'''
<h1>Personal</h1>
<p class="lead">Courses for people learning on their own, for different life situations. Six courses are open, in Vietnamese only for now;
your browser’s Translate option can help. Several are written for readers under 18, and a trusted adult should read alongside them.</p>
<div class="grid">{pc}</div>
<p class="small muted">All open courses are trial versions, not yet tested with learners or reviewed by specialists. Vietnamese laws and phone numbers in these courses apply in Vietnam only.</p>
<div class="box"><p>Want to go deeper on the mind (Stoicism, Buddhism, meditation, a disciplined way of life)? That will be on our sister site <strong>tamhonkhoe.com</strong> (in Vietnamese, coming soon).</p></div>
{HELP_BOX_EN}
''', current='/en/personal/', lang='en')

# ======================= Cần giúp ngay =======================
page('/en/get-help/', 'Get help now', 'Emergency and support phone numbers in Vietnam, and how to find a helpline in other countries.',
'''
<h1>Get help now</h1>
<p class="lead">If you or someone else is in danger, call now. This website does not replace a doctor, a psychologist or the authorities.</p>

<h2>In Vietnam</h2>
<div class="table-wrap"><table>
<thead><tr><th>Number</th><th>When to call</th><th>Hours</th></tr></thead>
<tbody>
<tr><td><strong>115</strong></td><td>Medical emergency</td><td>24/7</td></tr>
<tr><td><strong>111</strong></td><td>National child protection hotline: a child is abused, hurt, abandoned, or needs advice</td><td>24/7, free</td></tr>
<tr><td><strong>096 306 1414</strong></td><td>Ngày Mai hotline: people with depression or thoughts of self-harm, and their families (in Vietnamese)</td><td>13:00–20:30, Wednesday to Sunday</td></tr>
<tr><td><strong>117</strong></td><td>National domestic violence hotline: advice, support, referral to services (running since September 2026)</td><td>24/7</td></tr>
<tr><td><strong>112</strong></td><td>Search and rescue</td><td>24/7</td></tr>
<tr><td><strong>113 / 114</strong></td><td>Police / Fire</td><td>24/7</td></tr>
</tbody></table></div>
<p class="small muted">Checked on 28 October 2026 from tongdai111.vn and duongdaynongngaymai.vn. We re-check every quarter. If a number does not answer, call 115 or go to the nearest health facility.
Most lines answer in Vietnamese.</p>

<h2>Outside Vietnam</h2>
<ul>
<li>Call your local emergency number straight away if someone is in danger.</li>
<li><a href="https://findahelpline.com/">Find A Helpline</a> lists free, confidential crisis lines in many countries (run by ThroughLine).</li>
</ul>

<h2>While you wait</h2>
<ul>
<li>Stay with the person in danger, if you are safe.</li>
<li>Move dangerous things away: knives, medicines, cords.</li>
<li>Speak slowly and listen more. You don’t need the right words; just be there.</li>
</ul>
''', current=None, lang='en')

# ======================= Giới thiệu =======================
page('/en/about/', 'About', 'Mission, principles, privacy policy and licence of daynentang.com.',
'''
<h1>About</h1>
<h2>Mission</h2>
<p>daynentang.com helps every family and every person learn four foundations for free: skills, character, mind and body.
Each lesson is based on evidence and can be used right away, even with no money and no teacher.</p>
<p><strong>Vision:</strong> every Vietnamese family, however poor or far away, has a set of foundations they can trust, to stand on their own feet and help others.</p>

<h2>Six principles</h2>
<ol>
<li><strong>Evidence.</strong> Every lesson lists sources and one of four labels: Verified, Inference, Expert judgement, Needs checking.</li>
<li><strong>Truly free.</strong> No fees, no ads, no selling of data.</li>
<li><strong>Privacy for children.</strong> We never publish a child’s name, photo or voice.</li>
<li><strong>Safety.</strong> Every lesson has a Safety section. Lessons about the mind always include helpline numbers.</li>
<li><strong>Accessible.</strong> Printable, clear text, works on weak phones and slow connections.</li>
<li><strong>Integrity.</strong> No exaggerated claims, no use of other people’s brands, mistakes corrected in public.</li>
</ol>

<h2>Who writes the lessons?</h2>
<p>The author is a father who works in auditing and training. Lessons are written with an AI assistant, sources are checked, and then the lessons are tried with his own family before publishing.
Results from one family are not scientific evidence; each course says so.</p>

<h2>About the translation</h2>
<p>The site is written in Vietnamese. English pages are translated with an AI assistant and reviewed by the author.
Some examples are adapted for families outside Vietnam. If the English and Vietnamese pages differ, the Vietnamese page is the reference.
If you see a translation error, please tell us through the <a href="/chia-se/" hreflang="vi">sharing page</a> (in Vietnamese; adults 18+).</p>

<h2 id="privacy">Privacy</h2>
<ul>
<li>The site uses no cookies, no tracking tools and no ads.</li>
<li>The site loads no fonts or code from other websites.</li>
<li>Tools on the site (if any) save data only on your device and send nothing anywhere.</li>
<li>When you choose a language (Tiếng Việt or English), your browser remembers that choice on your device. The site does not send it anywhere.</li>
<li>If your browser is not set to Vietnamese, the site asks Cloudflare one question: is this visit from Vietnam? The answer is only “yes” or “no”, used once to decide whether to suggest English. Nothing is stored.</li>
<li>Our hosting provider (Cloudflare) may keep basic technical logs to run the service and block attacks.</li>
</ul>
<p>The sharing page stores only what you write and choose to show; it never stores IP addresses, emails or phone numbers.
Full details are on the <a href="/gioi-thieu/#chia-se" hreflang="vi">Vietnamese privacy section</a>.</p>

<h2 id="licence">Licence</h2>
<p>Our own content is shared under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>:
you may print, share and adapt it for non-commercial use, credit daynentang.com and keep the same licence.
Materials from other organisations belong to them; we only link to them.</p>

<h2>Change log (English pages)</h2>
<ul>
<li>10 December 2026 (later): Week 3 is now fully in English: K3 Bean seeds sprouting and G3 Secret good deeds.</li>
<li>10 December 2026: Four more English lessons: T3, T5, T7 and T9 of Family 2–8, so every finger of the Foundation Hand now opens an English lesson.</li>
<li>3 November 2026: First English pages: home, Family, Personal, About, Get help now, Evidence, and Week 1 of Family 2–8. The full change log is on the <a href="/gioi-thieu/" hreflang="vi">Vietnamese About page</a>.</li>
</ul>
''', current='/en/about/', lang='en')

# ======================= Bằng chứng =======================
EV_EN = [
 ('Parenting for Lifelong Health – young children: randomised trial with 296 caregivers in South Africa; observed positive parenting +39% after 4–5 months, +24% after 17 months', 'Verified', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7155004/', 'Ward et al. 2019'),
 ('PLH materials on the WHO website use the CC BY-NC-ND 4.0 licence (no derivatives), so we only link to them', 'Verified', 'https://www.who.int/teams/social-determinants-of-health/parenting-for-lifelong-health', 'WHO'),
 ('Social and emotional learning: meta-analysis of 424 studies in 53 countries, mostly in schools', 'Verified', 'https://eric.ed.gov/?id=EJ1394000', 'Cipriano et al. 2023'),
 ('Stories that praise a character for telling the truth made children aged 3–7 confess more; stories that threaten punishment did not work better', 'Verified', 'https://pubmed.ncbi.nlm.nih.gov/24928424/', 'Lee et al. 2014'),
 ('“Growth mindset” interventions have very small effects (d ≈ 0.02–0.05)', 'Verified', 'https://artscimedia.case.edu/wp-content/uploads/sites/141/2020/06/26110416/Macnamara-Burgoyne-2023.pdf', 'Macnamara & Burgoyne 2023'),
 ('Whole-school mindfulness (MYRIAD, 8,376 students) did not beat the comparison group after one year', 'Verified', 'https://www.kcl.ac.uk/news/schools-based-mindfulness-programme-improves-school-culture-and-reduces-teacher-burnout', 'Kuyken et al. 2022'),
 ('Age-based activities to build executive function skills', 'Verified', 'https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/', 'Harvard Center on the Developing Child'),
 ('Reach Up materials use the CC BY-NC-SA 4.0 licence', 'Verified', 'https://reachupandlearn.com/resources/', 'Reach Up'),
 ('Young children can drown in a few inches of water at home; keep them within arm’s reach', 'Verified', 'https://www.cpsc.gov/Newsroom/News-Releases/2012/In-Home-Danger-CPSC-Warns-of-Children-Drowning-in-Bathtubs-Bath-Seats-and-Buckets-More-than-400-deaths-estimated-over-a-five-year-period/', 'CPSC'),
 ('Morning chart and “Robot” game in Week 1 were designed by daynentang.com; no study of their own', 'Expert judgement', '', ''),
 ('Toilet-paper-tube test is a quick home check for small parts; it does not replace toy safety standards', 'Expert judgement', '', ''),
 ('Vietnam child protection hotline 111: free, 24/7', 'Verified', 'https://tongdai111.vn/', 'tongdai111.vn'),
 ('Ngày Mai hotline 096 306 1414: 13:00–20:30, Wednesday to Sunday', 'Verified', 'https://duongdaynongngaymai.vn/', 'duongdaynongngaymai.vn'),
]
def _src(u, s): return f'<a href="{u}">{s}</a>' if u else (s or 'Design or judgement of daynentang.com')
erows = ''.join(f'<tr><td>{c}</td><td><span class="label">[{l}]</span></td><td>{_src(u, s)}</td></tr>' for c, l, u, s in EV_EN)
page('/en/evidence/', 'Evidence and sources', 'Fact-check table: claims on daynentang.com, certainty labels and original sources.',
f'''
<h1>Evidence and sources</h1>
<p class="lead">Every important claim on the site carries one of four labels.</p>
<ul>
<li><strong>[Verified]</strong> – we have read the source; it is named next to the claim.</li>
<li><strong>[Inference]</strong> – drawn from a source, but the source does not say it directly.</li>
<li><strong>[Expert judgement]</strong> – the author’s view; no study of its own yet.</li>
<li><strong>[Needs checking]</strong> – no reliable source found yet.</li>
</ul>
<p>Correlation is never written as cause. This table covers the general claims and the English lessons.
The <a href="/bang-chung/" hreflang="vi">full table in Vietnamese</a> covers every course.</p>
<div class="table-wrap"><table>
<thead><tr><th>Claim</th><th>Label</th><th>Source</th></tr></thead>
<tbody>{erows}</tbody></table></div>
<p class="small muted">Checked 28 October 2026. Found an error? We correct it publicly in the change log on the About page.</p>
''', current='/en/evidence/', lang='en')

# ======================= Trang khóa G3 =======================
CB = '/en/courses/family-2-8/'
W1 = CB + 'week-1/'
T1, K1, G1 = W1 + 't1-i-can-do-it-myself/', W1 + 'k1-float-or-sink/', W1 + 'g1-honest-and-light/'
VB = '/khoa-hoc/gia-dinh-2-8/'
WEEKS_EN = [
 ('1', f'<a href="{T1}">I can do it myself</a>', f'<a href="{K1}">Float or sink?</a>', f'<a href="{G1}">Honest and light</a>', 'Older child: does the chosen job alone ≥4 of 7 days. Toddler: puts away 3 toys when reminded'),
 ('2', 'Try – fail – try again', 'Water: pour, measure, soak', 'Three thank-yous', 'Older: says “I’ll try another way”. Toddler: pours water from a small jug'),
 ('3', f'<a href="{CB}week-3/t3-look-at-the-goal-then-go/">Look at the goal, then go</a>', f'<a href="{CB}week-3/k3-bean-seeds-sprouting/">Bean seeds sprouting</a>', f'<a href="{CB}week-3/g3-secret-good-deeds/">Secret good deeds</a>', 'Older: sets 1 goal and checks it. Toddler: picks 1 of 2 job pictures'),
 ('4', 'Before – During – After', 'How tall is the sprout?', 'Stop – Breathe – Talk', 'Older: draws a 3-step plan. Toddler: points to 2 feeling faces'),
 ('5', f'<a href="{CB}week-5/t5-important-things-first/">Important things first</a>', 'Light and shadow', 'My own housework', 'Older: main job first ≥4 of 7 days. Toddler: tidies up with a song'),
 ('6', 'Red light – green light', 'Slopes and force', 'Owning and fixing mistakes', 'Older: stops on signal ≥8/10. Toddler: ≥5/10'),
 ('7', f'<a href="{CB}week-7/t7-the-talking-stick/">The talking stick</a>', 'Mystery bag', 'Feelings detective', 'Older: repeats what someone said. Toddler: waits for a turn once'),
 ('8', 'Big sibling teaches', 'Weather around the house', 'Thanking workers', 'Older: teaches the sibling 1 task. Toddler: follows 1 step'),
 ('9', f'<a href="{CB}week-9/t9-look-after-my-plant/">Look after my plant: sleep, food, movement</a>', 'Dinosaurs and fossils', 'Walk slowly, eat slowly', 'Regular bedtime ≥5 of 7 days (both children)'),
 ('10', 'A calm-down corner', 'Design a boat that carries the most', 'Keeping small promises', 'Older: uses the calm corner once. Toddler: accepts a hug or breathing together'),
 ('11', 'The whole hand: a family vegetable pot', 'I ask – I test', 'Being kind to yourself', 'Older: asks a question and predicts. Toddler: names 3 plant parts'),
 ('12', 'Foundation Hand celebration', 'Family science fair', 'Review values, draw a wish', 'End-of-course review'),
]
rows = ''.join(f'<tr><td>{w}</td><td>{t}</td><td>{k}</td><td>{g}</td><td>{m}</td></tr>' for w, t, k, g, m in WEEKS_EN)

page(CB, 'Family 2–8: The Foundation Hand',
 'A free 12-week course for parents: teach children aged 2–8 self-reliant habits, hands-on science and kind values with things already at home.',
f'''
<p class="eyebrow">Family · Course G3 · Trial version</p>
<h1>Family 2–8: The Foundation Hand</h1>
<p class="lead">Parents, even one parent alone, build three foundations through 30 minutes of purposeful play:
self-reliant habits, a curious, testing mind, and kind values. And there is less shouting at home.</p>

<div class="table-wrap"><table>
<tbody>
<tr><th>For</th><td>Parents, grandparents and carers of children aged 2–8</td></tr>
<tr><th>Length</th><td>12 core weeks + 12 extension weeks, each with 3 sessions × 30 minutes. About 30 minutes of preparation per week</td></tr>
<tr><th>You need</th><td>Things already at home, paper, chunky crayons. Children need no screens</td></tr>
<tr><th>Status</th><td>All 24 weeks written in Vietnamese (weeks 13–24 added December 2026, Vietnamese only). Week 1 is translated and was tried in one family. All of week 3 and the habits lessons of weeks 5, 7 and 9 are translated but not yet tried</td></tr>
</tbody></table></div>

<div class="two">
  <div class="card"><h3>Help now (1–2 weeks)</h3>
    <ul><li>A fun play time with your child every day.</li><li>Your child does at least one small job alone.</li><li>You have ready-made phrases to use instead of shouting.</li></ul></div>
  <div class="card"><h3>Build for the long term</h3>
    <ul><li>Executive function: attention, working memory, self-control.</li><li>The habit of asking, guessing and checking.</li><li>Honesty, gratitude, kindness, responsibility.</li></ul></div>
</div>

<h2>The Foundation Hand</h2>
<p>Five fingers are five habits. Children look at their own hand and remember.</p>
{figure_block_en('KHOA')}
<div class="table-wrap"><table>
<thead><tr><th>Finger</th><th>Habit</th></tr></thead>
<tbody>
<tr><td>Thumb</td><td>I can do it myself</td></tr>
<tr><td>Index finger</td><td>Look at the goal, then go</td></tr>
<tr><td>Middle finger</td><td>Important things first</td></tr>
<tr><td>Ring finger</td><td>Listen – understand – have fun together</td></tr>
<tr><td>Little finger</td><td>Grow well: sleep, food, movement, calm</td></tr>
</tbody></table></div>

<h2>The 12 weeks</h2>
<p>Three sessions each week: <strong>T</strong> Habits, <strong>K</strong> Hands-on science (Look → Guess → Try → Tell), <strong>G</strong> Values and mindfulness.
Linked lessons are in English: all of weeks 1 and 3, and the habits (T) lessons of weeks 5, 7 and 9. For the others, open the <a href="{VB}" hreflang="vi">Vietnamese course page</a>; your browser can translate it.</p>
<div class="table-wrap"><table>
<thead><tr><th>Week</th><th>T – Habits</th><th>K – Science</th><th>G – Values</th><th>Measurable goal</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>Weeks 13–16, “The hand goes further”, are an optional extension in Vietnamese only: packing your own bag, how long a minute is, needs and wants, sorting household waste, sound, dissolving, air and fair tests. See the <a href="{VB}" hreflang="vi">Vietnamese course page</a>.</p>
<p class="small muted">“Older child” = about 7 years old; “toddler” = about 2 years old. Adjust to your own children’s ages.</p>

<h2>One 30-minute session</h2>
<ol>
<li><strong>Connect</strong> (0–3′): say hello, sit close. The toddler sits on your lap.</li>
<li><strong>Breathe for 1 minute</strong> (3–5′): “smell the flower – blow out the candle”.</li>
<li><strong>Main activity</strong> (5–20′): two levels, for the older child and the toddler.</li>
<li><strong>Child retells</strong> (20–25′): the toddler points, names or copies.</li>
<li><strong>Take it into daily life</strong> (25–30′): pick one thing to do this week, add a sticker.</li>
</ol>
<p>A 2-year-old joins for 10–15 minutes, then plays alongside. Don’t make them sit for the full 30 minutes.</p>

<h2>Track progress</h2>
<p>Score the <a href="/cong-cu/bang-quan-sat/" hreflang="vi">observation chart</a> <span class="vi-only">(Vietnamese)</span> at weeks 0, 6 and 12: 0 = not yet, 1 = with a reminder, 2 = on their own.
Also count, over 3 days, how often you give specific praise and how often you shout. This is self-tracking, not a test.</p>

<h2>Where the method comes from</h2>
<div class="table-wrap"><table>
<thead><tr><th>Source</th><th>Idea we borrow</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td><a href="https://www.who.int/teams/social-determinants-of-health/parenting-for-lifelong-health">Parenting for Lifelong Health</a> (WHO/UNICEF)</td><td>One-to-one play, specific praise, clear instructions, non-violent consequences</td><td>{V} Randomised trial in South Africa (296 caregivers): observed positive parenting +39% after 4–5 months (Ward et al. 2019)</td></tr>
<tr><td><a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Executive function activities guide</a> (Harvard)</td><td>Games by age, 18–36 months and 5–7 years</td><td>{V} Expert guidance, not a randomised trial</td></tr>
<tr><td><a href="https://casel.org/what-is-sel/">CASEL</a></td><td>Naming goals after five social-emotional competencies</td><td>{V} Meta-analysis of 424 studies (Cipriano et al. 2023), mostly in schools</td></tr>
<tr><td><a href="https://reachupandlearn.com/resources/">Reach Up</a></td><td>Play with home-made toys for young children</td><td>{V} Long-term follow-up in Jamaica (Gertler et al.)</td></tr>
<tr><td>Lee, Talwar et al. 2014, <em>Psychological Science</em></td><td>Stories that praise honesty</td><td>{V} 268 children aged 3–7; short-term effect</td></tr>
</tbody></table></div>
<div class="box warn">
  <h3>Limits, honestly</h3>
  <p>{I} Most of these programmes were tested in groups with a facilitator. Self-study at home has not been shown to work as well.
  This course is being tried in one family, with no comparison group. We make no promises about grades or IQ.</p>
</div>

<h2>Watch before you teach</h2>
<ul>
<li><a href="https://developingchild.harvard.edu/resources/videos/how-to-5-steps-for-brain-building-serve-and-return/">5 Steps for Brain-Building Serve and Return – Harvard Center on the Developing Child</a> (video)</li>
<li><a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Executive function activities guide – Harvard</a> (PDF)</li>
<li><a href="https://reachupandlearn.com/resources/">Reach Up – resources and videos</a></li>
</ul>

<h2>Safety for every session</h2>
<ul>
<li>Under 3s: keep small objects out of reach. Home tip: anything that fits through a toilet-paper tube is too small.</li>
<li>No button batteries, small magnets, plastic bags or sharp knives and scissors near the toddler.</li>
<li>Water play: an adult always within arm’s reach; empty the water right after.</li>
</ul>
{HELP_BOX_EN}
''', current='/en/family/', lang='en')

# ======================= Bài học =======================
JOURNAL_EN = '''<div class="table-wrap journal"><table><tbody>
<tr><th class="w38">What my child could do</th><td></td></tr>
<tr><th>What my child enjoyed</th><td></td></tr>
<tr><th>What to change</th><td></td></tr>
</tbody></table></div>'''

DRAFT_EN = ('<div class="box warn no-print"><p><strong>Not yet tried.</strong> This lesson follows the course plan but has not yet been tried in a family. '
            'If you try it, please tell us how it went through the <a href="/chia-se/#gui" hreflang="vi">sharing page</a> (in Vietnamese, adults 18+).</p></div>')

def sec(n, title, body):
    return f'<section class="sec"><h2><span class="n">{n}.</span>{title}</h2>{body}</section>'

def lesson(path, code, title, desc, meta, sections, prev=None, nxt=None, vi_path='', week=1, draft=False, updated='3 November 2026'):
    navl = f'<a href="{prev[0]}"{prev[2] if len(prev) > 2 else ""}>← {prev[1]}</a>' if prev else '<span></span>'
    navr = f'<a href="{nxt[0]}"{nxt[2] if len(nxt) > 2 else ""}>{nxt[1]} →</a>' if nxt else '<span></span>'
    body = f'''<div class="lesson">
<p class="eyebrow no-print"><a href="{CB}">Family 2–8</a> · Week {week} · {code}</p>
<h1>{title}</h1>
<div class="lesson-meta">{''.join(f'<span>{m}</span>' for m in meta)}</div>{DRAFT_EN if draft else ''}
{PRINT_ROW_EN}
{''.join(sections[:3])}
{figure_block_en(code)}
{''.join(sections[3:])}
<div class="box share-cta no-print"><h3>Tried this lesson?</h3><p>Tell us what was hard or what worked, through our <a href="/chia-se/?bai=g3-{code.lower()}#gui" hreflang="vi">sharing page</a> (in Vietnamese, adults 18+).</p></div>
<p class="print-only small">daynentang.com · CC BY-NC-SA 4.0 · Translated from Vietnamese · Updated {updated}</p>
<nav class="lesson-nav no-print" aria-label="Previous and next lesson">{navl}{navr}</nav>
</div>'''
    page(path, f'{code} – {title}', desc, body, current='/en/family/', lang='en')

# ---------- T1 ----------
lesson(T1, 'T1', 'I can do it myself',
 'Lesson 1 of Family 2–8: the older child does a morning job alone, the toddler puts toys away. Includes a minute-by-minute plan for one parent.',
 ['Strand A – Habits (Thumb)', 'Week 1, session 1', '20–30 minutes'],
 [
 sec(1, 'Goals', '''<ul>
<li><strong>Older child (about 7):</strong> names all 4 steps of one morning job and picks 1 job to do alone this week.</li>
<li><strong>Toddler (about 2):</strong> puts 3 toys into a basket after one reminder.</li></ul>'''),
 sec(2, 'Get ready (5 minutes)', '''<ul>
<li>1 sheet of A4 paper and chunky crayons. No pens with small caps near the toddler.</li>
<li>1 basket and a few of the toddler’s big toys.</li>
<li>Tape or a large fridge magnet to put the chart up.</li></ul>'''),
 sec(3, 'Opening (2 minutes)', '<p>Hold up your thumb and ask: “This finger helps us hold things. What did you do by yourself this morning?” Everyone gives a thumbs-up when someone names a job.</p>'),
 sec(4, 'Main activity', '''<h3>Older child (15–20 minutes)</h3><ol>
<li><strong>Warm-up: “Dad says”</strong> (3 minutes): only do the action if the sentence starts with “Dad says” (or “Mum says”). Example: “Dad says touch your nose”, then “Touch your ear” (don’t move!).</li>
<li><strong>The Robot game</strong> (5 minutes): the parent is a robot and does exactly what the child says, step by step. The child tells the robot how to put on a jacket. The robot gets it wrong on purpose when a step is missing.</li>
<li><strong>Draw a “Morning chart”</strong> (7 minutes): the child draws 4–5 boxes, one job per box: get up, brush teeth, get dressed, eat breakfast, pack the school bag.</li>
<li><strong>Choose a job</strong> (3 minutes): the child circles 1 job that a parent usually does for them. This week the child does it alone.</li>
<li>Put the chart where the child sees it every morning.</li></ol>
<h3>Toddler (5–10 minutes)</h3><ol>
<li>Put 3 big toys on the floor with the basket nearby.</li>
<li>Sing slowly: “Toys go home, go home, go home” and put 1 toy away to show how.</li>
<li>Invite the toddler to put the other 2 away. When done, everyone gives a thumbs-up.</li>
<li>If the toddler doesn’t want to, hold their hand and put 1 toy away together, then stop.</li></ol>'''),
 sec(5, 'Questions to talk about', '''<ol>
<li>When the robot got it wrong, how did you feel? Why did it go wrong?</li>
<li>Which job would you like to do alone that nobody has let you try yet?</li>
<li>If you try by yourself and it doesn’t work yet, what will you do next?</li></ol>'''),
 sec(6, 'Safety', '''<ul>
<li>Toddler: use only toys and crayons that do not fit through a toilet-paper tube. Put away pen caps and broken crayon bits.</li>
<li>Robot game: clear a wide space with no sharp table corners nearby.</li></ul>'''),
 sec(7, 'For the parent teaching alone', '''<div class="mom">
<p><em>You only need: 1 sheet of paper, chunky crayons, 1 basket. 20 minutes in total.</em></p><ol>
<li><strong>Minutes 0–2 – Opening.</strong> Thumbs up: “What did you do by yourself this morning?” Everyone gives a thumbs-up for each job.</li>
<li><strong>Minutes 2–5 – “Mum says” / “Dad says”.</strong> Play as above. The older child can give the orders for one round.</li>
<li><strong>Minutes 5–12 – Draw the chart.</strong> Skip the Robot game if you are tired. The child draws 4–5 morning jobs.</li>
<li><strong>Minutes 12–15 – Choose a job.</strong> The child circles 1 job to do alone this week. Put the chart on the fridge.</li>
<li><strong>Minutes 15–20 – Toddler tidies up.</strong> Sing “Toys go home”, put 1 toy away to show, the toddler puts away 2.</li></ol>
<p><strong>When the child manages:</strong> “You worked hard at that yourself!” Praise the effort, not “you’re so clever”.</p>
<p><strong>When it doesn’t work yet:</strong> “Not yet. Do you want to try again, or shall I show you one step?”</p>
<p><strong>When the child is tired or fussy:</strong> stop at the current step. A half-drawn chart can still go on the fridge.</p>
<p><strong>Send the other parent one line:</strong> which job the child chose to do alone.</p></div>'''),
 sec(8, 'Review', '''<ul>
<li><strong>After 1 day:</strong> next morning, point to the chart: “Which job will you do yourself today?” The child ticks it.</li>
<li><strong>After 1 week:</strong> count the days the child did the chosen job alone. Pick a second job if the child wants.</li></ul>
<div class="box"><h3>From our trial session (28 October 2026)</h3><ul>
<li>The older child (7) did 3 of 5 morning jobs alone: brushing teeth, getting dressed, eating breakfast.</li>
<li>The child chose to move “putting toys away” from “parent helps” to “I do it” next week.</li>
<li>The child loved the “Dad says” and Robot games.</li></ul>
<p class="small muted">Notes from the author’s own family, with identifying details removed. One family is not enough to judge whether the lesson works.</p></div>'''),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', f'''<ul>
<li>{V} “Simon says”-type games appear in the activity ideas for ages 5–7 from the <a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Harvard Center on the Developing Child</a>.</li>
<li>{E} The morning chart and the Robot game were designed by daynentang.com; there is no study of them.</li>
<li>{I} Praise effort rather than “clever”. “Growth mindset” interventions have only very small effects, so we pair the praise with concrete actions such as trying again or changing the approach.</li>
<li>{E} The toilet-paper-tube tip is a quick home check, not a replacement for toy safety standards.</li></ul>'''),
 ], prev=None, nxt=(K1, 'K1 – Float or sink?'))

# ---------- K1 ----------
lesson(K1, 'K1', 'Float or sink?',
 'Hands-on science: the child guesses, then tests which objects float or sink in a tub of water. Includes water safety and a plan for one parent.',
 ['Strand B – Hands-on science', 'Week 1, session 2', '25–30 minutes'],
 [
 sec(1, 'Goals', '''<ul>
<li><strong>Older child:</strong> guesses and then tests 8 objects, records the results, and can say “heavy things don’t always sink”.</li>
<li><strong>Toddler:</strong> drops objects into the water and says or points to “float” or “sink”.</li></ul>'''),
 sec(2, 'Get ready (5 minutes)', '''<ul>
<li>1 large plastic tub with water about 10–15 cm deep. Put it on an old bath towel on the floor.</li>
<li>8 big objects (all bigger than a toilet-paper tube): large metal spoon, empty plastic bottle with the cap on, full plastic bottle with the cap on, unpeeled orange, wooden toy block, plastic bowl, fist-sized stone, big Lego/Duplo brick.</li>
<li>1 sheet of paper with 3 columns: Object · My guess · Result.</li>
<li>1 plastic basket or colander to scoop things out.</li></ul>'''),
 sec(3, 'Opening (2 minutes)', '<p>Hold up the metal spoon and the empty bottle: “Which one is heavier? Which one will sink?” Let the child guess. Don’t give the answer yet.</p>'),
 sec(4, 'Main activity – Look → Guess → Try → Tell', '''<h3>Older child (20–25 minutes)</h3><ol>
<li><strong>Look:</strong> the child holds each object and says if it is heavy or light, hard or soft, hollow or solid.</li>
<li><strong>Guess:</strong> the child writes “F” (float) or “S” (sink) in the “My guess” column for all 8 objects.</li>
<li><strong>Try:</strong> the child drops each object in and records the result. A wrong guess gets a question mark, not a cross.</li>
<li><strong>Surprise comparison:</strong> put the empty bottle and the full bottle side by side. They look the same – why does the full bottle sit so much lower?</li>
<li><strong>Extra test:</strong> float the plastic bowl like a boat. The child adds Lego bricks one at a time. Count how many bricks it takes to sink the bowl.</li>
<li><strong>Tell:</strong> the child tells you the one thing that surprised them most.</li></ol>
<h3>Toddler (5–10 minutes)</h3><ol>
<li>Sit right next to the tub; the adult sits beside the toddler, hands within reach.</li>
<li>Hand over one object at a time: “Drop it!” Then say: “It floats!” or “It sinks, down to the bottom!”</li>
<li>Let the toddler scoop things out with the plastic basket.</li>
<li>Repeat the objects the toddler likes. Two-year-olds love repetition; that is how they learn.</li></ol>'''),
 sec(5, 'Questions to talk about', '''<ol>
<li>Which object did you guess wrong? What will you look at next time before you guess?</li>
<li>How are the empty bottle and the full bottle different?</li>
<li>What else at home would you like to test next time?</li></ol>'''),
 sec(6, 'Safety', '''<ul>
<li>An adult sits close, with the toddler always within arm’s reach. If the doorbell or phone rings, take the toddler with you.</li>
<li>Never let the older child watch the toddler at the tub.</li>
<li>When you finish: empty all the water straight away, turn the tub upside down and store it out of reach.</li>
<li>Wipe up spilled water at once so nobody slips.</li>
<li>Every object must be bigger than a toilet-paper tube. No marbles, bottle caps, batteries or small magnets.</li></ul>'''),
 sec(7, 'For the parent teaching alone', '''<div class="mom">
<p><em>You only need: a tub of water, an old towel, 5 objects (metal spoon, empty bottle, full bottle, orange, wooden block), paper and a pen. 20 minutes in total.</em></p>
<p><strong>Before you start:</strong> put your phone away and sit right by the tub. If you have to leave, stop the session and take the toddler with you.</p><ol>
<li><strong>Minutes 0–2 – Opening.</strong> Hold up the spoon and the empty bottle: “Which one will sink?” The child guesses; you don’t answer yet.</li>
<li><strong>Minutes 2–6 – Guess.</strong> The older child writes F or S for 5 objects. The toddler watches and holds each object.</li>
<li><strong>Minutes 6–12 – Try.</strong> The children take turns. The toddler drops, the older child records.</li>
<li><strong>Minutes 12–15 – Surprise.</strong> Float the empty and full bottles side by side. Ask: “Why are the two bottles different?”</li>
<li><strong>Minutes 15–18 – Tell.</strong> The older child shares one surprise. Photograph the record sheet for the other parent (never the children’s faces).</li>
<li><strong>Minutes 18–20 – Tidy up.</strong> Empty the water at once, turn the tub over, wipe the floor. The older child helps wipe.</li></ol>
<p><strong>If the child asks “why” and you’re not sure:</strong> “I don’t know yet either. Let’s write it down and ask later.” You don’t need the right answer straight away.</p>
<p><strong>A simple idea to share with the older child:</strong> things with a lot of air inside often float more easily. Big or heavy doesn’t always mean it sinks.</p>
<p><strong>Skip the “Extra test”</strong> (Lego in the bowl) if you are on your own. Save it for when both parents are home.</p></div>'''),
 sec(8, 'Review', '''<ul>
<li><strong>After 1 day:</strong> at bath time, hand the child one new (safe) object and ask “Float or sink?” before dropping it.</li>
<li><strong>After 1 week:</strong> look at the record sheet again. How many guesses were right? Test 3 new objects the child chooses.</li></ul>'''),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', f'''<ul>
<li>{V} Young children can drown in just a few inches of water; keep them within arm’s reach, empty water after use, and don’t let older children supervise younger ones at bath time (<a href="https://www.cpsc.gov/Newsroom/News-Releases/2012/In-Home-Danger-CPSC-Warns-of-Children-Drowning-in-Bathtubs-Bath-Seats-and-Buckets-More-than-400-deaths-estimated-over-a-five-year-period/">US Consumer Product Safety Commission</a>).</li>
<li>{E} We don’t predict the result for each object (for example, the orange). That is for the child to test.</li>
<li>{E} “Lots of air inside means it floats more easily” is a simple way of saying it for children, not a full definition of buoyancy.</li></ul>'''),
 ], prev=(T1, 'T1 – I can do it myself'), nxt=(G1, 'G1 – Honest and light'))

# ---------- G1 ----------
lesson(G1, 'G1', 'Honest and light',
 'A values lesson on honesty with the story “Ti the Dinosaur” and the Stop – Breathe – Tell skill. The story praises truth-telling and does not threaten.',
 ['Strand C – Values and mindfulness', 'Week 1, session 3', '20–30 minutes'],
 [
 sec(1, 'Goals', '''<ul>
<li><strong>Older child:</strong> retells the story of Ti the Dinosaur and practises owning up in 3 steps: stop – breathe – tell.</li>
<li><strong>Toddler:</strong> points or says “me” when asked who knocked down the block tower.</li></ul>'''),
 sec(2, 'Get ready (5 minutes)', '''<ul>
<li>The story below (printed or read from paper).</li>
<li>6–8 big wooden blocks or Duplo bricks, 1 cuddly cushion.</li>
<li>A quiet place to sit, TV off.</li></ul>'''),
 sec(3, 'Opening (2 minutes)', '<p>“Have you ever knocked something over or broken something? How did your tummy feel?” Listen to your child without comment.</p>'),
 sec(4, 'Main activity', '''<h3>Story: Ti the Dinosaur and Grandma’s flower pot</h3>
<blockquote class="story">
<p>Ti the Dinosaur loved running round and round Grandma’s garden. One day, Ti swished that big tail too hard. Grandma’s flower pot fell over and broke in two.</p>
<p>Ti stood very still. Ti’s tummy felt heavy, as if Ti had swallowed a stone. Ti thought: “Maybe I could run behind the house. Nobody would know.”</p>
<p>But Ti stopped. Ti took a big, deep breath, and let it out very slowly. Then Ti went inside and said quietly: “Grandma, my tail broke your flower pot. I’m sorry.”</p>
<p>Grandma gave Ti a hug: “Thank you for telling me the truth. A broken pot can be replaced. I’m so glad you told me.”</p>
<p>Together they moved the soil into a new pot. The flowers were still fresh. Ti’s tummy felt light again, as if Ti had just put the stone down.</p>
</blockquote>
<p class="small muted">A new story written for daynentang.com.</p>
<h3>Older child (15–20 minutes)</h3><ol>
<li><strong>Listen</strong> (4 minutes): read slowly. Pause where Ti thinks about running away and ask: “What do you think Ti will do?”</li>
<li><strong>Retell</strong> (4 minutes): the child retells the story in their own words. The cushion can be Ti.</li>
<li><strong>Practise Stop – Breathe – Tell</strong> (5 minutes): you give a situation, the child does the 3 steps. Example: “You spilled water on the table.” Child: stops, takes one breath, says “Dad, I spilled the water.”</li>
<li><strong>Swap roles</strong> (4 minutes): you “accidentally” knock something over and own up; the child plays Grandma and says: “Thank you for telling me the truth.”</li>
<li><strong>Our family rule</strong> (2 minutes): say it out loud together: “When we tell the truth, we say thank you. Then we fix it together.”</li></ol>
<h3>Toddler (5–10 minutes)</h3><ol>
<li>Build a 6-block tower together.</li>
<li>Let the toddler knock it down. Ask playfully: “Who knocked the tower down?”</li>
<li>The toddler points or says “me”. Smile: “Thank you for telling me! Let’s build it again.”</li>
<li>Repeat 3–4 times. The toddler learns “thank you for telling me” through play.</li></ol>'''),
 sec(5, 'Questions to talk about', '''<ol>
<li>When Ti thought about running away, how did Ti’s tummy feel? And after telling the truth?</li>
<li>What did Grandma do when Ti told the truth?</li>
<li>If you break something, what would you like us to say to you?</li></ol>'''),
 sec(6, 'Safety', '''<ul>
<li>Blocks must be bigger than a toilet-paper tube. Build on a rug, never taller than the toddler’s head.</li>
<li>This lesson uses no threats or punishment. If your child owns up to a real mistake during the session, say thank you first and fix it after.</li></ul>'''),
 sec(7, 'For the parent teaching alone', '''<div class="mom">
<p><em>You only need: the printed story, 6 blocks, 1 cushion. 20 minutes in total. Evening, before bedtime, works well.</em></p><ol>
<li><strong>Minutes 0–2 – Opening.</strong> Ask: “Have you ever broken something?” Just listen; don’t bring up your child’s old mistakes.</li>
<li><strong>Minutes 2–6 – Read the story.</strong> Read slowly. Where Ti thinks about running away, pause and ask: “What do you think Ti will do?”</li>
<li><strong>Minutes 6–10 – Toddler tower game.</strong> You build, the toddler knocks it down. Ask “Who knocked it down?”; the toddler points; you say thank you. The older child helps rebuild.</li>
<li><strong>Minutes 10–15 – Practise the 3 steps.</strong> Give 2 situations: “You dropped a bowl”, “You tore your sibling’s book”. The older child does: stop – breathe – tell.</li>
<li><strong>Minutes 15–18 – Swap roles.</strong> You pretend to knock something over; the older child plays Grandma and says: “Thank you for telling me the truth.”</li>
<li><strong>Minutes 18–20 – Our family rule.</strong> Everyone says: “When we tell the truth, we say thank you. Then we fix it together.”</li></ol>
<p><strong>The most important part:</strong> this week, whenever your child owns up to a real mistake, say “thank you for telling me the truth” first. Then fix it together.</p>
<p><strong>Avoid:</strong> threats like “your nose will grow if you lie” or “liars get punished”. Threatening stories don’t make children more honest (see sources).</p>
<p><strong>If the older child asks “Have you ever lied?”:</strong> answer honestly and briefly. For example: “Sometimes I was scared too. But after telling the truth, I felt lighter.”</p>
<p><strong>Send the other parent one line:</strong> which part of the story the child liked.</p></div>'''),
 sec(8, 'Review', '''<ul>
<li><strong>After 1 day:</strong> at bedtime, ask the child to retell one sentence from the Ti the Dinosaur story.</li>
<li><strong>After 1 week:</strong> ask “Was there a time this week you told the truth even though you were a bit scared?” If yes, thank them again.</li></ul>'''),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', f'''<ul>
<li>{V} A study of 268 children aged 3–7: only the story in which the character was praised for telling the truth increased confessions; stories threatening the consequences of lying worked no better than an unrelated story (Lee, Talwar et al., <em>Psychological Science</em>, 2014; <a href="https://www.psychologicalscience.org/news/releases/moral-tales-with-positive-outcomes-motivate-kids-to-be-honest.html">APS summary</a>).</li>
<li>{V} When the story’s ending was changed to a negative one, the effect disappeared; long-term effects have not been tested (same source).</li>
<li>{I} “Thank first, fix after” applies this finding to family life; the study did not test this exact approach.</li>
<li>{E} “Ti the Dinosaur” is a completely new story; it borrows only the idea of praising the truth-teller.</li></ul>'''),
 ], prev=(K1, 'K1 – Float or sink?'),
 nxt=('/khoa-hoc/gia-dinh-2-8/tuan-2/t2-thu-sai-thu-lai/', 'Week 2: T2 – Try, fail, try again (Vietnamese)', ' hreflang="vi"'))

# ======================= Tuần 3, 5, 7, 9 – bài T (ngón trỏ, giữa, áp út, út); dịch 10/12/2026 =======================
T3 = CB + 'week-3/t3-look-at-the-goal-then-go/'
T5 = CB + 'week-5/t5-important-things-first/'
K3 = CB + 'week-3/k3-bean-seeds-sprouting/'
G3 = CB + 'week-3/g3-secret-good-deeds/'
T7 = CB + 'week-7/t7-the-talking-stick/'
T9 = CB + 'week-9/t9-look-after-my-plant/'
UPD = '10 December 2026'
HARVARD_EN = '<a href="https://developingchild.harvard.edu/resources/handouts-tools/activities-guide-enhancing-and-practicing-executive-function-skills/">Harvard Center on the Developing Child</a>'
SMALL_EN = 'Everything within the toddler’s reach must be bigger than a toilet-paper tube.'
def vi(slug, label): return (VB + slug + '/', label + ' (Vietnamese)', ' hreflang="vi"')
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def mom_en(need, steps, notes):
    li = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in steps)
    nt = ''.join(f'<p><strong>{a}</strong> {b}</p>' for a, b in notes)
    return f'<div class="mom"><p><em>You only need: {need}</em></p><ol>{li}</ol>{nt}</div>'

# ---------- T3 ----------
lesson(T3, 'T3', 'Look at the goal, then go',
 'Habits lesson for week 3: the child looks at the goal before starting. A sock-toss game and a “tomorrow’s goal” chart.',
 ['Strand A – Habits (Index finger)', 'Week 3, session 1', '20–30 minutes'], [
 sec(1, 'Goals', ul(['<strong>Older child:</strong> sets 1 goal for tomorrow, draws 2 steps to get there, and marks it the next evening.',
   '<strong>Toddler:</strong> picks 1 of 2 job pictures (put shoes away or water the plant) and does that job.'])),
 sec(2, 'Get ready (5 minutes)', ul(['5 pairs of rolled-up socks, 1 basket.', 'Paper and chunky crayons. Two simple drawings: a pair of shoes and a plant.'])),
 sec(3, 'Opening (2 minutes)', '<p>Point your index finger at the basket: “This finger points at the goal. To hit it, we look at the goal first.”</p>'),
 sec(4, 'Main activity', '<h3>Warm-up (whole family, 5 minutes): Sock toss</h3>' + ol([
   'Everyone throws 5 times from behind a line. Round 1: eyes closed. Round 2: look at the basket, then throw.',
   'Count the hits. Ask: “Which round got more in? Why?”']) +
   '<h3>Older child (12–15 minutes): “Tomorrow’s goal” chart</h3>' + ol([
   'The child draws a target circle. Inside, they draw 1 thing they want to do tomorrow. For example: pack the school bag alone, finish 2 pages of a book.',
   'Below, the child draws 2 steps to reach the goal. For example: “Step 1: put the bag by the desk. Step 2: pack books by the timetable.”',
   'Put the chart next to the morning chart (lesson T1).',
   'Tomorrow evening, the child colours the target in if they did it. If not yet, they draw a question mark and say: “Which step will I change tomorrow?”']) +
   '<h3>Toddler (5 minutes): Pick a picture</h3>' + ol([
   'Hold up the 2 pictures, shoes and plant: “Which job do you want to do?”',
   'Whichever picture the toddler points to, do that job together straight away: put the shoes on the rack, or water the plant with a small cup.',
   'When it’s done, the toddler points to the picture again: “Done!”'])),
 sec(5, 'Questions to talk about', ol(['Was it hard to hit the basket without looking? Is it the same with other jobs?',
   'What is your goal for tomorrow? Which step is the hardest?', 'If you don’t reach the goal yet, what will you do?'])),
 sec(6, 'Safety', ul(['Throw only rolled-up socks, nothing hard.', 'Move anything breakable out of the throwing area.',
   'Water the plant with a small cup; wipe up spills at once.'])),
 sec(7, 'For the parent teaching alone', mom_en('5 pairs of socks, 1 basket, paper, crayons. 20 minutes in total.', [
   ('Minutes 0–5 – Sock toss.', 'Two rounds: eyes closed, then looking at the goal. Count the hits.'),
   ('Minutes 5–10 – Toddler picks a picture.', 'The toddler picks and does 1 job. The older child helps.'),
   ('Minutes 10–18 – Tomorrow’s goal.', 'The older child draws the goal and 2 steps. You only ask questions; don’t draw it for them.'),
   ('Minutes 18–20 – Put the chart up.', 'Put it where the child can see it.')], [
   ('Keep the goal small:', 'something the child can finish in 1 day. If they pick something too big, ask: “Which part can you do tomorrow?”'),
   ('The next evening:', 'remind the child to mark it themselves. You don’t give a score.'),
   ('Send the other parent one line:', 'the child’s goal for tomorrow.')])),
 sec(8, 'Review', ul(['<strong>After 1 day:</strong> the child colours the target or draws a question mark, then sets a new goal.',
   '<strong>After 1 week:</strong> count the targets the child coloured in. Ask: “Which step helped you most?”'])),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', ul([
   f'{V} The activities guide from the {HARVARD_EN} suggests games that help children aged 5–7 practise attention, memory and planning.',
   f'{E} The “tomorrow’s goal” chart and the sock toss were designed by daynentang.com; there is no study of them.']))
 ], prev=vi('tuan-2/g2-ba-dieu-cam-on', 'G2 – Three thank-yous'), nxt=(K3, 'K3 – Bean seeds sprouting'),
 week=3, draft=True, updated=UPD)

# ---------- T5 ----------
lesson(T5, 'T5', 'Important things first',
 'Habits lesson for week 5: important things first. The “big rocks first” game and a chart for the order of the day.',
 ['Strand A – Habits (Middle finger)', 'Week 5, session 1', '20–30 minutes'], [
 sec(1, 'Goals', ul(['<strong>Older child:</strong> puts 3 jobs of the day in the order “main job – housework – play” and does the main job first on at least 4 of 7 days.',
   '<strong>Toddler:</strong> does 1 small job on hearing “First…, then…” (for example, put the car away, then bath time).'])),
 sec(2, 'Get ready (5 minutes)', ul(['1 clear plastic box or small basket.', '4–5 big Duplo bricks (the “big rocks”) and a handful of scrunched-up paper scraps (the “pebbles”).',
   'Paper and crayons. 2 small pictures for the toddler: a school bag and a toy car.'])),
 sec(3, 'Opening (2 minutes)', '<p>Hold up your middle finger, the tallest one: “This finger reminds us: important things first.” Ask: “What was the most important job this morning?”</p>'),
 sec(4, 'Main activity', '<h3>Older child (15–20 minutes): Big rocks first</h3>' + ol([
   '<strong>Try 1:</strong> the child pours the paper scraps (“pebbles”) into the box first, then adds the big bricks (“big rocks”). Do the bricks fit?',
   '<strong>Try 2:</strong> do it again, big bricks first, then sprinkle the paper scraps into the gaps. What happens this time?',
   'Say: “The big bricks are like important jobs: homework, packing your bag. The paper scraps are like fun things: looking at pictures, playing.”',
   'The child draws tomorrow’s order chart: <em>1. Main job · 2. Housework · 3. Play</em>. Put it next to the morning chart.']) +
   '<h3>Toddler (5 minutes): First… then…</h3>' + ol(['Hold up the 2 pictures: “First put the bag away, then play with the car.”',
   'Do the first job together. When it’s done, hand over the car straight away: “Play time!”', 'Repeat during the day with 1–2 other pairs of jobs.'])),
 sec(5, 'Questions to talk about', ol(['Why did the big bricks fit the second time?', 'Which of your jobs is the “big rock” each day?',
   'If you play first and do homework after, what might happen?'])),
 sec(6, 'Safety', ul(['Paper scraps are for the older child only; put them away right after the session.', SMALL_EN])),
 sec(7, 'For the parent teaching alone', mom_en('a plastic box, 4 big bricks, paper scraps, paper and crayons. 20 minutes in total.', [
   ('Minutes 0–2 – Opening.', 'Hold up your middle finger: “Important things first.”'),
   ('Minutes 2–10 – Big rocks first.', 'The older child does it twice: paper first, then bricks first.'),
   ('Minutes 10–13 – Toddler.', '“First put the bag away, then play with the car.” Do it together.'),
   ('Minutes 13–20 – Order chart.', 'The older child draws tomorrow’s 3 jobs in order.')], [
   ('Keep your word:', 'once you say “then play”, really let the child play. Promises kept help the child trust the order.'),
   ('Send the other parent one line:', 'what the child’s “big rock” is tomorrow.')])),
 sec(8, 'Review', ul(['<strong>After 1 day:</strong> next afternoon, ask: “What is today’s big rock? Have you done it first?”',
   '<strong>After 1 week:</strong> count the days the child did the main job first. Goal: 4 of 7 days.'])),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', ul([
   f'{E} “Big rocks first” is a common metaphor for setting priorities; daynentang.com only borrows the idea and designed the activity itself.',
   f'{C} “First… then…” is based on the Premack principle from behaviour analysis (less-liked activity first, liked activity after). We have not been able to check how strong the evidence is when parents use it on their own at home.',
   f'{V} The {HARVARD_EN} suggests that children aged 5–7 practise planning and self-control through games.']))
 ], prev=vi('tuan-4/g4-dung-tho-noi', 'G4 – Stop – Breathe – Talk'), nxt=vi('tuan-5/k5-anh-sang-va-bong', 'K5 – Light and shadow'),
 week=5, draft=True, updated=UPD)

# ---------- T7 ----------
lesson(T7, 'T7', 'The talking stick',
 'Habits lesson for week 7: listening with a talking stick. Whoever holds the stick talks; the others listen and repeat the idea.',
 ['Strand A – Habits (Ring finger)', 'Week 7, session 1', '20 minutes'], [
 sec(1, 'Goals', ul(['<strong>Older child:</strong> correctly repeats what the last person said before giving their own idea, at least twice in the session.',
   '<strong>Toddler:</strong> waits for a turn with the “stick” once, then passes it on.'])),
 sec(2, 'Get ready (5 minutes)', ul(['1 “talking stick”: a wooden spoon, a big pen or a small soft toy (bigger than a toilet-paper tube).',
   'The family sits in a circle on the floor or around the table.'])),
 sec(3, 'Opening (2 minutes)', '<p>Two adults talk at the same time on purpose. Ask the child: “Could you hear anyone? Why was it hard?”</p>'),
 sec(4, 'Main activity', '<h3>Whole family (12 minutes)</h3>' + ol([
   'Rule: whoever holds the stick talks; everyone else listens with their whole body (see the picture).',
   'Round 1 topic: “My favourite food.” Everyone says 1 sentence, then passes the stick.',
   'Round 2 (older child): before talking, repeat the last person’s idea: “Mum likes sour soup. And I like…”',
   'Round 3, a harder topic: “Did anything make you sad today?” Listeners only repeat back; no advice.']) +
   '<h3>Toddler</h3><p>Sits in the circle. On their turn, the toddler holds the stick, says 1 word or points to something, then passes it on. Everyone claps when the toddler passes the stick.</p>'),
 sec(5, 'Questions to talk about', ol(['How did it feel when someone repeated your idea?', 'Which part of “whole-body listening” is hardest?',
   'When could our family use the talking stick? (at dinner, during an argument)'])),
 sec(6, 'Safety', ul(['The stick is soft or light and not pointed; it is never used for hitting.', SMALL_EN])),
 sec(7, 'For the parent teaching alone', mom_en('1 wooden spoon or soft toy. 15–20 minutes in total; you can do it at dinner.', [
   ('Minutes 0–2 – Opening.', 'You and the older child talk at the same time on purpose, then ask: “Could we hear each other?”'),
   ('Minutes 2–8 – Round 1.', 'Favourite food. The toddler joins in.'),
   ('Minutes 8–15 – Rounds 2 and 3.', 'The older child repeats the idea before talking.'),
   ('Minutes 15–17 – Close.', 'Ask: “How does it feel to be listened to all the way through?”')], [
   ('Video call with the other parent:', 'they can join a round too (they “hold the stick” when you point the phone at them).'),
   ('Send the other parent one line:', 'what the child shared in round 3.')])),
 sec(8, 'Review', ul(['<strong>After 1 day:</strong> use the talking stick at dinner for 5 minutes.',
   '<strong>After 1 week:</strong> when the two children argue, hand over the stick: “One turn each, and the other repeats back.”'])),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', ul([
   f'{V} The {HARVARD_EN} suggests turn-taking and question-and-answer games for children aged 5–7 to practise attention and self-control.',
   f'{E} The talking stick and the “repeat the idea” step were added by daynentang.com under the habit “Listen – understand – have fun together”.']))
 ], prev=vi('tuan-6/g6-nhan-loi-va-sua-loi', 'G6 – Owning and fixing mistakes'), nxt=vi('tuan-7/k7-tui-bi-an', 'K7 – Mystery bag'),
 week=7, draft=True, updated=UPD)

# ---------- T9 ----------
AASM_EN = '<a href="https://www.sciencedaily.com/releases/2016/06/160613122419.htm">AASM 2016</a>'
lesson(T9, 'T9', 'Look after my plant',
 'Habits lesson for week 9: the child learns that they need sleep, food and movement the way a plant needs water and sunlight, and sets up a bedtime routine.',
 ['Strand A – Habits (Little finger)', 'Week 9, session 1', '20–25 minutes'], [
 sec(1, 'Goals', ul(['<strong>Older child:</strong> names 3 things the body needs (sleep, food, movement) and does all 4 bedtime steps alone on at least 5 of 7 nights.',
   '<strong>Toddler:</strong> follows the picture bedtime routine with an adult and goes to bed at the same time on at least 5 of 7 nights.'])),
 sec(2, 'Get ready (5 minutes)', ul(['1 houseplant (or the bean-sprout pot from lesson K3).', 'Paper and crayons to draw 4 bedtime pictures.', 'Tape to put the pictures up by the bed.'])),
 sec(3, 'Opening (2 minutes)', '<p>Point to the plant: “If we forget to water it, what happens to the plant? And you, if you don’t get enough sleep?”</p>'),
 sec(4, 'Main activity', '<h3>Older child (15–20 minutes)</h3>' + ol([
   'Look at the chart “What plants need – what I need”. The child matches: water ↔ food and drink, sunlight ↔ movement, good soil ↔ sleep.',
   'The child tells you what they ate today, where they ran and jumped, and what time they went to sleep last night.',
   'The child draws 4 bedtime pictures: bath – brush teeth – read a story – lights off. Put them up by the bed.',
   'The family picks a fixed bedtime. Parents check the sleep-by-age chart to choose a suitable time.']) +
   '<h3>Toddler (5 minutes)</h3>' + ol(['Point to each bedtime picture together.', 'Tonight, do all 4 steps and point to the picture after each one.'])),
 sec(5, 'Questions to talk about', ol(['On a day when you slept less, how did you feel the next morning?', 'What kind of movement do you like most?',
   'Which bedtime step do you like best?'])),
 sec(6, 'Safety', ul(['No screens in the hour before bedtime, as part of your family routine.',
   'If the child snores loudly, stops breathing during sleep or has trouble sleeping for a long time, ask a paediatrician.'])),
 sec(7, 'For the parent teaching alone', mom_en('a plant, paper, crayons, tape. 20 minutes in total.', [
   ('Minutes 0–2 – Opening.', 'Ask about the plant nobody watered.'),
   ('Minutes 2–8 – The chart.', 'The older child matches what plants need with what they need.'),
   ('Minutes 8–18 – Draw the routine.', 'The older child draws 4 pictures; the toddler colours in too.'),
   ('Minutes 18–20 – Put the pictures up.', 'Put them by the bed and agree on a bedtime.')], [
   ('Keep it regular:', 'the same time every night, weekends too. A steady routine matters more than one perfect night.'),
   ('Video call with the other parent:', 'if they call, call before the “read a story” step; they can read the story over the phone.'),
   ('Send the other parent one line:', 'the bedtime the family chose.')])),
 sec(8, 'Review', ul(['<strong>Every night:</strong> the child points to the bedtime pictures.',
   '<strong>After 1 week:</strong> count the nights in bed on time. Goal: 5 of 7 nights.'])),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', ul([
   f'{V} Recommended sleep per 24 hours: ages 1–2, 11–14 hours; ages 3–5, 10–13 hours (including naps); ages 6–12, 9–12 hours ({AASM_EN}, <em>Journal of Clinical Sleep Medicine</em>).',
   f'{V} <a href="https://www.who.int/publications/i/item/9789241550536">WHO 2019</a> recommends that children under 5 are physically active throughout the day and limit long periods sitting in front of screens.',
   f'{E} The “what plants need – what I need” chart and the 4-step bedtime routine were designed by daynentang.com.']))
 ], prev=vi('tuan-8/g8-cam-on-nguoi-lao-dong', 'G8 – Thanking workers'), nxt=vi('tuan-9/k9-khung-long-va-hoa-thach', 'K9 – Dinosaurs and fossils'),
 week=9, draft=True, updated=UPD)

# ---------- K3 (dịch 10/12/2026) ----------
WARNEKEN08 = '<a href="https://scholars.duke.edu/publication/1458228">source</a>'
lesson(K3, 'K3', 'Bean seeds sprouting',
 'Science lesson for week 3: plant mung beans, guess what a seed needs to sprout, and start a sprout diary.',
 ['Strand B – Hands-on science', 'Week 3, session 2', '20–25 minutes + 2 minutes a day'], [
 sec(1, 'Goals', ul(['<strong>Older child:</strong> sets up 2 test cups (with water and without water), makes a guess and draws day 0 in the diary.',
   '<strong>Toddler:</strong> waters the bean cup with a spoon and points to the cup when asked “Where’s the plant?”.'])),
 sec(2, 'Get ready (5 minutes)', ul(['About 20 dry mung beans (an adult holds the bag).', '2 clear plastic cups, cotton wool or a folded paper towel.',
   'Tape and a pen for the labels “Water” and “No water”.', 'A sheet of paper ruled as a 7-day diary.'])),
 sec(3, 'Opening (2 minutes)', '<p>Show the child one bean: “This seed is so small. How can it become a plant? What does a seed need?” Write down the child’s ideas.</p>'),
 sec(4, 'Main activity – Look → Guess → Try → Tell', '<h3>Older child (15–20 minutes)</h3>' + ol([
   '<strong>Look:</strong> the child looks at a bean, feels the skin and draws it in the “Day 0” box.',
   '<strong>Guess:</strong> the “Water” cup and the “No water” cup: which one will sprout? The child writes down a guess.',
   '<strong>Try:</strong> line both cups with cotton wool. The child counts 8 beans into each cup. Only the cotton in the “Water” cup is made wet.',
   'Put the 2 cups side by side in a bright place out of strong sun. The two cups must be the same except for the water.',
   '<strong>Tell:</strong> the child explains to the toddler what they did. Every day the child looks and draws 1 picture.']) +
   '<h3>Toddler (5 minutes)</h3>' + ol(['An adult holds the beans; the toddler does not hold any.', 'The toddler waters the “Water” cup with a small spoon (an adult holds the cup).',
   'Every morning ask: “Where’s the plant?” The toddler points to the cup. When the sprouts come up, let the toddler touch them gently.'])),
 sec(5, 'Questions to talk about', ol(['Why must the two cups be the same except for the water?', 'How many days do you think it will take for sprouts to appear?',
   'Apart from water, what else might a seed need? What shall we test next time?'])),
 sec(6, 'Safety', ul(['<strong>Dry beans are small objects and a choking risk for children under 3.</strong> An adult holds the bag; count the beans before and after the session.',
   'The toddler only waters and watches, and never holds the beans.', 'Do not eat the beans or the sprouts from the experiment.',
   'Throw away any cup that goes mouldy and wash hands. Wash hands every time after touching the beans.'])),
 sec(7, 'For the parent teaching alone', mom_en('16 mung beans, 2 clear plastic cups, cotton wool, a pen. 20 minutes in total.', [
   ('Minutes 0–2 – Opening.', 'Ask: “What does a seed need to become a plant?” Write down the child’s ideas.'),
   ('Minutes 2–5 – Labels.', 'The older child sticks on the labels “Water” and “No water”.'),
   ('Minutes 5–12 – Planting.', 'The older child counts 8 beans per cup. You hold the bag. The toddler waters the “Water” cup with a spoon.'),
   ('Minutes 12–17 – Diary.', 'The older child draws day 0 and writes the guess.'),
   ('Minutes 17–20 – Tidy up.', 'Count the leftover beans, put the bag up high, everyone washes hands.')], [
   ('Every day (2 minutes):', 'the older child draws 1 picture; the toddler points to “where’s the plant”. Keep the cotton in the “Water” cup damp.'),
   ('Send the other parent one line:', 'which cup the child thinks will sprout.')])),
 sec(8, 'Review', ul(['<strong>After 1 day:</strong> compare the 2 cups. Is there any difference yet?',
   '<strong>After 1 week:</strong> the child tells the result: was the guess right or different? Next week’s lesson K4 measures the sprouts.'])),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', ul([
   f'{E} A test where “only one thing changes” (here, water) is a simple way for children to practise a fair comparison.',
   f'{E} Under this project’s safety rule, dry beans count as small objects that are dangerous for children under 3; an adult holds the beans.',
   f'{E} Sprouting time depends on the seed and the temperature; we do not give a number of days so the child can observe for themselves.']))
 ], prev=(T3, 'T3 – Look at the goal, then go'), nxt=(G3, 'G3 – Secret good deeds'), week=3, draft=True, updated=UPD)

# ---------- G3 (dịch 10/12/2026) ----------
lesson(G3, 'G3', 'Secret good deeds',
 'Values lesson for week 3: the child does a secret good deed for someone at home and notices the joy of helping.',
 ['Strand C – Values and mindfulness', 'Week 3, session 3', '15–25 minutes'], [
 sec(1, 'Goals', ul(['<strong>Older child:</strong> does 1 secret good deed a day for 3 days, without needing praise, and talks about how it felt.',
   '<strong>Toddler:</strong> carries 1 light object to someone when asked.'])),
 sec(2, 'Get ready (5 minutes)', ul(['The story below.', '1 small notebook as the older child’s “secret notebook”.', '1–2 light, big objects (a towel, a small cushion) for the toddler to carry.'])),
 sec(3, 'Opening (2 minutes)', '<p>“Has anyone ever done something kind for you without you knowing who it was?” Then tell the story.</p>'),
 sec(4, 'Main activity', '<h3>Story: Muop the Cat and Grandpa’s slippers</h3>' +
   """<blockquote class="story">
<p>Whenever Muop the Cat’s grandpa came back from the garden, his slippers always ended up one here, one there.</p>
<p>One morning Muop got up early. Quietly, Muop lined up Grandpa’s slippers neatly by the door, toes pointing out so Grandpa could slip them on easily.</p>
<p>Grandpa came out and was surprised: “Who lined up my slippers?” Muop hid behind the door, smiling, and said nothing.</p>
<p>Grandpa put on his slippers and whistled as he walked. Muop felt warm inside, like early-morning sunshine.</p>
<p>From that day on, every morning Muop had a secret job. Muop didn’t need anyone’s praise. Seeing Grandpa happy was enough.</p>
</blockquote><p class="small muted">A new story written for daynentang.com.</p>""" +
   '<h3>Older child (10–15 minutes)</h3>' + ol([
   'Ask: “Why didn’t Muop tell Grandpa? What made Muop happy?”',
   'Think of 5 small good deeds together that can be done in secret: line up slippers, fold a towel, pour a glass of water ready, put the toddler’s toys away, make a drawing as a gift.',
   'The child picks 3 deeds for the next 3 days and writes or draws them in the secret notebook.',
   'Every evening, the child tells you in private: what they did, how the person reacted, how they felt.']) +
   '<h3>Toddler (5 minutes)</h3>' + ol(['Ask: “Can you take the towel to Mum?” Point to the person.', 'The person says: “Thank you for helping!”',
   'Repeat 2–3 times with different people at home.'])),
 sec(5, 'Questions to talk about', ol(['How does it feel to help someone when nobody knows?', 'Who at home often does “secret” good deeds for you?',
   'Outside our family, who could you help?'])),
 sec(6, 'Safety', ul(['Good deeds must be safe: no carrying hot water, no climbing, no knives or scissors.', 'The toddler only carries light, soft things.', SMALL_EN])),
 sec(7, 'For the parent teaching alone', mom_en('the story, a small notebook, 1 towel. 15–20 minutes in total.', [
   ('Minutes 0–2 – Opening.', 'Ask: “Has anyone done something kind for you without you knowing?”'),
   ('Minutes 2–6 – Story.', 'Read the Muop the Cat story slowly.'),
   ('Minutes 6–9 – Toddler carries things.', '2–3 turns; the person thanks the toddler.'),
   ('Minutes 9–17 – Secret notebook.', 'The older child picks 3 deeds for 3 days and writes them in the notebook.'),
   ('Minutes 17–20 – Set a time to talk.', 'Agree that every evening the child tells you in private.')], [
   ('Important:', 'no presents or sweets for good deeds. Just say thank you and ask how the child feels (see sources).'),
   ('If you discover a secret good deed:', 'pretend you don’t know and say out loud: “Who helped me? I’m so happy!”'),
   ('Send the other parent one line:', 'the child’s first secret good deed.')])),
 sec(8, 'Review', ul(['<strong>After 1 day:</strong> in the evening, ask the older child privately: “What was today’s secret job?”',
   '<strong>After 1 week:</strong> the child picks 1 good deed for someone outside the family, for example thanking the cleaner or giving a drawing to a neighbour.'])),
 sec(9, 'After-session journal', JOURNAL_EN),
 sec(10, 'Sources and labels', ul([
   f'{V} 20-month-olds who were given a material reward for helping later helped less; children given verbal praise or no reward kept helping (Warneken &amp; Tomasello 2008, <em>Developmental Psychology</em> 44(6): 1785–1788, {WARNEKEN08}).',
   f'{I} That is why this lesson gives no rewards for good deeds; the study was done with very young children in a laboratory.',
   f'{E} The “Muop the Cat” story is completely new, written for this project.']))
 ], prev=(K3, 'K3 – Bean seeds sprouting'), nxt=vi('tuan-4/t4-truoc-trong-sau', 'Week 4: T4 – Before – During – After'), week=3, draft=True, updated=UPD)

print('EN pages built')
