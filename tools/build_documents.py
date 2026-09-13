"""Build editable Word and print PDF manuscripts from a shared content model."""
import sys
sys.path.insert(0,'/tmp/research-paper-build-deps')
from pathlib import Path
import json,re,html,copy,math
from PIL import Image as PILImage,ImageOps,ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph,Table,TableStyle
from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH,WD_BREAK,WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from manuscript_content import *

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'manuscript';OUT.mkdir(exist_ok=True)
FONTDIR=Path('/System/Library/Fonts/Supplemental')
for tag,file in [('Arial','Arial.ttf'),('Arial-Bold','Arial Bold.ttf'),('Arial-Italic','Arial Italic.ttf')]:
    pdfmetrics.registerFont(TTFont(tag,str(FONTDIR/file)))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-Bold')
PW,PH=A4; M=44; W=PW-2*M;TOP=PH-53;BOTTOM=47;MAXH=TOP-BOTTOM
INK=colors.HexColor('#172e37');ACCENT=colors.HexColor('#2c6879');PALE=colors.HexColor('#edf4f5')
RAW=json.loads((ROOT/'sources/bibliography/resolved_references.json').read_text())
METADATA={r['doi'].lower():r for r in RAW if r['title']}

def clean(s):return html.unescape(re.sub('<[^>]+>','',str(s)))
def cite_record(r):
    names=[]
    for a in r['authors'][:6]:
        family=a.get('family',a.get('name',''))
        if family.isupper():family=family.title()
        initials=''.join(s[0] for s in re.findall(r'[^\W\d_]+',a.get('given',''),re.UNICODE))
        names.append((family+' '+initials).strip())
    if len(r['authors'])>6:names.append('et al')
    year=r['published'].get('date-parts',[[None]])[0][0]
    tail=str(year or '[year to verify]')
    if r.get('volume'):tail+=';'+r['volume']
    if r.get('issue'):tail+='('+r['issue']+')'
    if r.get('page') or r.get('article_number'):tail+=':'+str(r.get('page') or r.get('article_number'))
    return clean(', '.join(names)+'. '+r['title'][0]+'. '+', '.join(r['journal'])+'. '+tail+'.'), 'https://doi.org/'+r['doi']

REFERENCES={}
for key,doi in KEYS.items():
    if doi.lower() not in METADATA:raise ValueError('Missing verified DOI: '+doi)
    REFERENCES[key]=cite_record(METADATA[doi.lower()])
REFERENCES.update(EXTRA_REFS)
CITATIONS={}
def citations(text):
    def sub(m):
        nums=[]
        for key in m.group(1).split(';'):
            if key not in REFERENCES:raise KeyError('Unresolved reference '+key)
            if key not in CITATIONS:CITATIONS[key]=len(CITATIONS)+1
            nums.append(str(CITATIONS[key]))
        return '['+', '.join(nums)+']'
    return re.sub(r'\[@([^]]+)\]',sub,text)

def resolve(blocks):
    for b in blocks:
        for key in ('text','title','caption','note'):
            if key in b:b[key]=citations(b[key])
        if b['type']=='columns':resolve(b['left']);resolve(b['right'])
pages=copy.deepcopy(PAGES)
for page in pages:resolve(page['blocks'])

def style(kind='p',scale=1):
    base={'p':(10,13.1,'Arial'), 'h':(12,15,'Arial-Bold'),
          'small':(8.5,10.8,'Arial'),'equation':(10,14,'Arial-Bold'),
          'ref':(8.5,10.8,'Arial'),'title':(23,27,'Arial-Bold'),
          'subtitle':(11.5,15,'Arial'),'author':(10,13,'Arial'),
          'label':(8.5,11,'Arial-Bold')}.get(kind,(10,13.1,'Arial'))
    return ParagraphStyle(kind,fontName=base[2],fontSize=base[0]*scale,leading=base[1]*scale,
                          textColor=ACCENT if kind in ('h','label') else INK,
                          spaceAfter=0,allowWidows=0,allowOrphans=0,
                          splitLongWords=True,alignment=0)
