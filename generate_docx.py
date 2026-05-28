"""
Pure-Python .docx generator for PTP CNC Toolings documents.
Uses only Python stdlib (zipfile, re, os) - no external packages needed.
DOCX = ZIP archive containing XML files per OOXML spec.
"""
import zipfile, re, os, textwrap

OUT_DIR = "/projects/sandbox/Murlidj1/Word_Documents"
BASE    = "/projects/sandbox/Murlidj1/ZED_MSME_Documents"

COMPANY = "PTP CNC Toolings Private Limited"
ADDR    = "D-74 & 75, Dutch Industrial Estate, Udyambag, Belagavi - 590008, Karnataka, India"

# ── namespace shortcuts ──────────────────────────────────────────────────────
W  = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R  = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
RI = "http://schemas.openxmlformats.org/package/2006/relationships"

# ── static XML parts ─────────────────────────────────────────────────────────
CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml"  ContentType="application/xml"/>
  <Override PartName="/word/document.xml"
    ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml"
    ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml"
    ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/header1.xml"
    ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
</Types>"""

ROOT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
    Target="word/document.xml"/>
</Relationships>"""

WORD_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles"
    Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings"
    Target="settings.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header"
    Target="header1.xml"/>
</Relationships>"""

SETTINGS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:defaultTabStop w:val="720"/>
  <w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>
</w:settings>"""


# ── styles.xml ───────────────────────────────────────────────────────────────
STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
          xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml">
  <w:docDefaults>
    <w:rPrDefault><w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:sz w:val="22"/><w:szCs w:val="22"/>
    </w:rPr></w:rPrDefault>
    <w:pPrDefault><w:pPr>
      <w:spacing w:after="120" w:line="276" w:lineRule="auto"/>
    </w:pPr></w:pPrDefault>
  </w:docDefaults>

  <w:style w:type="paragraph" w:styleId="Normal" w:default="1">
    <w:name w:val="Normal"/>
    <w:pPr><w:spacing w:after="120"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="22"/></w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="CompanyBanner">
    <w:name w:val="CompanyBanner"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:jc w:val="center"/>
      <w:spacing w:before="0" w:after="0"/>
      <w:shd w:val="clear" w:color="auto" w:fill="1F3864"/>
    </w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/><w:color w:val="FFFFFF"/><w:sz w:val="32"/><w:szCs w:val="32"/>
    </w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="CompanyAddr">
    <w:name w:val="CompanyAddr"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:jc w:val="center"/>
      <w:spacing w:before="0" w:after="80"/>
      <w:shd w:val="clear" w:color="auto" w:fill="2E4E88"/>
    </w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:color w:val="FFFFFF"/><w:sz w:val="18"/><w:szCs w:val="18"/>
    </w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:spacing w:before="240" w:after="120"/>
      <w:shd w:val="clear" w:color="auto" w:fill="D6E4F7"/>
      <w:pBdr>
        <w:bottom w:val="single" w:sz="6" w:space="1" w:color="1F3864"/>
      </w:pBdr>
    </w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/><w:color w:val="1F3864"/><w:sz w:val="28"/><w:szCs w:val="28"/>
    </w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="200" w:after="80"/></w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/><w:color w:val="2E4E88"/><w:sz w:val="24"/><w:szCs w:val="24"/>
    </w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="160" w:after="60"/></w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/><w:color w:val="17375E"/><w:sz w:val="22"/><w:szCs w:val="22"/>
    </w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="Heading4">
    <w:name w:val="heading 4"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="120" w:after="40"/></w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/><w:i/><w:color w:val="17375E"/><w:sz w:val="22"/>
    </w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="TableCell">
    <w:name w:val="TableCell"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:after="60"/></w:pPr>
    <w:rPr><w:sz w:val="20"/></w:rPr>
  </w:style>

  <w:style w:type="paragraph" w:styleId="TableHeader">
    <w:name w:val="TableHeader"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:spacing w:after="60"/>
      <w:shd w:val="clear" w:color="auto" w:fill="1F3864"/>
    </w:pPr>
    <w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="20"/></w:rPr>
  </w:style>

  <w:style w:type="table" w:styleId="TableGrid" w:default="1">
    <w:name w:val="Normal Table"/>
    <w:tblPr>
      <w:tblBorders>
        <w:top    w:val="single" w:sz="4" w:color="AAAAAA"/>
        <w:left   w:val="single" w:sz="4" w:color="AAAAAA"/>
        <w:bottom w:val="single" w:sz="4" w:color="AAAAAA"/>
        <w:right  w:val="single" w:sz="4" w:color="AAAAAA"/>
        <w:insideH w:val="single" w:sz="4" w:color="AAAAAA"/>
        <w:insideV w:val="single" w:sz="4" w:color="AAAAAA"/>
      </w:tblBorders>
    </w:tblPr>
  </w:style>
