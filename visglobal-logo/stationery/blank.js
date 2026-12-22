// VISGLOBAL letterheads (A4, editable Word). node blank.js -> out/VISGLOBAL-blank-A.docx, -B.docx
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Header, Footer, Table, TableRow, TableCell, WidthType,
  BorderStyle, AlignmentType, HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom, TextWrappingType,
  TableLayoutType, VerticalAlign,
} = require('docx');

const HERE = __dirname, OUT = path.join(HERE, 'out');
fs.mkdirSync(OUT, { recursive: true });
const LOGO = path.join(HERE, '..', 'final', 'VISGLOBAL-loqo', 'PNG');
const A = n => fs.readFileSync(path.join(HERE, 'assets', n + '.png'));
const L = n => fs.readFileSync(path.join(LOGO, n + '.png'));
const px = mmv => Math.round(mmv * 96 / 25.4);           // ImageRun sizes are in px at 96 dpi
const emu = mmv => Math.round(mmv * 36000);
const dxa = mmv => Math.round(mmv * 1440 / 25.4);

const FONT = 'Inter', INK = '0E1B3D', GREY = '5B6678', BLUE = '123C8C', GREEN = '13896F';
const ADDRESS = 'Çinar Park Biznes Mərkəzi, Ziya Bünyadov prospekti, Bakı';
const PHONE = '+994 __ ___ __ __', MAIL = 'e-poçt ünvanı', INSTA = '@visglobal.azerbaijan';

const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const noBorders = { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none };
const run = (text, o = {}) => new TextRun({ text, font: FONT, size: 21, color: INK, ...o });
const para = (children, o = {}) => new Paragraph({ children: Array.isArray(children) ? children : [children], spacing: { after: 160, line: 300 }, ...o });
const img = (data, wmm, hmm, extra = {}) => new ImageRun({ type: 'png', data, transformation: { width: px(wmm), height: px(hmm) }, ...extra });
const floating = (data, wmm, hmm, xmm, ymm) => img(data, wmm, hmm, { floating: {
  horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, offset: emu(xmm) },
  verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, offset: emu(ymm) },
  behindDocument: true, allowOverlap: true, wrap: { type: TextWrappingType.NONE } } });

// sample letter body: shows the type styles, meant to be overwritten
const body = (dateAlign = AlignmentType.RIGHT) => [
  para(run('Bakı, 22 dekabr 2026', { color: GREY }), { alignment: dateAlign, spacing: { after: 360 } }),
  para(run('Kimə:', { bold: true, size: 19, color: GREEN }), { spacing: { after: 40 } }),
  para(run('Ad Soyad'), { spacing: { after: 0 } }),
  para(run('Təşkilatın adı', { color: GREY }), { spacing: { after: 360 } }),
  para([run('Mövzu: ', { bold: true }), run('məktubun mövzusu')], { spacing: { after: 280 } }),
  para(run('Hörmətli Ad Soyad,')),
  para(run('Məktubun mətnini bu sahəyə yazın. Loqo, ünvan və əlaqə məlumatları başlıqda və altlıqdadır, ona görə mətn uzansa da hər səhifədə avtomatik görünəcək. Başlıq və altlıqdakı məlumatları dəyişmək üçün səhifənin yuxarı və ya aşağı hissəsinə iki dəfə klikləyin.')),
  para(run('Bu blankı sənədlər, arayışlar, rəsmi məktublar və konsulluğa təqdim olunan izahat məktubları üçün istifadə etmək olar.'), { spacing: { after: 480 } }),
  para(run('Hörmətlə,'), { spacing: { after: 560 } }),
  para(run('Ad Soyad', { bold: true }), { spacing: { after: 0 } }),
  para(run('Vəzifə, VISGLOBAL', { color: GREY }), { spacing: { after: 0 } }),
];