def par(text,kind='p',scale=1):
    markup=html.escape(text).replace('\n','<br/>')
    markup=re.sub(r'(https?://[^\s<]+)',lambda m:f'<link href="{m.group(1)}" color="#2c6879">{m.group(1)}</link>',markup)
    return Paragraph(markup,style(kind,scale))

def data_table(b,width,scale):
    fractions=b.get('widths') or [1/len(b['headers'])]*len(b['headers'])
    data=[[par(str(v),'small',scale) for v in b['headers']]]+[[par(str(v),'small',scale) for v in row] for row in b['rows']]
    tb=Table(data,colWidths=[width*x for x in fractions],hAlign='LEFT')
    tb.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),PALE),
        ('LINEABOVE',(0,0),(-1,0),.8,ACCENT),('LINEBELOW',(0,0),(-1,0),.6,ACCENT),
        ('LINEBELOW',(0,-1),(-1,-1),.6,ACCENT),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f7f9fa')]),
        ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    return tb

def draw_blocks(c,blocks,x,y,width,scale=1,image_scale=1):
    start=y
    for b in blocks:
        kind=b['type']
        if kind=='columns':
            gap=16;ratios=b.get('ratios',[.5,.5]);widths=[(width-gap)*r for r in ratios]
            hl=draw_blocks(c,b['left'],x,y,widths[0],scale,image_scale)
            hr=draw_blocks(c,b['right'],x+widths[0]+gap,y,widths[1],scale,image_scale)
            y-=max(hl,hr)+8
        elif kind=='image':
            path=ROOT/'figures'/b['path'] if not b['path'].startswith('sources/') else ROOT/b['path']
            with PILImage.open(path) as im:iw,ih=im.size
            factor=min(width/iw,b['max_height']*image_scale/ih)
            dw,dh=iw*factor,ih*factor
            if c:c.drawImage(str(path),x+(width-dw)/2,y-dh,width=dw,height=dh,preserveAspectRatio=True,mask='auto')
            y-=dh+6
            pp=par(b['caption'],'small',scale);_,hh=pp.wrap(width,10000)
            if c:pp.drawOn(c,x,y-hh)
            y-=hh+11
        elif kind=='table':
            pp=par(b['title'],'small',scale);_,hh=pp.wrap(width,10000)
            if c:pp.drawOn(c,x,y-hh)
            y-=hh+5
            tb=data_table(b,width,scale);_,hh=tb.wrap(width,10000)
            if c:tb.drawOn(c,x,y-hh)
            y-=hh+5
            if b.get('note'):
                pp=par(b['note'],'small',scale);_,hh=pp.wrap(width,10000)
                if c:pp.drawOn(c,x,y-hh)
                y-=hh+5
            y-=7
        else:
            pp=par(b['text'],kind,scale);_,hh=pp.wrap(width,10000)
            if c:pp.drawOn(c,x,y-hh)
            y-=hh+({'h':8,'title':10,'label':6,'ref':8}.get(kind,7))*scale
    return start-y

def fit_page(page):
    for scale,imgscale in [(1,1),(.97,.95),(.94,.9),(.91,.85),(.89,.78)]:
        used=draw_blocks(None,page['blocks'],M,TOP,W,scale,imgscale)
        if used<=MAXH-8:
            page['scale'],page['image_scale'],page['used_height']=scale,imgscale,used
            return
    raise ValueError(f"Page overflow: {page['label']}: {used:.1f} > {MAXH}")