</w:styles>"""


# ── XML helpers ───────────────────────────────────────────────────────────────
def esc(s):
    """Escape XML special chars."""
    return (s.replace("&", "&amp;")
             .replace("<", "&lt;")
             .replace(">", "&gt;")
             .replace('"', "&quot;"))

def run(text, bold=False, italic=False, color=None, sz=None):
    rpr = ""
    if bold:   rpr += "<w:b/>"
    if italic: rpr += "<w:i/>"
    if color:  rpr += f'<w:color w:val="{color}"/>'
    if sz:     rpr += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    rpr_xml = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
    # preserve leading/trailing spaces
    space = ' xml:space="preserve"' if text != text.strip() else ""
    return f"<w:r>{rpr_xml}<w:t{space}>{esc(text)}</w:t></w:r>"

def para(content_xml, style="Normal", indent=None):
    ppr = f'<w:pStyle w:val="{style}"/>'
    if indent:
        ppr += f'<w:ind w:left="{indent}"/>'
    return f"<w:p><w:pPr>{ppr}</w:pPr>{content_xml}</w:p>"

def hr_para():
    """Horizontal rule paragraph."""
    return """<w:p><w:pPr><w:pBdr>
      <w:bottom w:val="single" w:sz="6" w:space="1" w:color="1F3864"/>
    </w:pBdr></w:pPr></w:p>"""

def bullet_para(text_parts):
    """text_parts: list of (text, bold, italic)"""
    runs = ""
    for txt, b, i in text_parts:
        runs += run(txt, bold=b, italic=i)
    ppr = '<w:pStyle w:val="Normal"/><w:ind w:left="360" w:hanging="360"/>'
    bullet_run = f'<w:r><w:t xml:space="preserve">&#x2022;  </w:t></w:r>'
    return f"<w:p><w:pPr>{ppr}</w:pPr>{bullet_run}{runs}</w:p>"

def code_para(text):
    ppr = '<w:pStyle w:val="Normal"/><w:ind w:left="720"/>'
    rpr = '<w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="18"/></w:rPr>'
    return f'<w:p><w:pPr>{ppr}</w:pPr><w:r>{rpr}<w:t xml:space="preserve">{esc(text)}</w:t></w:r></w:p>'

# ── Table builder ─────────────────────────────────────────────────────────────
def build_table(rows):
    """
    rows: list of lists of strings.
    First row = header (dark blue bg, white bold text).
    """
    if not rows:
        return ""
    ncols = max(len(r) for r in rows)
    # distribute columns evenly in 9000 twips (≈15.75 cm)
    col_w = 9000 // ncols

    xml = '<w:tbl><w:tblPr>'
    xml += '<w:tblStyle w:val="TableGrid"/>'
    xml += '<w:tblW w:w="9000" w:type="dxa"/>'
    xml += '<w:tblLayout w:type="fixed"/>'
    xml += '<w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
    xml += '<w:bottom w:w="80" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar>'
    xml += '</w:tblPr>'
    # grid cols
    xml += '<w:tblGrid>'
    for _ in range(ncols):
        xml += f'<w:gridCol w:w="{col_w}"/>'
    xml += '</w:tblGrid>'

    for ri, row in enumerate(rows):
        is_hdr = (ri == 0)
        xml += '<w:tr>'
        for ci in range(ncols):
            cell_text = row[ci] if ci < len(row) else ""
            fill = "1F3864" if is_hdr else ("EBF3FB" if ri % 2 == 0 else "FFFFFF")
            txt_color = "FFFFFF" if is_hdr else "000000"
            bold_flag = "1" if is_hdr else "0"
            xml += f'<w:tc>'
            xml += f'<w:tcPr><w:tcW w:w="{col_w}" w:type="dxa"/>'
            xml += f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
            xml += f'<w:tcBorders>'
            xml += f'<w:top w:val="single" w:sz="4" w:color="AAAAAA"/>'
            xml += f'<w:left w:val="single" w:sz="4" w:color="AAAAAA"/>'
            xml += f'<w:bottom w:val="single" w:sz="4" w:color="AAAAAA"/>'
            xml += f'<w:right w:val="single" w:sz="4" w:color="AAAAAA"/>'
            xml += f'</w:tcBorders></w:tcPr>'
            xml += f'<w:p><w:pPr><w:spacing w:after="60"/></w:pPr>'
            rpr = f'<w:rPr><w:b w:val="{bold_flag}"/><w:color w:val="{txt_color}"/><w:sz w:val="20"/></w:rPr>'
            xml += f'<w:r>{rpr}<w:t xml:space="preserve">{esc(cell_text)}</w:t></w:r>'
            xml += f'</w:p></w:tc>'
        xml += '</w:tr>'
    xml += '</w:tbl>'
    return xml


# ── Markdown → body XML parser ────────────────────────────────────────────────
def parse_inline(text):
    """Convert inline markdown (**bold**, *italic*, `code`) to run XML."""
    result = ""
    # pattern matches **bold**, *italic*, `code`, or plain text segments
    pattern = re.compile(r'\*\*(.+?)\*\*|\*(.+?)\*|`([^`]+)`|([^*`]+)', re.DOTALL)
    for m in pattern.finditer(text):
        if m.group(1):
            result += run(m.group(1), bold=True)
        elif m.group(2):
            result += run(m.group(2), italic=True)
        elif m.group(3):
            rpr = '<w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="18"/></w:rPr>'
            result += f'<w:r>{rpr}<w:t xml:space="preserve">{esc(m.group(3))}</w:t></w:r>'
        elif m.group(4):
            result += run(m.group(4))
    return result

def parse_table(lines):
    """Parse a markdown pipe-table, return list of row lists."""
    rows = []
    for line in lines:
        if re.match(r'^\s*\|[-:| ]+\|\s*$', line):
            continue  # separator row
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells)
    return rows

def md_to_body_xml(md_text):
    """Convert full markdown string to <w:body> inner XML."""
    lines = md_text.splitlines()
    xml_parts = []
    i = 0
    in_code_block = False
    code_lines = []
    table_lines = []
    in_table = False

    while i < len(lines):
        line = lines[i]

        # ── code fence ──
        if line.strip().startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_lines = []
            else:
                in_code_block = False
                for cl in code_lines:
                    xml_parts.append(code_para(cl))
            i += 1
            continue
        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # ── table detection ──
        if line.strip().startswith('|'):
            table_lines.append(line)
            i += 1
            continue
        else:
            if table_lines:
                rows = parse_table(table_lines)
                if rows:
                    xml_parts.append(build_table(rows))
                table_lines = []

        # ── horizontal rule ──
        if re.match(r'^---+\s*$', line.strip()):
            xml_parts.append(hr_para())
            i += 1
            continue

        # ── headings ──
        h4 = re.match(r'^#### (.+)', line)
        h3 = re.match(r'^### (.+)', line)
        h2 = re.match(r'^## (.+)', line)
        h1 = re.match(r'^# (.+)', line)

        if h1:
            xml_parts.append(para(parse_inline(h1.group(1)), style="Heading1"))
        elif h2:
            xml_parts.append(para(parse_inline(h2.group(1)), style="Heading2"))
        elif h3:
            xml_parts.append(para(parse_inline(h3.group(1)), style="Heading3"))
        elif h4:
            xml_parts.append(para(parse_inline(h4.group(1)), style="Heading4"))

        # ── bullet / numbered list ──
        elif re.match(r'^(\s*)[-*] (.+)', line):
            m = re.match(r'^(\s*)[-*] (.+)', line)
            indent_lvl = len(m.group(1)) // 2
            indent_px = 360 + indent_lvl * 360
            parts_xml = parse_inline(m.group(2))
            ppr = f'<w:pStyle w:val="Normal"/><w:ind w:left="{indent_px + 360}" w:hanging="360"/>'
            bullet_r = '<w:r><w:t xml:space="preserve">&#x2022;  </w:t></w:r>'
            xml_parts.append(f"<w:p><w:pPr>{ppr}</w:pPr>{bullet_r}{parts_xml}</w:p>")

        elif re.match(r'^\d+\. (.+)', line):
            m = re.match(r'^(\d+)\. (.+)', line)
            num = m.group(1)
            ppr = '<w:pStyle w:val="Normal"/><w:ind w:left="720" w:hanging="360"/>'
            num_r = f'<w:r><w:t xml:space="preserve">{esc(num)}.  </w:t></w:r>'
            xml_parts.append(f"<w:p><w:pPr>{ppr}</w:pPr>{num_r}{parse_inline(m.group(2))}</w:p>")

        # ── empty line ──
        elif line.strip() == '':
            xml_parts.append('<w:p/>')

        # ── normal paragraph ──
        else:
            xml_parts.append(para(parse_inline(line)))

        i += 1

    # flush any trailing table
    if table_lines:
        rows = parse_table(table_lines)
        if rows:
            xml_parts.append(build_table(rows))

    return "\n".join(xml_parts)


# ── Company header (runs on every page via word/header1.xml) ─────────────────
def make_header_xml():
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:p>
    <w:pPr>
      <w:pStyle w:val="Normal"/>
      <w:jc w:val="center"/>
      <w:spacing w:before="0" w:after="0"/>
      <w:shd w:val="clear" w:color="auto" w:fill="1F3864"/>
    </w:pPr>
    <w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="28"/><w:szCs w:val="28"/>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
    </w:rPr><w:t>{esc(COMPANY)}</w:t></w:r>
  </w:p>
  <w:p>
    <w:pPr>
      <w:pStyle w:val="Normal"/>
      <w:jc w:val="center"/>
      <w:spacing w:before="0" w:after="80"/>
      <w:shd w:val="clear" w:color="auto" w:fill="2E4E88"/>
    </w:pPr>
    <w:r><w:rPr><w:color w:val="FFFFFF"/><w:sz w:val="18"/><w:szCs w:val="18"/>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
    </w:rPr><w:t>{esc(ADDR)}</w:t></w:r>
  </w:p>
</w:hdr>"""

