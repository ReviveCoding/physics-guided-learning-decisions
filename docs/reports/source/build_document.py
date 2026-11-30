from pathlib import Path
from io import BytesIO
from copy import deepcopy
import subprocess,os,re,json,hashlib,statistics
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH,WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT=Path(__file__).resolve().parent.parent
WORK=OUT/'build'
STEM='Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN'
WIDTH=7.05
BLACK=RGBColor(0,0,0)

def setfont(style,name,size,bold=None):
    style.font.name=name;style.font.size=Pt(size);style.font.color.rgb=BLACK
    if bold is not None:style.font.bold=bold
    rpr=style.element.get_or_add_rPr();rf=rpr.find(qn('w:rFonts'))
    if rf is None:rf=OxmlElement('w:rFonts');rpr.insert(0,rf)
    for a in ['ascii','hAnsi','eastAsia','cs']:rf.set(qn('w:'+a),name)
    for a in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:
        if qn('w:'+a) in rf.attrib:del rf.attrib[qn('w:'+a)]

def style_doc(d):
    sec=d.sections[0];sec.page_width=Inches(8.5);sec.page_height=Inches(11)
    sec.top_margin=Inches(.69);sec.bottom_margin=Inches(.67)
    sec.left_margin=Inches(.725);sec.right_margin=Inches(.725)
    sec.header_distance=Inches(.28);sec.footer_distance=Inches(.27)
    st=d.styles
    setfont(st['Normal'],'Liberation Serif',11)
    st['Normal'].paragraph_format.line_spacing=1.05
    st['Normal'].paragraph_format.space_after=Pt(5)
    st['Normal'].paragraph_format.widow_control=True
    for name in ['Body Text','First Paragraph']:
        if name in st:
            st[name].paragraph_format.line_spacing=1.05
            st[name].paragraph_format.space_after=Pt(5)
    for name,size in [('Title',29),('Subtitle',15),('Heading 1',18),('Heading 2',13.5),('Heading 3',11.5),('Heading 4',11)]:
        setfont(st[name],'Liberation Sans',size,name not in ['Subtitle'])
        st[name].paragraph_format.space_before=Pt(13 if name!='Title' else 0)
        st[name].paragraph_format.space_after=Pt(7)
        st[name].paragraph_format.keep_with_next=True
    for name in ['Heading 1','Heading 2','Heading 3','Heading 4']:
        st[name].paragraph_format.keep_together=True
    for name in ['Caption','Table Caption','Image Caption']:
        if name in st:
            setfont(st[name],'Liberation Sans',9.5,False)
            st[name].font.italic=False;st[name].paragraph_format.space_before=Pt(5);st[name].paragraph_format.space_after=Pt(5)
    for name in ['Source Code','Verbatim Char']:
        if name in st:
            setfont(st[name],'DejaVu Sans Mono',8.5)
            if name=='Source Code':st[name].paragraph_format.line_spacing=1.0;st[name].paragraph_format.space_after=Pt(1)
    for name in ['List Bullet','List Number','Compact']:
        if name in st:st[name].paragraph_format.space_after=Pt(3);st[name].paragraph_format.line_spacing=1.03
    for name in ['Header','Footer']:
        setfont(st[name],'Liberation Sans',8.5)
    if 'Hyperlink' in st:st['Hyperlink'].font.color.rgb=RGBColor.from_string('24516B')
    settings=d.settings.element
    math=settings.find(qn('m:mathPr'))
    if math is None:math=OxmlElement('m:mathPr');settings.append(math)
    mf=math.find(qn('m:mathFont'))
    if mf is None:mf=OxmlElement('m:mathFont');math.append(mf)
    mf.set(qn('m:val'),'Latin Modern Math')
    uf=settings.find(qn('w:updateFields'))
    if uf is None:uf=OxmlElement('w:updateFields');settings.append(uf)
    uf.set(qn('w:val'),'true')
    return d

