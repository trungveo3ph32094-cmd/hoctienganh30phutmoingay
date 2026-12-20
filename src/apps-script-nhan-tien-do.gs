// Học tiếng Anh 30 phút · Nhận tên và tiến độ người học
// Lần đầu: dán toàn bộ, bấm Lưu, chọn hàm "caiDat" ở thanh trên rồi bấm Chạy.

var TAB = 'Người học';
var HEAD = ['Tên người học', 'Ngày bắt đầu', 'Buổi đã học', 'Hoàn thành lộ trình', 'Chuỗi ngày học', 'Kỷ lục chuỗi', 'Đang chậm (buổi)', 'Tuần hiện tại', 'Cập nhật lần cuối'];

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
  var widths = [200, 120, 110, 140, 120, 110, 130, 110, 160];
  widths.forEach(function (w, i) { sh.setColumnWidth(i + 1, w); });
  sh.clearConditionalFormatRules();
  var r4 = sh.getRange(2, 4, rows - 1, 1), r7 = sh.getRange(2, 7, rows - 1, 1), r5 = sh.getRange(2, 5, rows - 1, 1);
  sh.setConditionalFormatRules([
    SpreadsheetApp.newConditionalFormatRule().setGradientMinpointWithValue('#ffffff', SpreadsheetApp.InterpolationType.NUMBER, '0')
      .setGradientMaxpointWithValue('#32d583', SpreadsheetApp.InterpolationType.NUMBER, '1').setRanges([r4]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThan(2).setBackground('#ffe1d6').setFontColor('#c2410c').setBold(true).setRanges([r7]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThanOrEqualTo(7).setBackground('#fff1c2').setFontColor('#a16207').setBold(true).setRanges([r5]).build()
  ]);
}

function doGet(e) {
  var p = e.parameter || {};
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(TAB);
  if (!sh) { sh = layTab_(ss); dinhDang_(sh); }
  var name = String(p.name || '').trim().slice(0, 40);
  if (!name) return out_('Thiếu tên người học.');
  if (/^[=+\-@]/.test(name)) name = "'" + name;
  var done = Number(p.done) || 0;
  var row = [name, String(p.start || ''), done, done / 364, Number(p.streak) || 0, Number(p.best) || 0, Number(p.owed) || 0, Number(p.week) || 1, new Date()];
  var last = sh.getLastRow();
  var names = last > 1 ? sh.getRange(2, 1, last - 1, 1).getValues().map(function (r) { return String(r[0]); }) : [];
  var i = names.indexOf(name);
  if (i >= 0) sh.getRange(i + 2, 1, 1, row.length).setValues([row]); else sh.appendRow(row);
  return out_('Đã lưu tiến độ của ' + name + '. Bạn có thể đóng tab này và quay lại học.');
}

function out_(msg) {
  var safe = String(msg).replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; });
  return HtmlService.createHtmlOutput('<div style="font:20px sans-serif;padding:48px 24px;text-align:center;color:#14162b">' + safe +
    '<p style="font-size:15px;color:#5b6080">Học tiếng Anh 30 phút</p></div>').setTitle('Đã lưu tiến độ');
}
