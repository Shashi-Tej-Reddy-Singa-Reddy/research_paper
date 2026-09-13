"""Extract the author's source text, hyperlinks and original image assets."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from PIL import Image, ImageOps, ImageDraw, ImageFont
import hashlib
import json
import io

ROOT = Path(__file__).resolve().parents[1]
NS = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
OUT = ROOT / 'sources' / 'extracted'
OUT.mkdir(exist_ok=True)
manifest = []
for source in sorted((ROOT/'sources').glob('*.docx')):
    target = OUT / source.stem
    target.mkdir(exist_ok=True)
    with ZipFile(source) as z:
        rels = {e.attrib['Id']: e.attrib['Target'] for e in
                ET.fromstring(z.read('word/_rels/document.xml.rels'))}
        doc = ET.fromstring(z.read('word/document.xml'))
        texts, images, seen, recent = [], [], set(), []
        for p in doc.findall('.//w:p', NS):
            txt = ''.join(p.itertext()) if False else ''.join(ptext.text or '' for ptext in p.findall('.//w:t',NS))
            if txt.strip():
                texts.append(txt)
                recent.append(txt)
                recent = recent[-3:]
            for link in p.findall('.//w:hyperlink',NS):
                rid = link.attrib.get('{'+NS['r']+'}id')
                if rid and rid in rels:
                    texts.append('LINK: '+rels[rid])
            for blip in p.findall('.//a:blip',NS):
                rid = blip.attrib.get('{'+NS['r']+'}embed')
                if not rid or rid in seen:
                    continue
                seen.add(rid)
                media = 'word/'+rels[rid]
                data = z.read(media)
                name = f'{len(images)+1:02d}_{Path(media).name}'
                path = target/name
                path.write_bytes(data)
                with Image.open(io.BytesIO(data)) as im:
                    size = list(im.size)
                entry = {'source':source.name,'path':str(path.relative_to(ROOT)),
                         'index':len(images)+1,'size':size,'context':recent[:],
                         'sha256':hashlib.sha256(data).hexdigest()}
                images.append(entry)
                texts.append(f'IMAGE: {name} {size}')
        (target/'text_and_links.txt').write_text('\n\n'.join(texts))
        manifest.extend(images)
        for start in range(0,len(images),12):
            batch=images[start:start+12]
            sheet=Image.new('RGB',(1400,340*((len(batch)+3)//4)), 'white')
            draw=ImageDraw.Draw(sheet)
            for k,e in enumerate(batch):
                x,y=(k%4)*350,(k//4)*340
                with Image.open(ROOT/e['path']) as im:
                    thumb=ImageOps.contain(im.convert('RGB'),(338,290))
                sheet.paste(thumb,(x+(350-thumb.width)//2,y+25))
                draw.text((x+8,y+5),f"{e['index']:02d} | {e['size'][0]} x {e['size'][1]}",fill='#000000')
                context=' '.join(e['context'])[-90:]
                draw.text((x+8,y+317),context[:48],fill='#303030')
            sheet.save(target/f'contact_{start//12+1:02d}.jpg',quality=88)
        print(source.name,':',len(images),'original images;',len(texts),'text/image blocks')
(OUT/'image_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
