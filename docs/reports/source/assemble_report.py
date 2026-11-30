from pathlib import Path
import json,re
HERE=Path(__file__).resolve().parent
OUT=HERE.parent
STEM="Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN"
COMMIT="f0eaa04089cb1f30ee281dfe84165861cd914af7"
CHUNKS=['front_ch01_04.md','ch05_06_physical.md','ch07_08_map_preplan.md','ch09_twin.md','ch10_14_synthesis.md','appendices_A_D.md','appendices_E_H.md']
def read(p):return json.loads(Path(p).read_text())
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def normalize(t):
    # Keep proper names while making all remaining headings simple and consistent.
    replacements={
      '## 5. Physical-Causal Interpretability: Physics, Observability, and Original Studies':'## 5 Physical-Causal Interpretability',
      '## 6. Physical-Causal-Intervention: Representation and Output':'## 6 Physical-Causal-Intervention Representation and Output',
      '## 7. MAPSCALE and MAPSCALE-RepairSelect':'## 7 MAPSCALE and MAPSCALE-RepairSelect',
      '## 8. PrePlan-RiskFM and PrePlan-Boundary':'## 8 PrePlan-RiskFM and PrePlan-Boundary',
      '## 9. TwinResolve and TwinResolve-ValueRoute':'## 9 TwinResolve and TwinResolve-ValueRoute',
    }
    for a,b in replacements.items():t=t.replace(a,b)
    # Asterisks are not used as emphasis; mathematical syntax remains untouched.
    t=t.replace('\u2014','; ').replace('\u2013','-').replace('\u2011','-').replace('\u00a0',' ')
    t=t.replace(r'r_{\rm ego}',r'r_{\mathrm{ego}}')
    return t

def add_table_captions(t):
    lines=t.splitlines();out=[];n=0;section='Notation and terminology';captions=[];oldmap={};held={}
    i=0
    while i<len(lines):
        line=lines[i]
        if re.match(r'^#{2,4} ',line):section=re.sub(r'^#+\s+(?:\d+(?:\.\d+)*\.?\s+)?','',line).strip()
        if line.startswith('|') and i+1<len(lines) and re.match(r'^\|\s*:?-',lines[i+1]):
            n+=1
            j=len(out)-1
            while j>=0 and not out[j].strip():j-=1
            if j>=0 and re.match(r'^Table \d+\.\s',out[j]):
                m=re.match(r'^Table (\d+)\.\s*(.*)',out[j]);oldmap[int(m[1])]=n;desc=m[2]
                held[f'@@CAPTION{n}@@']=f'Table {n}. {desc}'
                out[j]=f'@@CAPTION{n}@@'
            else:
                desc=section
                held[f'@@CAPTION{n}@@']=f'Table {n}. {desc}'
                out.extend([f'@@CAPTION{n}@@',''])
            captions.append({'number':n,'caption':desc})
            while i<len(lines) and lines[i].startswith('|'):
                out.append(lines[i]);i+=1
            continue
        out.append(line);i+=1
    t='\n'.join(out)+'\n'
    t=re.sub(r'\bTable (\d+)\b',lambda m:'Table '+str(oldmap.get(int(m[1]),int(m[1]))),t)
    for k,v in held.items():t=t.replace(k,v)
    return t,captions

