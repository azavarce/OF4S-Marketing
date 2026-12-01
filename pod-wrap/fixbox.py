# Trim Chromium's rounded-up PDF page to the exact artwork size (inches), anchored top-left.
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
f,wi,hi=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
r=PdfReader(f);w=PdfWriter()
for p in r.pages:
    top=float(p.mediabox.top);box=RectangleObject([0,top-hi*72,wi*72,top])
    p.mediabox=box;p.cropbox=box;p.trimbox=box;w.add_page(p)
w.write(f)
