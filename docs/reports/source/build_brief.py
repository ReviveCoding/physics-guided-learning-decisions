from pathlib import Path
import json,hashlib,re,copy
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

WORK=Path(__file__).resolve().parent
OUT=WORK.parent
STEM='Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN'
BLACK=RGBColor(0,0,0)

def setfont(style,size,bold=False):
    style.font.name='Liberation Sans';style.font.size=Pt(size);style.font.bold=bold;style.font.color.rgb=BLACK
    fonts=style.element.get_or_add_rPr().find(qn('w:rFonts'))
    if fonts is None:fonts=OxmlElement('w:rFonts');style.element.rPr.append(fonts)
    for k in ['ascii','hAnsi','eastAsia','cs']:fonts.set(qn('w:'+k),'Liberation Sans')
    for k in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:
        if qn('w:'+k) in fonts.attrib:del fonts.attrib[qn('w:'+k)]

def hyperlink(p,label,url):
    rel=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=OxmlElement('w:hyperlink');h.set(qn('r:id'),rel)
    r=OxmlElement('w:r');pr=OxmlElement('w:rPr')
    f=OxmlElement('w:rFonts');f.set(qn('w:ascii'),'Liberation Sans');f.set(qn('w:hAnsi'),'Liberation Sans');pr.append(f)
    color=OxmlElement('w:color');color.set(qn('w:val'),'24516B');pr.append(color)
    r.append(pr);t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);p._p.append(h)

def table(doc,headers,rows,widths):
    t=doc.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
    for j,v in enumerate(headers):t.rows[0].cells[j].text=v
    for vals in rows:
        cells=t.add_row().cells
        for j,v in enumerate(vals):cells[j].text=v
    for j,w in enumerate(widths):t.columns[j].width=Inches(w)
    for i,row in enumerate(t.rows):
        trpr=row._tr.get_or_add_trPr();n=OxmlElement('w:cantSplit');trpr.append(n)
        if i==0:
            repeat=OxmlElement('w:tblHeader');repeat.set(qn('w:val'),'true');trpr.append(repeat)
        for j,c in enumerate(row.cells):
            c.width=Inches(widths[j]);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            pr=c._tc.get_or_add_tcPr();mar=OxmlElement('w:tcMar')
            for k,v in [('top','75'),('bottom','75'),('left','90'),('right','90')]:
                e=OxmlElement('w:'+k);e.set(qn('w:w'),v);e.set(qn('w:type'),'dxa');mar.append(e)
            pr.append(mar);bo=OxmlElement('w:tcBorders')
            for k in ['top','left','bottom','right','insideH','insideV']:
                e=OxmlElement('w:'+k);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');bo.append(e)
            pr.append(bo);sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E8EEF3' if i==0 else ('F8F9FA' if i%2==0 else 'FFFFFF'));pr.append(sh)
            for p in c.paragraphs:
                p.paragraph_format.line_spacing=1.04;p.paragraph_format.space_after=Pt(1);p.paragraph_format.space_before=Pt(1)
                p.paragraph_format.keep_with_next=False
                for r in p.runs:r.font.name='Liberation Sans';r.font.size=Pt(9.75);r.font.color.rgb=BLACK;r.font.bold=i==0
    return t

def bullet(doc,b):
    h=doc.add_heading(b['id']+' '+b['heading'],level=2)
    h.paragraph_format.space_before=Pt(10);h.paragraph_format.space_after=Pt(5)
    p=doc.add_paragraph(b['text'])
    p.paragraph_format.keep_together=True;p.paragraph_format.keep_with_next=True;p.paragraph_format.space_after=Pt(4)
    p=doc.add_paragraph('Keywords: '+'; '.join(b['keywords'])+'.')
    p.paragraph_format.keep_together=True;p.paragraph_format.space_after=Pt(8);p.paragraph_format.line_spacing=1.02
    for r in p.runs:r.font.size=Pt(9.5)