def assemble(raw,cat,fmeta):
    t=normalize(raw)
    t,tcaps=add_table_captions(t)
    fcaps=[]
    def image(m):
        fid=m[1];f=fmeta[fid];n=len(fcaps)+1
        caption=f['caption'];title=f.get('title',fid)
        fcaps.append({'number':n,'id':fid,'title':title,'caption':caption})
        return f'![{title}](figures/{fid}.png){{width=6.85in}}\n\nFigure {n}. {caption}\n'
    t=re.sub(r'\[\[FIGURE:(F\d+)\]\]',image,t)
    used=[]
    def cite(m):
        inner=m[1];ids=re.findall(r'\b(?:S|R|D|P)-[A-Z0-9-]+',inner)
        if not ids:return m[0]
        nums=[]
        for sid in ids:
            if sid not in cat:raise ValueError(('unknown source',sid))
            if sid not in used:used.append(sid)
            nums.append(used.index(sid)+1)
        rest=re.sub(r'\b(?:S|R|D|P)-[A-Z0-9-]+','',inner).strip(' ;,')
        text='['+', '.join(map(str,nums))+']'
        return text+(' ('+rest+')' if rest else '')
    t=re.sub(r'\[([^\[\]\n]*\b(?:S|R|D|P)-[A-Z0-9-]+[^\[\]\n]*)\]',cite,t)
    # Contents use actual chapter anchors. All appendices and references remain part of the file.
    headings=re.findall(r'^## ((?:\d+ |Appendix [A-H] ).*)$',t,re.M)
    contents=['## Contents','']
    for h in headings:
        anchor='chapter-'+h.split()[0] if h[0].isdigit() else 'appendix-'+h.split()[1].lower()
        contents.append(f'- [{h}](#{anchor})')
    contents+=['- [References](#references)','','### Figures','']
    contents += [f"- Figure {x['number']}: {x['title']}" for x in fcaps]
    contents += ['','### Tables','']
    # Short descriptions make the list navigable without duplicating full uncertainty captions.
    contents += [f"- Table {x['number']}: {x['caption'].split('. ')[0]}" for x in tcaps]
    contents+=['']
    t=t.replace('## Notation and terminology','\n'.join(contents)+'\n## Notation and terminology',1)
    refs=['## References {#references}','',
          'Project repository sources below refer to the frozen v0.16.0 baseline, commit '+COMMIT+'. Original reports retain their own dates, titles and identifiers, including the previous project name WorldMechanics. Companion-file paths refer to the report package; external links identify the original publication or official source. Access review date: 30 November 2026.','']
    registry=[]
    for n,sid in enumerate(used,1):
        x=cat[sid];url=x['url_or_package_path'];title=x['title']
        if url.startswith('http'):entry=f'[{n}] [{title}]({url}).'
        else:entry=f'[{n}] {title}. Companion file `{url}`.'
        if x.get('authors'):entry+=' '+(', '.join(x['authors']) if isinstance(x['authors'],list) else str(x['authors']))+'.'
        if x.get('publication'):entry+=' '+str(x['publication'])+'.'
        elif x.get('year'):entry+=' '+str(x['year'])+'.'
        if x.get('path'):entry+=' File `'+x['path']+'`.'
        refs.append(entry);refs.append('')
        registry.append({'number':n,'source_id':sid,**x})
    t=t.replace('## Appendix A Implementation terminology','\n'.join(refs)+'\n## Appendix A Implementation terminology',1)
    # Convert the body hierarchy to Word Heading 1/2/3 while reserving the first title.
    def heading(m):
        hashes,title=m[1],m[2]
        if title=='Physics-Guided Learning and Decision Systems':return '# Physics-Guided Learning and Decision Systems'
        if len(hashes)>=2:
            if re.match(r'^\d+ ',title):title+=' {#chapter-'+title.split()[0]+'}'
            elif title.startswith('Appendix '):title+=' {#appendix-'+title.split()[1].lower()+'}'
            return '#'*(len(hashes)-1)+' '+title
        return m[0]
    t=re.sub(r'^(#{1,4}) (.*)$',heading,t,flags=re.M)
    return t,registry,tcaps,fcaps


def main():
    cat={x['id']:x for x in read(HERE/'reference_catalog.json')['sources']}
    fm={x['id']:x for x in read(HERE/'diagram_metadata.json')['figures']}
    for key,x in read(OUT/'figures/figure_metadata.json')['figures'].items():
        x=dict(x)
        if not re.search(r'\[(?:S|R|D|P)-',x['caption']):
            ids=list(dict.fromkeys(s['citation_id'] for s in x['sources'] if s.get('citation_id')))
            x['caption']+=' ['+'; '.join(ids)+']'
        fm[key]=x
    text,refs,tables,figures=assemble('\n\n'.join((HERE/n).read_text().rstrip() for n in CHUNKS)+'\n',cat,fm)
    (OUT/(STEM+'.md')).write_text(text)
    dump(HERE/'report_sources.json',{'commit':COMMIT,'references':refs})
    dump(HERE/'report_structure.json',{'chapters':14,'appendices':8,'tables':tables,'figures':figures})
    print(json.dumps({'references':len(refs),'tables':len(tables),'figures':len(figures),'words':len(text.split())}))
if __name__=='__main__':main()