# ── Document body wrapper ─────────────────────────────────────────────────────
def make_document_xml(body_inner_xml):
    sect = """<w:sectPr>
      <w:headerReference w:type="default" r:id="rId3"
        xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>
      <w:pgMar w:top="1440" w:right="1080" w:bottom="1080" w:left="1080"
               w:header="720" w:footer="0" w:gutter="0"/>
      <w:pgSz w:w="12240" w:h="15840"/>
    </w:sectPr>"""
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:body>
{body_inner_xml}
{sect}
  </w:body>
</w:document>"""

# ── .docx file writer ─────────────────────────────────────────────────────────
def write_docx(out_path, body_inner_xml):
    with zipfile.ZipFile(out_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml",  CONTENT_TYPES)
        zf.writestr("_rels/.rels",           ROOT_RELS)
        zf.writestr("word/_rels/document.xml.rels", WORD_RELS)
        zf.writestr("word/styles.xml",       STYLES)
        zf.writestr("word/settings.xml",     SETTINGS)
        zf.writestr("word/header1.xml",      make_header_xml())
        zf.writestr("word/document.xml",     make_document_xml(body_inner_xml))
    print(f"  ✓  {os.path.basename(out_path)}")

# ── Document manifest ─────────────────────────────────────────────────────────
DOCS = [
    ("01_ZED_MSME_Assessment_and_Certification.docx",
     f"{BASE}/01_ZED_Assessment_Document.md"),
    ("02_MSME_Enterprise_Assessment_Document.docx",
     f"{BASE}/02_MSME_Assessment_Document.md"),
    ("03_SOP_Quality_Management_System.docx",
     f"{BASE}/SOPs/SOP_01_Quality_Management.md"),
    ("04_SOP_Manufacturing_Process_Control.docx",
     f"{BASE}/SOPs/SOP_02_Manufacturing_Process.md"),
    ("05_SOP_Workplace_Safety.docx",
     f"{BASE}/SOPs/SOP_03_Workplace_Safety.md"),
    ("06_SOP_Environmental_Management.docx",
     f"{BASE}/SOPs/SOP_04_Environmental_Management.md"),
    ("07_SOP_Raw_Material_Supply_Chain.docx",
     f"{BASE}/SOPs/SOP_05_Raw_Material_Supply_Chain.md"),
]

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print(f"\nGenerating Word documents into: {OUT_DIR}\n")
    for filename, md_path in DOCS:
        with open(md_path, encoding="utf-8") as f:
            md = f.read()
        body_xml = md_to_body_xml(md)
        write_docx(os.path.join(OUT_DIR, filename), body_xml)
    print(f"\nDone! {len(DOCS)} documents created.")

if __name__ == "__main__":
    main()