def main():
    x=json.loads((WORK/'brief_content.json').read_text())
    OUT.mkdir(parents=True,exist_ok=True)
    d=Document();s=d.sections[0]
    s.page_width=Inches(8.5);s.page_height=Inches(11)
    s.top_margin=Inches(.65);s.bottom_margin=Inches(.62);s.left_margin=Inches(.70);s.right_margin=Inches(.70)
    s.header_distance=Inches(.25);s.footer_distance=Inches(.27)
    for n,size,bold in [('Normal',11,False),('Title',23,True),('Subtitle',12,False),('Heading 1',14,True),('Heading 2',11.5,True),('Footer',8.5,False)]:
        setfont(d.styles[n],size,bold)
    normal=d.styles['Normal'].paragraph_format;normal.line_spacing=1.08;normal.space_after=Pt(6);normal.widow_control=True
    for n in ['Heading 1','Heading 2']:
        pf=d.styles[n].paragraph_format;pf.keep_with_next=True;pf.keep_together=True;pf.space_before=Pt(13);pf.space_after=Pt(7)
    foot=s.footer.paragraphs[0];foot.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    foot.add_run('Physics-Guided Learning and Decision Systems | Resume Brief | ')
    fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');foot._p.append(fld)
    d.add_paragraph(x['title'],style='Title')
    p=d.add_paragraph(x['subtitle'],style='Subtitle');p.paragraph_format.space_after=Pt(6)
    p=d.add_paragraph(x['byline'],style='Subtitle');p.paragraph_format.space_after=Pt(12)
    d.add_heading('A Project Overview',level=1)
    for t in x['overview']:d.add_paragraph(t)
    d.add_heading('B Suggested Representative Resume Bullets',level=1)
    for b in x['representative_bullets']:bullet(d,b)
    h=d.add_heading('C Resume Bullet Options',level=1);h.paragraph_format.page_break_before=True
    for b in x['bullet_options']:bullet(d,b)
    h=d.add_heading('D Technical Skills and Applied Capabilities',level=1);h.paragraph_format.page_break_before=True
    for group in x['skills']:
        d.add_heading(group['category'],level=2)
        table(d,['Skill or Technology','Application in the Project'],[(r['skill'],r['application']) for r in group['items']],[2.35,4.75])
    d.add_heading('E Resume Skills Summary',level=1)
    for r in x['skills_summary']:
        p=d.add_paragraph();p.add_run(r['label']+': ').bold=True;p.add_run(r['text'])
        p.paragraph_format.keep_together=True
    h=d.add_heading('F Source References',level=1);h.paragraph_format.page_break_before=True
    p=d.add_paragraph();hyperlink(p,x['primary_source']['label'],x['primary_source']['url']);p.add_run(x['primary_source']['description'])
    for ref in x['references']:
        p=d.add_paragraph(ref['id']+' '+ref['coverage']+'. '+ref['location'])
        p.paragraph_format.keep_together=True;p.paragraph_format.space_after=Pt(6)
        for run in p.runs:run.font.size=Pt(10)
    d.core_properties.title=x['title']+' Resume Brief';d.core_properties.author='Jinwoo Bae'
    d.core_properties.subject=x['subtitle']
    d.core_properties.keywords='Physics-Guided Learning and Decision Systems, resume, physical modeling, forecasting, computer vision, evaluation, reproducibility'
    d.core_properties.comments='';d.core_properties.last_modified_by='Jinwoo Bae'
    from datetime import datetime,timezone
    d.core_properties.created=datetime(2026,11,30,tzinfo=timezone.utc)
    d.core_properties.modified=datetime.now(timezone.utc)
    d.save(OUT/(STEM+'.docx'))
    lines=['# '+x['title'],'',x['subtitle'],'',x['byline'],'','## A Project Overview','',*sum(([v,''] for v in x['overview']),[]),'## B Suggested Representative Resume Bullets','']
    for sec,bs in [('B',x['representative_bullets']),('C',x['bullet_options'])]:
        if sec=='C':lines.extend(['## C Resume Bullet Options',''])
        for b in bs:lines.extend(['### '+b['id']+' '+b['heading'],'',b['text'],'','Keywords: '+'; '.join(b['keywords'])+'.',''])
    lines.extend(['## D Technical Skills and Applied Capabilities',''])
    for group in x['skills']:
        lines.extend(['### '+group['category'],'','| Skill or Technology | Application in the Project |','|---|---|'])
        for r in group['items']:lines.append('| '+r['skill']+' | '+r['application']+' |')
        lines.append('')
    lines.extend(['## E Resume Skills Summary',''])
    for r in x['skills_summary']:lines.extend([r['label']+': '+r['text'],''])
    lines.extend(['## F Source References','',f"[{x['primary_source']['label']}]({x['primary_source']['url']})"+x['primary_source']['description'],''])
    for r in x['references']:lines.extend([r['id']+' '+r['coverage']+'. '+r['location'],''])
    (OUT/(STEM+'.md')).write_text('\n'.join(lines))
    nskills=sum(len(g['items']) for g in x['skills'])
    print(json.dumps({'representative_bullets':len(x['representative_bullets']),'additional_options':len(x['bullet_options']),'skill_categories':len(x['skills']),'skill_rows':nskills,'words':len(' '.join(lines).split()),'output':str(OUT)},indent=2))

if __name__=='__main__':main()
