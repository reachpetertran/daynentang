// Trang bài học: tích danh sách "Chuẩn bị" và đồng hồ cho mục "Cho mẹ dạy".
// Chỉ chạy trong trình duyệt, không lưu, không gửi dữ liệu đi đâu. Không có JS thì bài vẫn đọc và in bình thường.
(function () {
  var bai = document.querySelector('.lesson'); if (!bai) return;
  var tieuDe = function (sec) { var h = sec.querySelector('h2'); return h ? h.textContent.replace(/^\s*\d+\.\s*/, '') : ''; };

  // 1. Chuẩn bị: mỗi dòng thành một ô tích tròn
  Array.prototype.forEach.call(bai.querySelectorAll('section.sec'), function (sec) {
    if (!/^Chuẩn bị/.test(tieuDe(sec))) return;
    var ul = sec.querySelector('ul'); if (!ul) return;
    ul.classList.add('ds-tich');
    Array.prototype.forEach.call(ul.children, function (li) {
      var lab = document.createElement('label'), box = document.createElement('input'), sp = document.createElement('span');
      box.type = 'checkbox'; box.className = 'dau no-print';
      while (li.firstChild) sp.appendChild(li.firstChild);
      lab.appendChild(box); lab.appendChild(sp); li.appendChild(lab);
    });
  });

  // 2. Cho mẹ dạy: các bước "Phút a–b" thành đồng hồ tự chuyển bước
  var mom = bai.querySelector('.mom'); if (!mom) return;
  var buoc = [];
  Array.prototype.forEach.call(mom.querySelectorAll('ol > li'), function (li) {
    var b = li.querySelector('strong'); if (!b) return;
    var m = b.textContent.match(/Phút\s*(\d+)\s*[–-]\s*(\d+)/); if (!m) return;
    buoc.push({ li: li, tu: +m[1] * 60, den: +m[2] * 60 });
  });
  if (buoc.length < 2) return;
  var tong = buoc[buoc.length - 1].den, conLai = tong, hen = null, chay = false;
  var hop = document.createElement('div'); hop.className = 'dong-ho no-print';
  hop.innerHTML = '<span class="mat-so" aria-live="off"></span><button type="button" class="btn primary">Bắt đầu</button><button type="button" class="btn">Đặt lại</button><span class="small muted">Đồng hồ tự chuyển bước.</span>';
  var mat = hop.querySelector('.mat-so'), nutChay = hop.querySelectorAll('button')[0], nutLai = hop.querySelectorAll('button')[1];
  mom.insertBefore(hop, mom.querySelector('ol'));
  function ve() {
    var t = Math.max(conLai, 0), daQua = tong - t;
    mat.textContent = String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0');
    buoc.forEach(function (b) {
      var dang = chay || daQua > 0 ? daQua >= b.tu && daQua < b.den : false;
      b.li.classList.toggle('dang', dang); b.li.classList.toggle('qua', daQua >= b.den);
    });
  }
  function dung() { clearInterval(hen); hen = null; chay = false; nutChay.textContent = conLai < tong && conLai > 0 ? 'Chạy tiếp' : 'Bắt đầu'; }
  nutChay.addEventListener('click', function () {
    if (chay) return dung();
    if (conLai <= 0) conLai = tong;
    chay = true; nutChay.textContent = 'Tạm dừng';
    hen = setInterval(function () { conLai--; ve(); if (conLai <= 0) { dung(); mat.textContent = 'Xong!'; } }, 1000);
    ve();
  });
  nutLai.addEventListener('click', function () { dung(); conLai = tong; nutChay.textContent = 'Bắt đầu'; ve(); });
  ve();
})();