def header_footer(d):
    sec=d.sections[0];sec.different_first_page_header_footer=True
    h=sec.header.paragraphs[0];h.text='Physics-Guided Learning and Decision Systems  |  Comprehensive Technical Report';h.style=d.styles['Header']
    f=sec.footer.paragraphs[0];f.style=d.styles['Footer'];f.paragraph_format.tab_stops.add_tab_stop(Inches(WIDTH),WD_ALIGN_PARAGRAPH.RIGHT)
    f.add_run('Evidence baseline v0.16.0');f.add_run('\t')
    f.add_run('Page ')
    field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');f._p.append(field)

def table_style(table):
    table.alignment=WD_TABLE_ALIGNMENT.CENTER;table.autofit=False
    n=len(table.columns)
    texts=[[cell.text for cell in row.cells] for row in table.rows]
    heads=texts[0]
    if n==3 and heads[0] in ['Index','Zero-based columns']:
        proportions=[.09,.29,.62]
    elif n==3 and 'SHA-256' in heads:
        proportions=[.20,.15,.65]
    else:
        scores=[]
        for j in range(n):
            lens=sorted(len(row[j]) for row in texts)
            q=lens[min(len(lens)-1,int(.70*len(lens)))]
            scores.append(max(2.8,min(13,q**.5)))
        tot=sum(scores);proportions=[s/tot for s in scores]
        if n>=4:
            proportions=[max(.10,p) for p in proportions];tot=sum(proportions);proportions=[p/tot for p in proportions]
    widths=[Inches(WIDTH*p) for p in proportions]
    for col,w in zip(table.columns,widths):col.width=w
    for i,row in enumerate(table.rows):
        trpr=row._tr.get_or_add_trPr()
        if i==0:
            rep=trpr.find(qn('w:tblHeader'))
            if rep is None:rep=OxmlElement('w:tblHeader');trpr.append(rep)
            rep.set(qn('w:val'),'true')
        # Row content is short enough to retain as a unit; allow expansion in height.
        nosplit=OxmlElement('w:cantSplit');trpr.append(nosplit)
        for j,cell in enumerate(row.cells):
            cell.width=widths[j];cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            pr=cell._tc.get_or_add_tcPr()
            borders=pr.find(qn('w:tcBorders'))
            if borders is None:borders=OxmlElement('w:tcBorders');pr.append(borders)
            for edge in ['top','left','bottom','right','insideH','insideV']:
                e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
            margin=OxmlElement('w:tcMar')
            for k,v in [('top','65'),('bottom','65'),('left','80'),('right','80')]:
                e=OxmlElement('w:'+k);e.set(qn('w:w'),v);e.set(qn('w:type'),'dxa');margin.append(e)
            pr.append(margin)
            shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E7EEF4' if i==0 else ('F7F8F9' if i%2==0 else 'FFFFFF'));pr.append(shade)
            for p in cell.paragraphs:
                p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(1);p.paragraph_format.line_spacing=1.04
                p.paragraph_format.keep_with_next=False
                txt=p.text.strip()
                p.alignment=WD_ALIGN_PARAGRAPH.CENTER if i==0 or (len(txt)<24 and re.fullmatch(r'[\d\s.,%+−\-/<>=()\[\]Aa²]+',txt)) else WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs:
                    r.font.name='Liberation Sans';r.font.size=Pt(9.25 if n<=5 else 9.0);r.font.color.rgb=BLACK
                    if i==0:r.font.bold=True

