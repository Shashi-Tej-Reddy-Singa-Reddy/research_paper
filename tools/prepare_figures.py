"""Prepare publication panels from author images; no tissue or predictions altered."""
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
import json

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figures'
manifest=json.loads((ROOT/'sources/extracted/image_manifest.json').read_text())
fontpath='/System/Library/Fonts/Supplemental/Arial.ttf'
boldpath='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
font=ImageFont.truetype(fontpath,26)
bold=ImageFont.truetype(boldpath,30)
provenance=[]

def src(n,source='study_notes.docx'):
    return next(e for e in manifest if e['source']==source and e['index']==n)

def panel(name,entries,labels,cols=1,cell=(1800,950),crops=None):
    rows=(len(entries)+cols-1)//cols
    cw,ch=cell
    canvas=Image.new('RGB',(cw*cols+32,(ch+60)*rows+32),'white')
    draw=ImageDraw.Draw(canvas)
    for i,(e,label) in enumerate(zip(entries,labels)):
        x,y=16+(i%cols)*cw,16+(i//cols)*(ch+60)
        draw.text((x+6,y+5),label,fill='#173a46',font=bold)
        with Image.open(ROOT/e['path']) as image:
            if crops and crops[i]:image=image.crop(crops[i])
            im=ImageOps.contain(image.convert('RGB'),(cw-16,ch-8))
            canvas.paste(im,(x+(cw-im.width)//2,y+55+(ch-im.height)//2))
    path=OUT/name
    canvas.save(path,quality=95,dpi=(300,300))
    provenance.append({'figure':name,'sources':[e['path'] for e in entries],
                       'processing':'Uniform scaling and white margins; panel labels added; no scientific content changed.'+(' Interface panel cropped for legibility; complete original retained in supplement.' if crops else ''),
                       'crop_boxes':crops})

panel('fig01_annotation_prediction.jpg',[src(1,'manuscript_draft.docx'),src(2,'manuscript_draft.docx')],['A  ER: annotation and prediction','B  PR: annotation and prediction'],cell=(1800,1017))
panel('fig03_allred_reporting.jpg',[src(31)],['Strongest-positive intensity calculation'],cell=(780,780),crops=[(1195,252,1885,938)])
panel('fig04_wsi_predictions.jpg',[src(1),src(4)],['A  ER whole-slide prediction interface','B  PR whole-slide prediction interface'],cell=(1920,876))
panel('fig05_her2_samples.jpg',[src(i) for i in range(20,28)],
      ['A  Test: class 0','B  Test: class 1','C  Test: class 2','D  Test: class 3',
       'E  Train: class 0','F  Train: class 1','G  Train: class 2','H  Train: class 3'],cols=4,cell=(520,520))
panel('fig06_her2_overlay.jpg',[src(9),src(10)],['A  HER2 tile classification overlay','B  Additional field from the source material'],cell=(1920,710))

# This diagram expresses only the pipeline documented in the author's materials.
im=Image.new('RGB',(2100,700),'white'); d=ImageDraw.Draw(im)
def box(x,y,w,h,title,subtitle,fill='#eaf3f4'):
    d.rounded_rectangle((x,y,x+w,y+h),radius=15,fill=fill,outline='#427787',width=3)
    d.text((x+20,y+18),title,font=bold,fill='#173a46')
    for j,line in enumerate(subtitle.split('\n')):d.text((x+20,y+65+j*32),line,font=font,fill='#283a40')
def arrow(x1,y1,x2,y2):
    d.line((x1,y1,x2,y2),fill='#427787',width=5)
    if y1==y2:
        base=x2-15 if x2>x1 else x2+15
        d.polygon([(x2,y2),(base,y2-9),(base,y2+9)],fill='#427787')
    else:d.polygon([(x2,y2),(x2-9,y2-15),(x2+9,y2-15)],fill='#427787')
box(15,30,455,160,'1  WSI acquisition','IHC slides • 40× scanning\nUpload TIFF or ZIP')
box(550,30,470,160,'2  Tiling and preparation','DZI pyramid • tissue filtering\nReinhard normalization')
box(1100,30,470,160,'3  Expert annotation','Four ER/PR intensity labels\nJSON → YOLO annotations')
box(1650,30,435,160,'4  Model development','ER/PR: YOLOv8\nHER2: DenseNet-121')
arrow(470,110,550,110);arrow(1020,110,1100,110);arrow(1570,110,1650,110)
box(1100,315,470,160,'5  Tile-wise inference','Retain bounding boxes/classes\nAggregate biomarker counts')
box(550,315,470,160,'6  Scoring and classes','ER/PR: PS + IS\nHER2: four dataset classes')
box(15,315,455,160,'7  Interactive report','Whole-slide overlays\nCounts • scores • JSON/CSV')
arrow(1867,190,1867,268);d.line((1867,268,1335,268),fill='#427787',width=5);arrow(1335,268,1335,315)
arrow(550,395,470,395);arrow(1100,395,1020,395)
d.text((24,570),'DZI: Deep Zoom Image   •   PS: proportion score   •   IS: intensity score',font=font,fill='#56656b')
d.text((24,620),'Workflow reconstructed from the supplied implementation notes.',font=font,fill='#56656b')
im.save(OUT/'fig02_workflow.png',dpi=(300,300))
provenance.append({'figure':'fig02_workflow.png','sources':['study_notes.docx','manuscript_draft.docx'],
                  'processing':'New schematic of the author-described workflow; no external study content.'})
(OUT/'figure_provenance.json').write_text(json.dumps(provenance,indent=2))
print('Prepared',len(provenance),'manuscript figures from original author assets.')
