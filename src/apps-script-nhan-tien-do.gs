// Học tiếng Anh 30 phút · Nhận tên và tiến độ người học
// Bản 3: chặn trùng tên. Mỗi máy có một mã riêng (cột Mã máy); tên đã có người dùng thì người đến sau không đặt được.
// Cập nhật: dán toàn bộ, bấm Lưu, chạy hàm "caiDat" một lần, rồi Triển khai > Quản lý triển khai > sửa (bút chì) > Phiên bản: Phiên bản mới > Triển khai.

var TAB = 'Người học';
var HEAD = ['Tên người học', 'Ngày bắt đầu', 'Buổi đã học', 'Hoàn thành lộ trình', 'Chuỗi ngày học', 'Kỷ lục chuỗi', 'Đang chậm (buổi)', 'Tuần hiện tại', 'Cập nhật lần cuối', 'Mã máy'];

function caiDat() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  ss.rename('Danh sách người học · Học tiếng Anh 30 phút');
  var sh = layTab_(ss);
  ss.getSheets().forEach(function (s) {
    if (s.getName() !== TAB && s.getLastRow() === 0 && ss.getSheets().length > 1) ss.deleteSheet(s);
  });
  dinhDang_(sh);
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

function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function out_(msg) {
  var safe = String(msg).replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; });
  return HtmlService.createHtmlOutput('<div style="font:20px sans-serif;padding:48px 24px;text-align:center;color:#14162b">' + safe +
    '<p style="font-size:15px;color:#5b6080">Học tiếng Anh 30 phút</p></div>').setTitle('Đã lưu tiến độ');
}