front={'label':'Research article','blocks':[
 {'type':'label','text':'RESEARCH ARTICLE  |  AUTHOR REVIEW MANUSCRIPT'},
 {'type':'title','text':TITLE},{'type':'subtitle','text':SUBTITLE},
 {'type':'author','text':AUTHORS},{'type':'author','text':AFFILIATIONS},
 {'type':'columns','ratios':[.29,.71],
  'left':[h('Study focus'),p('ER and PR quantification\nPrototype Allred scoring\nHER2 tile classification'),
          h('Study material'),p('75 breast cancer WSIs described in the study records.\n40× digitization.\nHyderabad, India.'),
          h('Platform'),p('Upload · Annotation\nDetection · Scoring\nInteractive reporting'),
          h('Version'),small('Prepared 10 September 2026.\nFinal experimental details pending.'),
          h('Keywords'),small(KEYWORDS)],
  'right':[h('Abstract')]+[p(label+'. '+text) for label,text in ABSTRACT]},
 ]}

def reference_pages(blocks,title='References'):
    result=[];i=0
    while i<len(blocks):
        cols=[]
        for k in range(2):
            chunk=[]
            while i<len(blocks):
                trial=chunk+[blocks[i]]
                if draw_blocks(None,trial,0,0,(W-16)/2) > MAXH-46:
                    break
                chunk=trial;i+=1
            cols.append(chunk)
        result.append({'label':title,'blocks':[h(title),columns(*cols)]})
    return result

refblocks=[]
for key,num in CITATIONS.items():
    text,url=REFERENCES[key]
    refblocks.append({'type':'ref','text':f'{num}. {text}\n{url}'})
main_pages=[front]+pages+reference_pages(refblocks)

def shade(cell,color):
    pr=cell._tc.get_or_add_tcPr();el=OxmlElement('w:shd');el.set(qn('w:fill'),color);pr.append(el)
def no_borders(table):
    pr=table._tbl.tblPr;b=OxmlElement('w:tblBorders')
    for side in ('top','left','bottom','right','insideH','insideV'):
        e=OxmlElement('w:'+side);e.set(qn('w:val'),'nil');b.append(e)
    pr.append(b)
def margins_cell(cell,val=0):
    pr=cell._tc.get_or_add_tcPr();m=OxmlElement('w:tcMar')
    for side in ('top','left','bottom','right'):
        e=OxmlElement('w:'+side);e.set(qn('w:w'),str(val));e.set(qn('w:type'),'dxa');m.append(e)
    pr.append(m)
