# Phần dùng chung cho trang chủ "Nền" tiếng Việt (pages.py) và tiếng Anh (en.py).
from html import escape as _e

# Hình học năm ngón của Bàn tay nền tảng: màu, x, y, chiều cao, góc xoay
HINH_NGON = [('#f5b700', 86, 200, 118, -40), ('#e8506e', 112, 62, 176, -8), ('#12a08a', 170, 36, 196, 0),
             ('#4fa3d1', 226, 58, 180, 7), ('#4c9a2a', 280, 110, 130, 16)]

def ban_tay(ngon, aria_khung, aria_svg, chu_thich, xem):
    """ngon: 5 bộ (tên ngón, thói quen, mô tả, link). xem: chữ của link 'Xem bài'."""
    g = ''.join(
      f'<g transform="rotate({r} {x+25} {y+h})"><g class="ngon d{i+1}" data-i="{i}" data-ten="{_e(t)}" data-tq="{_e(q)}" data-mo="{_e(m)}" data-mau="{c}" data-link="{l}" tabindex="0" role="button" aria-label="{_e(t)}: {_e(q)}">'
      f'<rect x="{x}" y="{y}" width="50" height="{h+20}" rx="25" fill="{c}" stroke="#1f2a48" stroke-width="5"/>'
      f'<rect x="{x+14}" y="{y+12}" width="22" height="16" rx="8" fill="#fff" opacity=".55"/></g></g>'
      for i, ((t, q, m, l), (c, x, y, h, r)) in enumerate(zip(ngon, HINH_NGON)))
    t0, q0, m0, l0 = ngon[2]
    xem_attr = '' if xem == 'Xem bài' else f' data-xem="{_e(xem)}"'
    return f'''<figure class="tay-khung" aria-label="{_e(aria_khung)}">
    <svg class="tay" viewBox="0 0 400 400" role="group" aria-label="{_e(aria_svg)}">
      <ellipse cx="205" cy="384" rx="120" ry="10" fill="#1f2a48" opacity=".12"/>
      <g id="cacNgon">{g}</g>
      <rect x="104" y="196" width="200" height="176" rx="74" fill="#fff" stroke="#1f2a48" stroke-width="5"/>
      <path d="M170 306q34 26 68 0" fill="none" stroke="#1f2a48" stroke-width="5" stroke-linecap="round"/>
      <circle cx="172" cy="270" r="7" fill="#1f2a48"/><circle cx="236" cy="270" r="7" fill="#1f2a48"/>
      <circle cx="150" cy="296" r="10" fill="#e8506e" opacity=".35"/><circle cx="258" cy="296" r="10" fill="#e8506e" opacity=".35"/>
    </svg>
    <div class="loi-tay" id="loiTay" aria-live="polite"{xem_attr}><span class="so">3</span><b>{_e(q0)}</b><span>{_e(t0)} · {_e(m0)} <a href="{l0}">{_e(xem)}</a></span></div>
    <p class="small muted">{_e(chu_thich)}</p>
  </figure>'''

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
