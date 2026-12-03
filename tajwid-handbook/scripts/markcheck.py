"""Detect displaced Arabic diacritics in a PDF: marks drawn far from their line.
usage: python3 markcheck.py file.pdf  -> prints per page counts of suspicious marks"""
import sys, unicodedata, pdfplumber
def check(path, verbose=False):
    bad_total=0; total=0; out=[]
    with pdfplumber.open(path) as pdf:
        for pn,page in enumerate(pdf.pages,1):
            chars=[c for c in page.chars if c['text'] and any('؀'<=ch<='ۿ' or 'ࢠ'<=ch<='ࣿ' for ch in c['text'])]
            bases=[c for c in chars if not unicodedata.category(c['text'][0]).startswith('M')]
            marks=[c for c in chars if unicodedata.category(c['text'][0]).startswith('M')]
            bad=0
            for m in marks:
                total+=1
                mx=(m['x0']+m['x1'])/2
                # nearest base horizontally overlapping and vertically closest
                cands=[b for b in bases if b['x0']-2<=mx<=b['x1']+2 and abs(b['size']-m['size'])<0.5]
                if not cands: continue
                d=min(min(abs(m['bottom']-b['top']),abs(m['top']-b['bottom']),0 if (m['top']<b['bottom'] and m['bottom']>b['top']) else 999) for b in cands)
                if d> m['size']*0.45:
                    bad+=1
            bad_total+=bad
            if bad: out.append((pn,bad,len(marks)))
    return bad_total,total,out
if __name__=='__main__':
    for p in sys.argv[1:]:
        b,t,o=check(p); print(p, 'displaced marks:',b,'of',t, o[:10])