// ---------- A: classic ----------
function docA() {
  const headerTable = new Table({
    layout: TableLayoutType.FIXED, width: { size: dxa(170), type: WidthType.DXA }, columnWidths: [dxa(90), dxa(80)], borders: noBorders,
    rows: [new TableRow({ children: [
      new TableCell({ width: { size: dxa(90), type: WidthType.DXA }, borders: noBorders, verticalAlign: VerticalAlign.CENTER,
        children: [new Paragraph({ children: [img(L('visglobal-ufuqi-reng'), 54, 54 * 999 / 3000)] })] }),
      new TableCell({ width: { size: dxa(80), type: WidthType.DXA }, borders: noBorders, verticalAlign: VerticalAlign.CENTER, children: [
        new Paragraph({ alignment: AlignmentType.RIGHT, children: [run('ABŞ · Böyük Britaniya · Şengen', { size: 16, color: BLUE, bold: true })] }),
        new Paragraph({ alignment: AlignmentType.RIGHT, children: [run('Viza müraciətlərinə dəstək', { size: 16, color: GREY })] }),
      ] }),
    ] })],
  });
  const header = new Header({ children: [
    headerTable,
    new Paragraph({ spacing: { before: 120 }, children: [img(A('line-gradient'), 170, .8), floating(A('globe-corner'), 105, 105, 105, 170)] }),
  ] });
  const footer = new Footer({ children: [
    new Paragraph({ spacing: { after: 80 }, children: [img(A('line-gradient'), 170, .8)] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 20 }, children: [run(ADDRESS, { size: 16, color: GREY })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, children: [
      run('Tel: ', { size: 16, color: GREEN, bold: true }), run(PHONE + '   ', { size: 16, color: GREY }),
      run('E-poçt: ', { size: 16, color: GREEN, bold: true }), run(MAIL + '   ', { size: 16, color: GREY }),
      run('Instagram: ', { size: 16, color: GREEN, bold: true }), run(INSTA, { size: 16, color: GREY })] }),
  ] });
  return new Document({
    creator: 'VISGLOBAL', title: 'VISGLOBAL blank',
    styles: { default: { document: { run: { font: FONT, size: 21, color: INK } } } },
    sections: [{ properties: { page: { size: { width: dxa(210), height: dxa(297) },
      margin: { top: dxa(42), bottom: dxa(32), left: dxa(20), right: dxa(20), header: dxa(12), footer: dxa(10) } } },
      headers: { default: header }, footers: { default: footer }, children: body() }],
  });
}

// ---------- B: modern, brand stripe on the left ----------
function docB() {
  const cell = (label, lines, w) => new TableCell({ width: { size: dxa(w), type: WidthType.DXA }, borders: noBorders, children: [
    new Paragraph({ spacing: { after: 30 }, children: [run(label, { size: 14, color: GREEN, bold: true, characterSpacing: 30 })] }),
    ...lines.map(l => new Paragraph({ spacing: { after: 0 }, children: [run(l, { size: 16, color: GREY })] })),
  ] });
  const W = 162; // 210 - 28 - 20
  const header = new Header({ children: [
    new Paragraph({ spacing: { after: 0, line: 20, lineRule: 'exact' }, children: [floating(A('stripe'), 7, 297, 0, 0)] }),
    new Table({ layout: TableLayoutType.FIXED, width: { size: dxa(W), type: WidthType.DXA }, columnWidths: [dxa(100), dxa(62)], borders: noBorders, rows: [new TableRow({ children: [
      new TableCell({ width: { size: dxa(100), type: WidthType.DXA }, borders: noBorders, verticalAlign: VerticalAlign.CENTER,
        children: [new Paragraph({ children: [img(L('visglobal-ufuqi-reng'), 50, 50 * 999 / 3000)] })] }),
      new TableCell({ width: { size: dxa(62), type: WidthType.DXA }, borders: noBorders, verticalAlign: VerticalAlign.CENTER, children: [
        new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 40 }, children: [run('Tarix: ', { size: 16, color: GREEN, bold: true }), run('__.__.20__', { size: 16, color: GREY })] }),
        new Paragraph({ alignment: AlignmentType.RIGHT, children: [run('Nömrə: ', { size: 16, color: GREEN, bold: true }), run('______', { size: 16, color: GREY })] }),
      ] }),
    ] })] }),
  ] });
  const footer = new Footer({ children: [
    new Paragraph({ border: { top: { style: BorderStyle.SINGLE, size: 4, color: 'D5DCE8', space: 8 } }, spacing: { after: 60 }, children: [] }),
    new Table({ layout: TableLayoutType.FIXED, width: { size: dxa(W), type: WidthType.DXA }, columnWidths: [dxa(70), dxa(52), dxa(40)], borders: noBorders, rows: [new TableRow({ children: [
      cell('ÜNVAN', ['Çinar Park Biznes Mərkəzi', 'Ziya Bünyadov prospekti, Bakı'], 70),
      cell('ƏLAQƏ', [PHONE, MAIL], 52),
      cell('INSTAGRAM', [INSTA], 40),
    ] })] }),
  ] });
  return new Document({
    creator: 'VISGLOBAL', title: 'VISGLOBAL blank',
    styles: { default: { document: { run: { font: FONT, size: 21, color: INK } } } },
    sections: [{ properties: { page: { size: { width: dxa(210), height: dxa(297) },
      margin: { top: dxa(40), bottom: dxa(34), left: dxa(28), right: dxa(20), header: dxa(14), footer: dxa(10) } } },
      headers: { default: header }, footers: { default: footer }, children: body(AlignmentType.LEFT) }],
  });
}

(async () => {
  for (const [n, d] of [['A', docA()], ['B', docB()]]) fs.writeFileSync(path.join(OUT, `VISGLOBAL-blank-${n}.docx`), await Packer.toBuffer(d));
  console.log('ok');
})();