def main():
    # Preserve Pandoc's complete native style catalog. An undefined Compact
    # style makes this LibreOffice build flatten table cells into body text.
    default_reference=subprocess.run(['pandoc','--print-default-data-file','reference.docx'],capture_output=True,check=True).stdout
    ref=Document();known={s.style_id for s in ref.styles}
    for style in Document(BytesIO(default_reference)).styles:
        if style.style_id not in known:ref.styles.element.append(deepcopy(style.element))
    style_doc(ref);ref.save(WORK/'reference.docx')
    cmd=['pandoc',str(OUT/(STEM+'.md')),'--from=markdown-implicit_figures+tex_math_single_backslash+tex_math_dollars+pipe_tables+fenced_code_blocks+link_attributes',
         '--to=docx','--standalone','--reference-doc',str(WORK/'reference.docx'),'--resource-path',str(OUT),'-o',str(OUT/(STEM+'.docx'))]
    r=subprocess.run(cmd,capture_output=True,text=True)
    (WORK/'pandoc_stderr.txt').write_text(r.stderr)
    if r.returncode:raise RuntimeError(r.stderr)
    d=Document(OUT/(STEM+'.docx'));style_doc(d);header_footer(d)
    d.core_properties.title='Physics-Guided Learning and Decision Systems Comprehensive Technical Report'
    d.core_properties.subject='Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making'
    d.core_properties.author='Physics-Guided Learning and Decision Systems';d.core_properties.last_modified_by='Physics-Guided Learning and Decision Systems'
    d.core_properties.comments='';d.core_properties.keywords='Physics-Guided Learning and Decision Systems; physical causal intervention; segmentation; planning; information acquisition'
    d.core_properties.revision=1
    ps=d.paragraphs
    compact_evidence_appendix=False
    for i,p in enumerate(ps):
        txt=p.text.strip()
        if p.style.name=='Heading 1':
            compact_evidence_appendix=txt.startswith('Appendix H ')
        if i==0 and txt=='Physics-Guided Learning and Decision Systems':p.style=d.styles['Title'];p.paragraph_format.space_before=Pt(85);p.paragraph_format.space_after=Pt(14)
        elif txt=='Comprehensive Technical Report':p.style=d.styles['Subtitle'];p.paragraph_format.space_after=Pt(14)
        elif txt=='Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making':p.style=d.styles['Subtitle'];p.paragraph_format.space_after=Pt(14)
        elif p.style.name=='Heading 1':
            p.paragraph_format.page_break_before=txt!='Reader guide'
        if re.match(r'^(Table|Figure) \d+\.',txt):
            p.style=d.styles['Caption'];p.paragraph_format.keep_with_next=txt.startswith('Table ')
            p.paragraph_format.keep_together=True
        if p._p.xpath('.//w:drawing'):
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.keep_with_next=True;p.paragraph_format.space_before=Pt(6)
        if re.match(r'^\[\d+\] ',txt):
            p.paragraph_format.line_spacing=1.02;p.paragraph_format.space_after=Pt(6)
            for run in p.runs:run.font.size=Pt(9.5)
        if txt.startswith('SHA-256') or txt.startswith('NPZ SHA-256'):
            p.paragraph_format.keep_together=True
        if compact_evidence_appendix and p.style.name in ['Normal','Body Text','First Paragraph']:
            p.paragraph_format.line_spacing=1.0
            p.paragraph_format.space_after=Pt(4)
    for t in d.tables:table_style(t)
    for rf in d.element.xpath('.//w:rFonts'):
        for a in ['ascii','hAnsi','cs']:
            if rf.get(qn('w:'+a))=='Cambria Math':rf.set(qn('w:'+a),'Latin Modern Math')
    # Alt descriptions are retained for the plots and diagrams.
    for pr in d.element.xpath('.//wp:docPr'):
        name=pr.get('descr') or pr.get('name') or 'Research figure'
        pr.set('descr',name)
    # Repeated reference IDs can be located from the PDF text; headings and content links have native bookmarks.
    d.save(OUT/(STEM+'.docx'))
    stats={'docx':str(OUT/(STEM+'.docx')),'paragraphs':len(d.paragraphs),'tables':len(d.tables),'inline_shapes':len(d.inline_shapes),
           'native_math_nodes':len(d.element.xpath('.//m:oMath')),'page_inches':[8.5,11],'body_font':'Liberation Serif 11 pt',
           'conversion_stderr':r.stderr}
    available={s.style_id for s in d.styles}
    used={x.get(qn('w:val')) for x in d.element.xpath('.//w:pStyle | .//w:rStyle | .//w:tblStyle')}
    stats['undefined_styles']=sorted(used-available)
    if stats['undefined_styles']:raise RuntimeError('Undefined Word styles: '+str(stats['undefined_styles']))
    (WORK/'docx_structure.json').write_text(json.dumps(stats,indent=2)+'\n')
    print(json.dumps(stats,indent=2))

if __name__=='__main__':
    import tempfile
    with tempfile.TemporaryDirectory(prefix='physics_guided_document_') as tmp:
        WORK=Path(tmp)
        main()
