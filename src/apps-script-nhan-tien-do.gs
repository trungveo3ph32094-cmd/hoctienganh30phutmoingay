// Học tiếng Anh 30 phút · Nhận tên và tiến độ người học
// Bản 6: thêm tab "Góp ý" nhận góp ý từ app. Tài khoản (tên đăng nhập + mật khẩu + ngày sinh). Quên mật khẩu: nhập tên + ngày sinh. Tiến độ lưu trên Sheet, đăng nhập máy nào cũng học tiếp được.
// Tab "Tài khoản" chứa mật khẩu và ngày sinh: chỉ chủ Sheet xem được, đừng chia sẻ tab/Sheet này.
// Cập nhật: dán toàn bộ, bấm Lưu, chạy hàm "caiDat" một lần, rồi Triển khai > Quản lý triển khai > sửa (bút chì) > Phiên bản: Phiên bản mới > Triển khai.

var TAB = 'Người học';
var ACC = 'Tài khoản';
var FB = 'Góp ý';
var FB_HEAD = ['Thời gian', 'Người gửi', 'Loại', 'Nội dung', 'Đang ở trang', 'Thiết bị', 'Đã xử lý'];
function layFb_(ss) {
  var f = ss.getSheetByName(FB);
  if (!f) {
    f = ss.insertSheet(FB);
    f.getRange(1, 1, 1, FB_HEAD.length).setValues([FB_HEAD]).setBackground('#7c3aed').setFontColor('#ffffff').setFontWeight('bold');
    f.setFrozenRows(1); f.setColumnWidth(1, 140); f.setColumnWidth(2, 130); f.setColumnWidth(3, 90); f.setColumnWidth(4, 420); f.setColumnWidth(5, 110); f.setColumnWidth(6, 160); f.setColumnWidth(7, 80);
    f.getRange('D:D').setWrap(true); f.getRange('A:G').setVerticalAlignment('top');
  }
  return f;
}
function nhanGopY_(ss, b) {
  var text = String(b.text || '').trim().slice(0, 1500);
  if (text.length < 3) return json_({ ok: false, err: 'text' });
  var f = layFb_(ss), loai = ['Gợi ý', 'Báo lỗi', 'Khen'].indexOf(b.type) >= 0 ? b.type : 'Gợi ý';
  var safe = function (x) { x = String(x || ''); return /^[=+\-@]/.test(x) ? "'" + x : x; };
  f.appendRow([new Date(), safe(tk_(b.user)) || '(khách)', loai, safe(text), safe(String(b.where || '').slice(0, 60)), safe(String(b.device || '').slice(0, 200)), false]);
  var r = f.getLastRow(); f.getRange(r, 1).setNumberFormat('dd/MM/yyyy HH:mm'); f.getRange(r, 7).insertCheckboxes();
  f.getRange(r, 3).setBackground({ 'Gợi ý': '#fef9c3', 'Báo lỗi': '#fee2e2', 'Khen': '#dcfce7' }[loai]);
  return json_({ ok: true });
}
var ACC_HEAD = ['Tên đăng nhập', 'Mật khẩu', 'Ngày sinh', 'Mã phiên', 'Ngày tạo', 'Tiến độ (dữ liệu)'];
var HEAD = ['Tên người học', 'Ngày bắt đầu', 'Buổi đã học', 'Hoàn thành lộ trình', 'Chuỗi ngày học', 'Kỷ lục chuỗi', 'Đang chậm (buổi)', 'Tuần hiện tại', 'Cập nhật lần cuối', 'Tài khoản'];

function caiDat() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  ss.rename('Danh sách người học · Học tiếng Anh 30 phút');
  var sh = layTab_(ss);
  ss.getSheets().forEach(function (s) {
    if (s.getName() !== TAB && s.getLastRow() === 0 && ss.getSheets().length > 1) ss.deleteSheet(s);
  });
  dinhDang_(sh);
  var a = layAcc_(ss);
  a.getRange(1, 1, 1, ACC_HEAD.length).setValues([ACC_HEAD]);
  a.getRange(1, 1, 1, ACC_HEAD.length).setBackground('#14162b').setFontColor('#ffffff').setFontWeight('bold');
  a.setFrozenRows(1); a.setColumnWidths(1, 5, 140); a.setColumnWidth(6, 200);
  layFb_(ss);
}

function layAcc_(ss) {
  var a = ss.getSheetByName(ACC);
  if (!a) { a = ss.insertSheet(ACC); a.getRange(1, 1, 1, ACC_HEAD.length).setValues([ACC_HEAD]); }
  return a;
}

function layTab_(ss) {
  var sh = ss.getSheetByName(TAB);
  if (!sh) sh = ss.insertSheet(TAB, 0);
  sh.getRange(1, 1, 1, HEAD.length).setValues([HEAD]);
  return sh;
}

