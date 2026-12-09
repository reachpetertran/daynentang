// Trang chủ: bàn tay nền tảng bấm được và bộ lọc khóa theo tuổi con. Không lưu, không gửi dữ liệu đi đâu.
(function () {
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };

  var loi = $('#loiTay'), ngon = $$('.ngon');
  function chon(g) {
    ngon.forEach(function (x) { x.classList.toggle('chon', x === g); });
    var d = g.dataset;
    loi.innerHTML = '<span class="so">' + (Number(d.i) + 1) + '</span><b>' + esc(d.tq) + '</b><span>' + esc(d.ten) + ' · ' + esc(d.mo) +
      ' <a href="' + esc(d.link) + '">' + esc(loi.dataset.xem || 'Xem bài') + '</a></span>';
    loi.querySelector('.so').style.setProperty('--m', d.mau);
  }
  if (loi && ngon.length) {
    ngon.forEach(function (g) {
      g.addEventListener('click', function () { chon(g); });
      g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); chon(g); } });
    });
    chon(ngon[2]);
  }

  var loc = $('#locKhoa'), khoa = $$('#luoiKhoa .khoa');
  if (loc && khoa.length) {
    loc.hidden = false; // không có JS thì vẫn thấy đủ khóa, chỉ ẩn bộ lọc
    loc.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-loc]'); if (!b) return;
      $$('#locKhoa button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      var v = b.dataset.loc;
      khoa.forEach(function (k) { k.hidden = v !== 'tat' && k.dataset.tuoi.split(' ').indexOf(v) < 0; });
    });
  }
})();