def word_p(parent,text,kind,scale,after=None):
    para=parent.add_paragraph()
    if kind=='h':para.style='Heading 1'
    st=style(kind,scale)
    pf=para.paragraph_format;pf.space_before=Pt(0)
    pf.space_after=Pt(after if after is not None else {'h':8,'title':10,'label':6,'ref':8}.get(kind,7)*scale)
    pf.line_spacing_rule=WD_LINE_SPACING.EXACTLY;pf.line_spacing=Pt(st.leading)
    pf.widow_control=False;pf.keep_together=True;pf.keep_with_next=(kind in ('h','label','title'))
    for part in re.split(r'(https?://[^\s]+)',text):
        if part.startswith(('https://','http://')):
            rel=para.part.relate_to(part,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
            link=OxmlElement('w:hyperlink');link.set(qn('r:id'),rel)
            run=OxmlElement('w:r');pr=OxmlElement('w:rPr')
            col=OxmlElement('w:color');col.set(qn('w:val'),'2C6879');pr.append(col)
            sz=OxmlElement('w:sz');sz.set(qn('w:val'),str(round(st.fontSize*2)));pr.append(sz)
            fonts=OxmlElement('w:rFonts');fonts.set(qn('w:ascii'),'Arial');fonts.set(qn('w:hAnsi'),'Arial');pr.append(fonts)
            run.append(pr);t=OxmlElement('w:t');t.text=part;run.append(t);link.append(run);para._p.append(link)
        else:
            run=para.add_run(part);run.font.name='Arial';run.font.size=Pt(st.fontSize)
            run.bold=kind in ('h','label','title','equation')
            run.font.color.rgb=RGBColor.from_string('2C6879' if kind in ('h','label') else '172E37')
    return para
def remove_initial(cell):
    p=cell.paragraphs[0]
    p._element.getparent().remove(p._element)
def word_blocks(parent,blocks,width,scale=1,image_scale=1):
    for b in blocks:
        kind=b['type']
        if kind=='columns':
            fractions=b.get('ratios',[.5,.5]); widths=[(width-16)*fractions[0],16,(width-16)*fractions[1]]
            tb=parent.add_table(rows=1,cols=3);tb.autofit=False;tb.alignment=WD_TABLE_ALIGNMENT.LEFT;no_borders(tb)
            for c,w in zip(tb.columns,widths):c.width=Pt(w)
            for i,cell in enumerate(tb.rows[0].cells):
                cell.width=Pt(widths[i]);margins_cell(cell);cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
            for i,key in [(0,'left'),(2,'right')]:
                remove_initial(tb.cell(0,i));word_blocks(tb.cell(0,i),b[key],widths[i],scale,image_scale)
            word_p(parent,'','small',1,after=0).paragraph_format.line_spacing=Pt(3)
        elif kind=='table':
            word_p(parent,b['title'],'small',scale,after=5)
            tb=parent.add_table(rows=1,cols=len(b['headers']));tb.autofit=False
            fractions=b.get('widths') or [1/len(b['headers'])]*len(b['headers'])
            for col,frac in zip(tb.columns,fractions):col.width=Pt(width*frac)
            for rownum,rowdata in enumerate([b['headers']]+b['rows']):
                row=tb.rows[0] if rownum==0 else tb.add_row()
                pr=row._tr.get_or_add_trPr();pr.append(OxmlElement('w:cantSplit'))
                for i,v in enumerate(rowdata):
                    cell=row.cells[i];cell.width=Pt(width*fractions[i]);margins_cell(cell,90);remove_initial(cell)
                    para=word_p(cell,str(v),'small',scale,after=0)
                    if rownum==0:
                        shade(cell,'EDF4F5');para.runs[0].bold=True
                    elif rownum%2==0:shade(cell,'F7F9FA')
            if b.get('note'):word_p(parent,b['note'],'small',scale)
        elif kind=='image':
            path=ROOT/'figures'/b['path'] if not b['path'].startswith('sources/') else ROOT/b['path']
            with PILImage.open(path) as im:iw,ih=im.size
            factor=min(width/iw,b['max_height']*image_scale/ih)
            paragraph=parent.add_paragraph();paragraph.alignment=WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.space_after=Pt(6);paragraph.paragraph_format.keep_with_next=True
            paragraph.add_run().add_picture(str(path),width=Pt(iw*factor),height=Pt(ih*factor))
            word_p(parent,b['caption'],'small',scale,after=11)
        else:word_p(parent,b['text'],kind,scale)

def new_word(title):
    d=Document();sec=d.sections[0];sec.page_width=Pt(PW);sec.page_height=Pt(PH)
    sec.left_margin=sec.right_margin=Pt(M);sec.top_margin=Pt(PH-TOP);sec.bottom_margin=Pt(BOTTOM)
    sec.header_distance=Pt(22);sec.footer_distance=Pt(23)
    normal=d.styles['Normal'];normal.font.name='Arial';normal.font.size=Pt(10)
    normal.paragraph_format.space_after=Pt(0)
    sec.header.paragraphs[0].text=title
    for run in sec.header.paragraphs[0].runs:run.font.name='Arial';run.font.size=Pt(8);run.font.color.rgb=RGBColor.from_string('687A82')
    footer=sec.footer.paragraphs[0];footer.text='Author review manuscript  •  '
    fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');footer._p.append(fld)
    footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    for run in footer.runs:run.font.size=Pt(8)
    d.core_properties.title=title;d.core_properties.author=AUTHORS
    d.core_properties.subject='Manuscript prepared from the author-supplied breast IHC study material'
    return d

def build(name,title,allpages):
    d=new_word(title)
    pdfpath=OUT/(name+'.pdf');c=canvas.Canvas(str(pdfpath),pagesize=A4,pageCompression=1)
    c.setTitle(title);c.setAuthor(AUTHORS)
    measurements=[]
    for i,page in enumerate(allpages):
        fit_page(page);measurements.append({'page':i+1,'section':page['label'],'height':round(page['used_height'],1),'font_scale':page['scale']})
        c.bookmarkPage(f'page-{i+1}');c.addOutlineEntry(page['label'],f'page-{i+1}',level=0,closed=False)
        c.setFont('Arial',8);c.setFillColor(colors.HexColor('#687a82'))
        c.drawString(M,PH-28,title[:90]);c.drawRightString(PW-M,PH-28,page['label'])
        c.setStrokeColor(colors.HexColor('#c4d4d9'));c.setLineWidth(.5);c.line(M,PH-35,PW-M,PH-35)
        draw_blocks(c,page['blocks'],M,TOP,W,page['scale'],page['image_scale'])
        c.setFont('Arial',8);c.setFillColor(colors.HexColor('#687a82'))
        c.drawString(M,25,'Author review manuscript');c.drawRightString(PW-M,25,f'{i+1} / {len(allpages)}')
        c.showPage()
        if i:
            pg=d.add_paragraph();pg.paragraph_format.space_after=Pt(0);pg.paragraph_format.space_before=Pt(0)
            pg.paragraph_format.line_spacing=Pt(1);pg.add_run().add_break(WD_BREAK.PAGE)
        word_blocks(d,page['blocks'],W,page['scale'],page['image_scale'])
    c.save();d.save(OUT/(name+'.docx'))
    print(name,len(allpages),'pages')
    return measurements

def markdown_blocks(blocks):
    out=[]
    for b in blocks:
        kind=b['type']
        if kind=='columns':out.extend(markdown_blocks(b['left']));out.extend(markdown_blocks(b['right']))
        elif kind=='image':out.append('!['+b['caption']+'](../figures/'+b['path']+')')
        elif kind=='table':
            out.append(b['title']);out.append('| '+' | '.join(b['headers'])+' |');out.append('| '+' | '.join(['---']*len(b['headers']))+' |')
            out.extend('| '+' | '.join(row)+' |' for row in b['rows'])
            if b.get('note'):out.append(b['note'])
        else:out.append(('## ' if kind=='h' else '# ' if kind=='title' else '')+b['text'])
    return out

def supplementary_pages():
    manifest=json.loads((ROOT/'sources/extracted/image_manifest.json').read_text())
    allpages=[{'label':'Supplementary material','blocks':[
        {'type':'title','text':'Supplementary Images and Resource Catalogue'},
        p(TITLE),p('All original image assets extracted from the three author-supplied Google Docs are retained below. Screenshots and tissue images are reproduced without changing scientific content. Uniform scaling and compression have been used for document size; original files remain in sources/extracted.'),
        table('Source documents',['Source','Role','Original images'],[
            ['Study notes','Literature summaries, platform descriptions, dataset notes, interface examples','38'],
            ['Consolidated manuscript draft','Introduction, methods, reported results and paired prediction panels','3'],
            ['Introduction and dataset document','Introduction, bibliography and ER/PR partition counts','0']],widths=[.29,.55,.16]),
        h('Reading the image record'),p('The atlas retains alternate interface versions. It is a source archive, not a set of additional validated results. The final implementation uses the strongest positive class for intensity scoring, as confirmed by the author. Modal-class screenshots are retained only as historical variants. The manuscript captions identify the version used in each main figure. No image from Shaistha Aara’s reference paper is included.'),
        h('Source links'),small('Study notes: https://docs.google.com/document/d/16Uerjag0uy_uBzWEmpMmHW-xzY6aIwIT0Fe9l5e4s-g/edit'),
        small('Consolidated draft: https://docs.google.com/document/d/1gmBuK4BcrIOeHYJa9DEe0RH90g-MYu3ip8KpQ1dckPU/edit'),
        small('Introduction/dataset: https://docs.google.com/document/d/1UljEiqAIvWqUJqvyAOw_58xIXS4F8w2x9dd8dfOwwAo/edit'),
    ]}]
    labels={1:'ER whole-slide prediction interface',2:'ER tile gallery',3:'Enlarged ER tile',4:'PR whole-slide prediction interface',5:'PR tile gallery',6:'Enlarged PR tile',7:'HER2 legend',8:'HER2 overlay interface',9:'HER2 overlay field',10:'HER2 overlay field',11:'HER2 overlay field',12:'HER2 overlay interface',13:'HER2 whole-slide interface',14:'HER2 prediction interface',15:'HER2 prediction interface',16:'HER2 whole-slide view',17:'HER2 overlay detail',18:'HER2 overlay detail',19:'HER2 prediction interface',20:'HER2 test example: class 0',21:'HER2 test example: class 1',22:'HER2 test example: class 2',23:'HER2 test example: class 3',24:'HER2 training example: class 0',25:'HER2 training example: class 1',26:'HER2 training example: class 2',27:'HER2 training example: class 3',28:'Allred report interface',29:'Allred report interface',30:'Allred detected-cell counts',31:'Alternate strongest-intensity calculation interface',32:'Alternate strongest-intensity rule interface',33:'Allred color legend',34:'Modal-intensity score table',35:'Modal-intensity calculation example',36:'JSON-to-YOLO conversion code screenshot',37:'Prediction dashboard',38:'Prediction tile gallery'}
    labels.update({31:'Final strongest-positive calculation interface',32:'Final strongest-positive rule interface',
                   34:'Historical modal-intensity score table',35:'Historical modal-intensity calculation example'})
    preview=ROOT/'sources/extracted/atlas_previews';preview.mkdir(exist_ok=True)
    for i in range(0,len(manifest),2):
        blocks=[h('Original image record')]
        for j,e in enumerate(manifest[i:i+2],start=i+1):
            path=preview/f'asset_{j:02d}.jpg'
            with PILImage.open(ROOT/e['path']) as im:
                out=ImageOps.contain(im.convert('RGB'),(2000,2000));out.save(path,quality=92)
            label=labels[e['index']] if e['source']=='study_notes.docx' else {1:'ER annotation / prediction',2:'PR annotation / prediction',3:'HER2 tile overlay'}[e['index']]
            caption=f"Supplementary image S{j}. {label}. Source: {e['source']}, image {e['index']:02d}; original dimensions {e['size'][0]} × {e['size'][1]} pixels."
            blocks.append({'type':'image','path':str(path.relative_to(ROOT)),'caption':caption,'max_height':285})
        allpages.append({'label':f'Image atlas · S{i+1}–S{min(i+2,len(manifest))}','blocks':blocks})
    # Every resolved supplied DOI is retained, including sources outside the main article's scope.
    catalogue=[]
    for n,r in enumerate(sorted(METADATA.values(),key=lambda r:clean(r['authors'][0].get('family','')) if r['authors'] else ''),1):
        txt,url=cite_record(r);used=any(KEYS.get(k,'').lower()==r['doi'].lower() for k in CITATIONS)
        catalogue.append({'type':'ref','text':f'C{n}. {txt}\n{url}\n'+('Cited in the main manuscript.' if used else 'Preserved from the supplied bibliography; not cited for the main study claims.')})
    for key,(txt,url) in EXTRA_REFS.items():catalogue.append({'type':'ref','text':txt+'\n'+url})
    allpages.extend(reference_pages(catalogue,'Supplied reference catalogue'))
    allpages.append({'label':'Reference reconciliation','blocks':[h('Additional supplied entries requiring resolution'),
        p('The following incomplete entries are preserved from the source documents. They have not been silently replaced with a different publication or used to support a factual claim in the main manuscript.'),
        h('Allred entry 1'),p('“Diagnostic and predictive factors in breast cancer by immunohistochemical analysis,” Allred DC et al., J Clin Oncol. 2024;42(2):133–145. Exact source not established from the supplied details.'),
        h('Allred entry 2'),p('“Standardized scoring of ER, PR and HER2 for personalized therapy in breast cancer,” Allred DC, Harvey JM, Bereda M, Clark GM, Nature Reviews Clinical Oncology. 2024;21(2):135–148. Exact source not established from the supplied details.'),
        h('HER2 H&E prediction reference'),p('Anand D, Kurian NC, Dhage S, Kumar N, Rane S, Gann PH, Sethi A. Deep learning to estimate human epidermal growth factor receptor 2 status from hematoxylin and eosin-stained breast tissue images (2020). Title and authors corroborated by ACTREC institutional publication record; full journal and DOI details require confirmation. https://www.actrec.gov.in/field_collection_item/2538'),
        h('Star-convex microscopy reference'),p('Weigert M, Schmidt U, Haase R, Sugawara K, Myers G. Star-convex polyhedra for 3D object detection and segmentation in microscopy. WACV 2020. The source draft lists pages 3655–3662; exact proceedings record should be confirmed. This is not evidence that StarDist was used in the present study.'),
        h('Duplicates and corrections'),p('The repeated Jha preprint entries are consolidated. The Chng ultrasound-gel abstract appears twice in the introduction bibliography and is retained once in the catalogue. The prognostic review is corrected to 1995–2022 and 1,386,663 cases. The AI breast-cancer review is attributed to Uchikov and colleagues; the 201-case reader study is attributed to Jung and colleagues. VIMs is cited as 2024, consistent with its arXiv record.'),
    ]})
    return allpages

def verification_pages():
    return [ {'label':'Author verification','blocks':[
        {'type':'title','text':'Author Verification and Finalization Notes'},p(TITLE),
        p('The manuscript is complete as a formatted author-review draft. This document records the confirmed author decisions and the experimental and administrative information still needed for submission. No missing values, approvals, authorship details, or validation results have been invented.'),
        table('Confirmed decisions and remaining checks',['Item','Evidence / status','Current manuscript treatment'],[
            ['ER/PR model — resolved','The author confirmed YOLOv8 produced the reported mAP of 0.98.','YOLOv8 used throughout. Supersedes YOLOv5 wording in the earlier draft.'],
            ['PR dataset — resolved','The author confirmed 5,902 → 23,608.','Confirmed counts used throughout; supersede 592 → 2,380 in the study-notes table.'],
            ['ER/PR tiles — resolved','The author confirmed 512 × 512 pixels for YOLOv8 training.','512 × 512 used throughout ER/PR methods. The 500 × 500 HER2 source patches are unchanged.'],
            ['Intensity score — resolved','The author confirmed the strongest positive class as the final rule.','Strongest-positive rule used in methods, results and Figure 3. Modal-class images retained as historical variants.'],
            ['mAP definition','0.98 supplied without IoU range, class averaging, or separate ER/PR values.','Reported mAP kept without an invented threshold or per-marker result.'],
            ['Data partitions','Image counts supplied; patient/slide split and augmentation order absent.','Counts reported as images only; no independent validation claim.'],
            ['HER2 labels/results','Four classes and 94% accuracy; no confusion matrix or WSI aggregation.','Class IDs retained; no validated clinical HER2 status claimed.'],
        ],widths=[.18,.42,.40]),
        h('Minimum experimental records needed'),p('Final model configuration and checkpoint; per-marker slide and patient inventory; split lists; augmentation procedure; raw test predictions and labels; mAP settings; class-level metrics; pathologist reference Allred scores; score aggregation code; tumor-nucleus inclusion criteria; and any external validation results.'),
    ]}, {'label':'Author and reference details','blocks':[
        h('Authorship and administrative details'),p('The six supplied authors are included in the confirmed order: '+AUTHORS+'. Capitalization has been standardized. Affiliations and corresponding-author details are intentionally left blank at the author’s request. Still required: contributions, acknowledgement names, funding, competing interests, and the ethics/consent determination. The reference paper’s affiliations, ethics wording, funding statements, DOI, publication status, and copyright have not been transferred.'),
        h('Scoring implementation'),p('The final rule selects the strongest positive class, not the most frequent class. The main figure uses 14,553 weak, 22,239 moderate, 20,058 strong, and 47,071 negative detections: N = 103,921; positive = 56,850; P ≈ 54.7050%; PS = 4; IS = 3; total = 7. The older modal calculation would give 6 for these counts. Another historical screenshot shows a modal total of 3 from 2,246 weak, 485 moderate, 336 strong, and 141,024 negative detections; applying the final strongest-positive rule to those counts would instead give PS = 2, IS = 3, and total = 5. Historical images are preserved unchanged, not presented as final-rule results.'),
        p('The confirmed intensity rule still requires review against the intended clinical assessment and pathologist reference scores. Specify handling of zero detections, staining heterogeneity, rare strong-class predictions, non-tumor nuclei, and percentage boundaries. A computed score should not be labeled a validated diagnosis without an appropriate reference comparison.'),
        h('Reference handling'),p('The main manuscript uses numbered references from the supplied bibliography. DOI titles, authors, journal details, and dates were checked against Crossref; primary publisher and institutional pages were used for selected corrections. Preprints and conference abstracts remain explicitly identifiable. The complete resolved catalogue and four incomplete entries are retained in the supplement.'),
        h('Image handling'),p('Main figures use only the author-supplied images, plus a newly drawn workflow schematic based on the supplied implementation. All 41 extracted image assets are retained in the supplement and originals remain in sources/extracted. Scientific tissue content and predicted boxes were not edited. Panel labels and proportional resizing were added; Figure 3 isolates the original calculation panel by cropping surrounding interface elements. The full screenshot remains in the supplement.'),
        h('Layout reference'),p('Shaistha Aara’s coauthored DCS_PathIMS article informed the abstract-first opening, two-column body, placement of methods/results figures, numbered references, and closing declarations. None of its scientific results or images was used as evidence for this manuscript. Layout reference: https://doi.org/10.18103/mra.v13i4.6481'),
        h('Files and revision workflow'),p('Edit the Word document directly, or revise tools/manuscript_content.py and regenerate both outputs with tools/build_documents.py. The paired PDF and Word files are generated from the same content model. The PDF is the visually checked print edition; Word pagination can vary with fonts and the editor. The Markdown copy provides an additional text-editing version.'),
    ]} ]

measurements=build('AI_Based_Allred_Scoring_for_Breast_Cancer',TITLE,main_pages)
supp=supplementary_pages();measurements_supp=build('Supplementary_Images_and_References','Supplementary images and references',supp)
notes=verification_pages();measurements_notes=build('Author_Verification_Notes','Author verification notes',notes)
(OUT/'AI_Based_Allred_Scoring_for_Breast_Cancer.md').write_text('\n\n'.join(s for page in main_pages for s in markdown_blocks(page['blocks'])))
(OUT/'Author_Verification_Notes.md').write_text('\n\n'.join(s for page in notes for s in markdown_blocks(page['blocks'])))
(OUT/'build_manifest.json').write_text(json.dumps({'main':measurements,'supplement':measurements_supp,'notes':measurements_notes,'citations':CITATIONS},indent=2))
print('Numbered references:',len(CITATIONS))
