/**
 * 8-класс · Инженердик технологиялар — тесттин жыйынтыгын Google Sheets'ке сактоо
 * Бул скриптти мугалим өзүнүн Google Sheets таблицасынан Extensions → Apps Script аркылуу орнотот.
 * Андан соң setup() функциясын бир жолу иштетип, Deploy → New deployment → Web app кылып жарыялайт.
 */

const RESULTS_SHEET_NAME = '8-класс тест жыйынтыгы';
const HEADERS = [
  'Жөнөтүлгөн убакыт',
  'Окуучунун аты-жөнү',
  'Классы',
  'Курс',
  'Тест',
  'Туура жооп',
  'Суроолордун саны',
  'Пайыз',
  'Жоопсуз суроолор'
];

/** Таблицага баш аттарын коюп, анын ID'син скрипттин жөндөөлөрүнө сактайт. */
function setup() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  if (!ss) throw new Error('Бул скриптти Google Sheets таблицасынын Extensions → Apps Script бөлүмүнөн ачып орнотуңуз.');
  PropertiesService.getScriptProperties().setProperty('RESULTS_SPREADSHEET_ID', ss.getId());
  let sheet = ss.getSheetByName(RESULTS_SHEET_NAME);
  if (!sheet) sheet = ss.insertSheet(RESULTS_SHEET_NAME);
  if (sheet.getLastRow() === 0) sheet.appendRow(HEADERS);
  sheet.setFrozenRows(1);
  sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
  return ss.getUrl();
}

/** Сайттан келген тест жыйынтыгын жаңы сап катары кошот. */
function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    if (!e || !e.postData || !e.postData.contents) {
      return json_({ ok: false, message: 'Маалымат келген жок.' });
    }
    const data = JSON.parse(e.postData.contents);
    const name = cleanText_(data.studentName, 100);
    const studentClass = cleanText_(data.studentClass, 20);
    const course = cleanText_(data.course, 100);
    const testTitle = cleanText_(data.testTitle, 100);
    const score = Number(data.score);
    const total = Number(data.total);
    const percent = Number(data.percent);
    const unanswered = Number(data.unanswered);

    if (name.length < 3 || !studentClass) {
      return json_({ ok: false, message: 'Окуучунун аты-жөнү жана классы талап кылынат.' });
    }
    if (!Number.isInteger(score) || !Number.isInteger(total) ||
        total < 1 || total > 100 || score < 0 || score > total ||
        !Number.isFinite(percent) || percent < 0 || percent > 100 ||
        !Number.isInteger(unanswered) || unanswered < 0 || unanswered > total) {
      return json_({ ok: false, message: 'Тест жыйынтыгынын маанилери туура эмес.' });
    }

    const spreadsheetId = PropertiesService.getScriptProperties().getProperty('RESULTS_SPREADSHEET_ID');
    const ss = spreadsheetId ? SpreadsheetApp.openById(spreadsheetId) : SpreadsheetApp.getActiveSpreadsheet();
    if (!ss) throw new Error('Таблица табылган жок. Алгач setup() функциясын иштетиңиз.');
    let sheet = ss.getSheetByName(RESULTS_SHEET_NAME);
    if (!sheet) {
      sheet = ss.insertSheet(RESULTS_SHEET_NAME);
      sheet.appendRow(HEADERS);
      sheet.setFrozenRows(1);
    }
    sheet.appendRow([
      new Date(),
      safeCell_(name),
      safeCell_(studentClass),
      safeCell_(course),
      safeCell_(testTitle),
      score,
      total,
      percent,
      unanswered
    ]);
    return json_({ ok: true, message: 'Жыйынтык таблицага кошулду.' });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, message: 'Сактоо учурунда ката чыкты: ' + String(err) });
  } finally {
    lock.releaseLock();
  }
}

/** Колдонуучу үчүн кызматтын жеткиликтүүлүгүн текшерүү. */
function doGet() {
  return ContentService.createTextOutput('8-класс тест жыйынтыгын кабыл алуу кызматы иштеп жатат.')
    .setMimeType(ContentService.MimeType.TEXT);
}

function cleanText_(value, maxLength) {
  return String(value == null ? '' : value).replace(/[<>\\r\\n]/g, ' ').trim().slice(0, maxLength);
}

/** Google Sheets формула катары чечмелеп кетпеши үчүн текстти коопсуз кылат. */
function safeCell_(value) {
  const text = String(value == null ? '' : value);
  return /^[=+@-]/.test(text) ? "'" + text : text;
}

function json_(data) {
  return ContentService.createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}
