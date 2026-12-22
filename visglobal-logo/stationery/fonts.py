"""Make Inter TrueType files and embed them in the Word and PowerPoint files, so they look right
on a computer without Inter installed. Inter is under the SIL Open Font License (embedding allowed, fsType 0).
python3 fonts.py   (run after blank.js and vizitka.py)"""
import io, os, re, uuid, zipfile, shutil
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, FDIR = os.path.join(HERE, 'out'), os.path.join(HERE, 'out', 'srift')
SRC = '/usr/share/fonts/opentype/inter/Inter-{}.otf'
STYLES = ['Regular', 'Bold']


def otf2ttf(src, dst):
    f = TTFont(src)
    gs = f.getGlyphSet()
    glyf, order = {}, f.getGlyphOrder()
    for name in order:
        pen = TTGlyphPen(gs)
        gs[name].draw(Cu2QuPen(pen, 1.0, reverse_direction=True))
        glyf[name] = pen.glyph()
    f['loca'] = newTable('loca')
    f['glyf'] = g = newTable('glyf')
    g.glyphOrder, g.glyphs = order, glyf
    del f['CFF ']
    if 'VORG' in f: del f['VORG']
    f['maxp'] = m = newTable('maxp')
    m.tableVersion = 0x00010000
    for k in ('maxZones', 'maxTwilightPoints', 'maxStorage', 'maxFunctionDefs', 'maxInstructionDefs',
              'maxStackElements', 'maxSizeOfInstructions', 'maxComponentElements'):
        setattr(m, k, 0)
    m.maxZones = 1
    f['head'].glyphDataFormat = 0
    f['post'].formatType = 2.0
    f['post'].extraNames, f['post'].mapping = [], {}
    f['post'].glyphOrder = order
    f.sfntVersion = '\x00\x01\x00\x00'
    f.save(dst)


def ttf(style):
    return os.path.join(FDIR, f'Inter-{style}.ttf')


def rewrite(path, edit):
    """edit(dict name->bytes) mutates the parts; zip is rewritten without folder entries."""
    with zipfile.ZipFile(path) as z:
        parts = {i.filename: z.read(i) for i in z.infolist() if not i.filename.endswith('/')}
    edit(parts)
    tmp = path + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', parts.pop('[Content_Types].xml'))
        for k, v in parts.items(): z.writestr(k, v)
    shutil.move(tmp, path)


def add_default(ct, ext, mime):
    s = ct.decode()
    if f'Extension="{ext}"' not in s:
        s = s.replace('<Default ', f'<Default Extension="{ext}" ContentType="{mime}"/><Default ', 1)
    return s.encode()


def embed_docx(path):
    def edit(p):
        p['[Content_Types].xml'] = add_default(p['[Content_Types].xml'], 'odttf', 'application/vnd.openxmlformats-officedocument.obfuscatedFont')
        rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
        tags = ''
        for i, st in enumerate(STYLES, 1):
            key = '{' + str(uuid.uuid4()).upper() + '}'
            kb = bytes.fromhex(key.strip('{}').replace('-', ''))[::-1]
            data = bytearray(open(ttf(st), 'rb').read())
            for j in range(32): data[j] ^= kb[j % 16]
            p[f'word/fonts/font{i}.odttf'] = bytes(data)
            rels.append(f'<Relationship Id="rIdF{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" Target="fonts/font{i}.odttf"/>')
            tags += f'<w:embed{st} r:id="rIdF{i}" w:fontKey="{key}"/>'
        p['word/_rels/fontTable.xml.rels'] = (''.join(rels) + '</Relationships>').encode()
        ft = p['word/fontTable.xml'].decode()
        if 'xmlns:r=' not in ft:
            ft = ft.replace('<w:fonts ', '<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
        font = f'<w:font w:name="Inter"><w:charset w:val="00"/><w:family w:val="swiss"/><w:pitch w:val="variable"/>{tags}</w:font>'
        ft = re.sub(r'<w:font w:name="Inter">.*?</w:font>|<w:font w:name="Inter"/>', '', ft, flags=re.S)
        ft = re.sub(r'(<w:fonts\b[^>]*?)\s*/>\s*$', r'\1></w:fonts>', ft)
        p['word/fontTable.xml'] = ft.replace('</w:fonts>', font + '</w:fonts>').encode()
        st = p['word/settings.xml'].decode()
        if 'embedTrueTypeFonts' not in st:
            # schema order: ... displayBackgroundShape, printPostScriptOverText, ..., embedTrueTypeFonts
            if '<w:displayBackgroundShape/>' in st:
                st = st.replace('<w:displayBackgroundShape/>', '<w:displayBackgroundShape/><w:embedTrueTypeFonts/>', 1)
            else:
                st = re.sub(r'(<w:settings[^>]*>)', r'\1<w:embedTrueTypeFonts/>', st, count=1)
        p['word/settings.xml'] = st.encode()
    rewrite(path, edit)


def embed_pptx(path):
    def edit(p):
        p['[Content_Types].xml'] = add_default(p['[Content_Types].xml'], 'fntdata', 'application/x-fontdata')
        rels = p['ppt/_rels/presentation.xml.rels'].decode()
        refs = ''
        for i, st in enumerate(STYLES, 1):
            p[f'ppt/fonts/font{i}.fntdata'] = open(ttf(st), 'rb').read()
            rels = rels.replace('</Relationships>', f'<Relationship Id="rIdF{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" Target="fonts/font{i}.fntdata"/></Relationships>')
            refs += f'<p:{st.lower()} r:id="rIdF{i}"/>'
        p['ppt/_rels/presentation.xml.rels'] = rels.encode()
        pr = p['ppt/presentation.xml'].decode()
        lst = f'<p:embeddedFontLst><p:embeddedFont><p:font typeface="Inter" pitchFamily="2" charset="0"/>{refs}</p:embeddedFont></p:embeddedFontLst>'
        pr = re.sub(r'(</p:notesSz>|<p:notesSz[^>]*/>)', r'\1' + lst, pr, count=1)
        pr = pr.replace('<p:presentation ', '<p:presentation embedTrueTypeFonts="1" ', 1).replace(' saveSubsetFonts="1"', '')
        p['ppt/presentation.xml'] = pr.encode()
    rewrite(path, edit)


os.makedirs(FDIR, exist_ok=True)
for st in STYLES: otf2ttf(SRC.format(st), ttf(st))
shutil.copy('/usr/share/doc/fonts-inter/copyright', os.path.join(FDIR, 'LISENZIYA-OFL.txt'))
for n in ('A', 'B'):
    embed_docx(os.path.join(OUT, f'VISGLOBAL-blank-{n}.docx'))
    embed_pptx(os.path.join(OUT, f'VISGLOBAL-vizitka-{n}.pptx'))
print('ok')
