/**
 * Rigid pre-test survey → Google Sheet.
 *
 * Setup (5 minutes, once):
 *  1. Create a Google Sheet, e.g. "Rigid pre-test survey".
 *  2. Extensions → Apps Script. Replace the code with this file. Save.
 *  3. Deploy → New deployment → type "Web app".
 *     Execute as: Me. Who has access: Anyone. Deploy, and allow the permissions.
 *  4. Copy the web app URL (ends in /exec) into SURVEY_ENDPOINT in demo-src/survey.html,
 *     then run: python demo-src/build.py
 *
 * Each response is one row. New questions become new columns automatically.
 * Multi-choice answers are joined with " | ".
 */
const SHEET_NAME = 'Responses';
const BASE_COLUMNS = ['submitted_at', 'id', 'survey', 'user_agent', 'screen'];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const rec = JSON.parse(e.postData.contents);
    if (!rec || typeof rec !== 'object' || !rec.answers) return out({ ok: false, error: 'bad payload' });
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);

    // Ignore a resend of a response we already have (answers wait offline and retry).
    const ids = sh.getLastRow() > 1 ? sh.getRange(2, 2, sh.getLastRow() - 1, 1).getValues().flat() : [];
    if (rec.id && ids.indexOf(rec.id) !== -1) return out({ ok: true, duplicate: true });

    let header = sh.getLastRow() ? sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0] : [];
    if (!header.length) header = BASE_COLUMNS.slice();
    Object.keys(rec.answers).forEach(k => { if (header.indexOf(k) === -1) header.push(k); });
    sh.getRange(1, 1, 1, header.length).setValues([header]).setFontWeight('bold');
    sh.setFrozenRows(1);

    const flat = Object.assign({}, rec, rec.answers);
    const row = header.map(k => {
      const v = flat[k];
      if (v === undefined || v === null) return '';
      const s = Array.isArray(v) ? v.join(' | ') : String(v);
      return /^[=+\-@]/.test(s) ? "'" + s : s.slice(0, 5000); // no formula injection
    });
    sh.appendRow(row);
    return out({ ok: true });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
