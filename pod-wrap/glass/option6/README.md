# Option 6: printer package (front glass, 1 pod)

The client picked **Option 6, "Frosted shape — vertical name"**. Send the printer these four files:

| File | What it is |
|---|---|
| `pod-glass_OPTION6_LEFT-glass_frosted-vinyl-cut_19.83x80.10in_PRINT.pdf` | Left glass: the frosted-vinyl cut shape, clear glass inside the frame, 1:1 |
| `pod-glass_OPTION6_RIGHT-glass_printed-graphics_19.83x80.10in_PRINT.pdf` | Right glass: QR / BOOK A POD / name / logo, clear glass inside the frame, 1:1, transparent |
| `pod-glass_OPTION6_PRINTER-SPEC-SHEET.pdf` | 2 pages: front elevation, materials and colours, dimensioned placement |
| `EMAIL-to-printer.txt` | Cover email draft |

To rebuild:
```
python3 build_option6.py <fonts_dir>   # fonts_dir needs inter.ttf. Writes left.svg, right.svg, spec.json
node render6.js                         # then: python3 ../../fixbox.py <pdf> 19.83 80.10 for each PRINT pdf
python3 spec6.py && node render6_spec.js out.png
```
- The QR code links to https://workspacepodrentals.com/ (verified with OpenCV).
- Frame widths (to the inside of the black band) were measured from the vendor drawing: outer 1.74, middle 1.46, top/bottom 1.88. Check on site.