function dinhDang_(sh) {
  var n = HEAD.length, rows = 1000;
  if (sh.getMaxRows() < rows) sh.insertRowsAfter(sh.getMaxRows(), rows - sh.getMaxRows());
  sh.setFrozenRows(1);
  sh.getRange(1, 1, rows, n).setFontFamily('Be Vietnam Pro').setFontSize(11).setVerticalAlignment('middle');
  sh.getRange(1, 1, 1, n).setBackground('#2f4bff').setFontColor('#ffffff').setFontWeight('bold').setWrap(true).setHorizontalAlignment('center');
  sh.setRowHeight(1, 44);
  sh.setRowHeights(2, rows - 1, 30);
  sh.getBandings().forEach(function (b) { b.remove(); });
  sh.getRange(1, 1, rows, n).applyRowBanding(SpreadsheetApp.BandingTheme.BLUE, true, false)
    .setHeaderRowColor('#2f4bff').setFirstRowColor('#ffffff').setSecondRowColor('#eef1ff');
  sh.getRange(2, 1, rows - 1, 1).setFontWeight('bold');
  sh.getRange(2, 2, rows - 1, 1).setHorizontalAlignment('center');
  sh.getRange(2, 3, rows - 1, 6).setHorizontalAlignment('center');
  sh.getRange(2, 4, rows - 1, 1).setNumberFormat('0%');
  sh.getRange(2, 9, rows - 1, 1).setNumberFormat('dd/mm/yyyy hh:mm');
  var widths = [200, 120, 110, 140, 120, 110, 130, 110, 160, 130];
  widths.forEach(function (w, i) { sh.setColumnWidth(i + 1, w); });
  sh.getRange(2, 10, rows - 1, 1).setFontColor('#9aa0c0').setFontSize(9);
  sh.clearConditionalFormatRules();
  var r4 = sh.getRange(2, 4, rows - 1, 1), r7 = sh.getRange(2, 7, rows - 1, 1), r5 = sh.getRange(2, 5, rows - 1, 1);
  sh.setConditionalFormatRules([
    SpreadsheetApp.newConditionalFormatRule().setGradientMinpointWithValue('#ffffff', SpreadsheetApp.InterpolationType.NUMBER, '0')
      .setGradientMaxpointWithValue('#32d583', SpreadsheetApp.InterpolationType.NUMBER, '1').setRanges([r4]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThan(2).setBackground('#ffe1d6').setFontColor('#c2410c').setBold(true).setRanges([r7]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThanOrEqualTo(7).setBackground('#fff1c2').setFontColor('#a16207').setBold(true).setRanges([r5]).build()
  ]);
}

function khoa_(n) { return String(n || '').normalize('NFC').trim().replace(/\s+/g, ' ').replace(/^'/, '').toLowerCase(); }

function doGet(e) {
  var p = e.parameter || {};
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = ss.getSheetByName(TAB);
    if (!sh) { sh = layTab_(ss); dinhDang_(sh); }
    if (sh.getRange(1, 10).getValue() === '') sh.getRange(1, 10).setValue('Mã máy');
    var name = String(p.name || '').normalize('NFC').trim().replace(/\s+/g, ' ').slice(0, 40);
    var id = String(p.id || '').replace(/[^\w]/g, '').slice(0, 40);
    if (!name) return p.action === 'check' ? json_({ taken: false }) : out_('Thiếu tên người học.');
    var last = sh.getLastRow();
    var data = last > 1 ? sh.getRange(2, 1, last - 1, 10).getValues() : [];
    var k = khoa_(name), i = -1;
    for (var r = 0; r < data.length; r++) if (khoa_(data[r][0]) === k) { i = r; break; }
    var owner = i >= 0 ? String(data[i][9] || '') : '';
    var taken = i >= 0 && (!id || (owner && owner !== id));
    if (p.action === 'check') return json_({ taken: taken });
    if (taken) return out_('Tên "' + name + '" đã có người dùng. Hãy quay lại trang, bấm Đổi người và nhập tên khác (thêm họ hoặc một con số).');
    var safe = /^[=+\-@]/.test(name) ? "'" + name : name;
    var done = Number(p.done) || 0;
    var row = [safe, String(p.start || ''), done, done / 364, Number(p.streak) || 0, Number(p.best) || 0, Number(p.owed) || 0, Number(p.week) || 1, new Date(), id];
    if (i >= 0) sh.getRange(i + 2, 1, 1, row.length).setValues([row]); else sh.appendRow(row);
    return out_('Đã lưu tiến độ của ' + name + '. Bạn có thể đóng tab này và quay lại học.');
  } finally { lock.releaseLock(); }
}

// ===== Tài khoản: trang gửi POST (text/plain, JSON) =====
function ns_(x) { var m = String(x || '').replace(/^'/, '').match(/(\d{1,2})\D(\d{1,2})\D(\d{4})/); return m ? ('0' + m[1]).slice(-2) + '/' + ('0' + m[2]).slice(-2) + '/' + m[3] : ''; }
function so_(x) { return String(x || '').replace(/\D/g, '').replace(/^84/, '0'); }
function tk_(x) { return String(x || '').normalize('NFC').trim().replace(/\s+/g, ' ').slice(0, 40); }
function timTk_(a, user) {
  var last = a.getLastRow(); if (last < 2) return null;
  var v = a.getRange(2, 1, last - 1, 6).getValues(), k = khoa_(user);
  for (var r = 0; r < v.length; r++) if (khoa_(v[r][0]) === k) return { row: r + 2, v: v[r] };
  return null;
}
function maPhien_() { return Utilities.getUuid().replace(/-/g, ''); }
function capNhatNguoiHoc_(ss, name, sum) {
  var sh = ss.getSheetByName(TAB); if (!sh) { sh = layTab_(ss); dinhDang_(sh); }
  sum = sum || {};
  var done = Number(sum.done) || 0, safe = /^[=+\-@]/.test(name) ? "'" + name : name;
  var row = [safe, String(sum.start || ''), done, done / 364, Number(sum.streak) || 0, Number(sum.best) || 0, Number(sum.owed) || 0, Number(sum.week) || 1, new Date(), 'Có'];
  var last = sh.getLastRow(), data = last > 1 ? sh.getRange(2, 1, last - 1, 1).getValues() : [], k = khoa_(name), i = -1;
  for (var r = 0; r < data.length; r++) if (khoa_(data[r][0]) === k) { i = r; break; }
  if (i >= 0) sh.getRange(i + 2, 1, 1, row.length).setValues([row]); else sh.appendRow(row);
}

function doPost(e) {
  var b = {}; try { b = JSON.parse(e.postData.contents); } catch (err) { return json_({ ok: false, err: 'bad' }); }
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    if (b.action === 'feedback') return nhanGopY_(ss, b);
    var a = layAcc_(ss);
    var user = tk_(b.user), f = user ? timTk_(a, user) : null;
    if (!user) return json_({ ok: false, err: 'user' });
    if (b.action === 'register') {
      var pass = String(b.pass || ''), dob = ns_(b.dob);
      if (pass.length < 4) return json_({ ok: false, err: 'pass' });
      if (!dob) return json_({ ok: false, err: 'dob' });
      if (f) return json_({ ok: false, err: 'taken' });
      // tên đã có trong danh sách lớp nhưng chưa có tài khoản (người học cũ): cho tạo tài khoản để giữ tên
      var token = maPhien_();
      a.appendRow([user, pass, "'" + dob, token, new Date(), b.data ? JSON.stringify(b.data) : '']);
      if (b.sum) capNhatNguoiHoc_(ss, user, b.sum);
      return json_({ ok: true, user: user, token: token, data: b.data || null });
    }
    if (!f) return json_({ ok: false, err: 'nouser' });
    if (b.action === 'login') {
      if (String(b.pass || '') !== String(f.v[1])) return json_({ ok: false, err: 'wrong' });
      var t = String(f.v[3] || ''); if (!t) { t = maPhien_(); a.getRange(f.row, 4).setValue(t); }
      var d = null; try { d = f.v[5] ? JSON.parse(f.v[5]) : null; } catch (err) {}
      return json_({ ok: true, user: String(f.v[0]), token: t, data: d });
    }
    if (b.action === 'forgot') {
      var cell = f.v[2] instanceof Date ? Utilities.formatDate(f.v[2], Session.getScriptTimeZone(), 'dd/MM/yyyy') : f.v[2];
      if (ns_(b.dob) && ns_(b.dob) === ns_(cell)) return json_({ ok: true, user: String(f.v[0]), pass: String(f.v[1]) });
      return json_({ ok: false, err: 'dobwrong' });
    }
    if (String(b.token || '') !== String(f.v[3])) return json_({ ok: false, err: 'token' });
    if (b.action === 'save') {
      a.getRange(f.row, 6).setValue(JSON.stringify(b.data || {}));
      capNhatNguoiHoc_(ss, String(f.v[0]), b.sum);
      return json_({ ok: true });
    }
    if (b.action === 'load') { var d2 = null; try { d2 = f.v[5] ? JSON.parse(f.v[5]) : null; } catch (err) {} return json_({ ok: true, data: d2 }); }
    return json_({ ok: false, err: 'action' });
  } finally { lock.releaseLock(); }
}

function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function out_(msg) {
  var safe = String(msg).replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; });
  return HtmlService.createHtmlOutput('<div style="font:20px sans-serif;padding:48px 24px;text-align:center;color:#14162b">' + safe +
    '<p style="font-size:15px;color:#5b6080">Học tiếng Anh 30 phút</p></div>').setTitle('Đã lưu tiến độ');
}
