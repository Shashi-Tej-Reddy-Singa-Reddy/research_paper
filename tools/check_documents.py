"""Check artifact integrity, layout boundaries and text/image retention."""
import sys
sys.path.insert(0,'/tmp/research-paper-build-deps')
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from PIL import Image,ImageOps,ImageDraw,ImageFont
import pymupdf as fitz
import json,re

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'manuscript';REVIEW=OUT/'preview';REVIEW.mkdir(exist_ok=True)
report={}
for path in OUT.glob('*.pdf'):
    pdf=fitz.open(path);texts=[];issues=[]
    for i,page in enumerate(pdf):
        text=page.get_text();texts.append(text)
        for b in page.get_text('blocks'):
            if b[6]!=0:continue
            if b[0]<40 or b[2]>page.rect.width-39 or b[1]<15 or b[3]>page.rect.height-13:
                issues.append({'page':i+1,'bounds':list(b[:4]),'text':b[4][:70]})
        if path.stem.startswith('AI_Based'):
            pix=page.get_pixmap(matrix=fitz.Matrix(1,1))
            pix.save(str(REVIEW/f'main_{i+1:02d}.png'))
        elif i in (0,1,len(pdf)-1):
            pix=page.get_pixmap(matrix=fitz.Matrix(1,1))
            prefix='notes' if path.stem.startswith('Author_') else 'supplement'
            pix.save(str(REVIEW/f'{prefix}_{i+1:02d}.png'))
    txt='\n'.join(texts)
    docx=path.with_suffix('.docx')
    with ZipFile(docx) as z:
        assert z.testzip() is None
        root=ET.fromstring(z.read('word/document.xml'))
        w='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
        wordtext=' '.join(t.text or '' for t in root.iter(w+'t'))
        drawings=len(root.findall('.//'+w+'drawing'))
    missing=[]
    # Match alphanumeric token sequences to tolerate line wrapping and PDF ligatures.
    def norm(s):return re.sub(r'\W+','',s).lower()
    pn=norm(txt)
    for t in root.iter(w+'t'):
        val=t.text or ''
        if len(val)>30 and norm(val) not in pn:missing.append(val[:100])
    report[path.stem]={'pages':len(pdf),'word_image_count':drawings,'pdf_words':len(txt.split()),'layout_issues':issues,'word_text_missing_from_pdf':missing}
    assert '[@' not in txt,'Unresolved citations'
    assert not issues, f'PDF content outside page bounds: {path.name}'
    assert not missing, f'Word content missing from PDF: {path.name}'
    assert 'Shashi Tej Reddy Singa Reddy' in pdf.metadata.get('author','')
    if path.stem.startswith('AI_Based'):
        assert 'Figure 6.' in txt and 'Table 3.' in txt
        assert 'mAP = 0.98' in txt
        assert 'YOLOv8' in txt and 'YOLOv5' not in txt
        assert '5,902' in txt and '23,608' in txt
        assert '2,380' not in txt
        assert norm('512 × 512-pixel ER/PR tiles') in pn
        assert '500-pixel specification' not in txt
        assert '500- versus 512-pixel' not in txt
        assert 'affiliations' not in texts[0].lower()
        assert 'corresponding-author' not in texts[0].lower()
        assert norm('final implementation uses the strongest positive class') in pn
        assert '56,850' in txt and '103,921' in txt
        assert norm('prototype combined score is 7') in pn
        assert 'Intensity aggregation remains inconsistent' not in txt
        for author in ('Shashi Tej Reddy Singa Reddy','Harinath Reddy','Surya Narayana',
                       'Vishnu Dath','Devikarubi Rajasekaran','Rajasekaran Subramanian'):
            assert norm(author) in pn, f'Confirmed author missing: {author}'
        assert drawings==6
    if path.stem.startswith('Supplementary'):
        assert drawings==41
        assert all(f'Supplementary image S{i}.' in txt for i in range(1,42))
    print(path.name,report[path.stem])

images=sorted(REVIEW.glob('main_*.png'))
for start in range(0,len(images),6):
    sheet=Image.new('RGB',(1200,1140),'#dce4e7');d=ImageDraw.Draw(sheet)
    for k,p in enumerate(images[start:start+6]):
        im=ImageOps.contain(Image.open(p).convert('RGB'),(390,550));x=5+(k%3)*400;y=20+(k//3)*570
        sheet.paste(im,(x,y));d.text((x,y-15),p.stem,fill='black')
    sheet.save(REVIEW/f'contact_{start//6+1}.jpg',quality=90)

assert 5902*4==23608
assert 20066+3542==23608
assert 4*(10000+1500)==46000
assert 14553+22239+20058==56850
assert 56850+47071==103921
assert 33 < 100*56850/103921 <= 66
report['calculations']={'historical_modal_example_positive_pct':100*(2246+485+336)/(2246+485+336+141024),
                        'final_strongest_positive_example':{'positive_pct':100*56850/103921,
                            'proportion_score':4,'intensity_score':3,'combined_score':7}}
(OUT/'quality_check.json').write_text(json.dumps(report,indent=2))
