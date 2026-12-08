# Option 6: printer package (front glass, 1 pod)

The client picked **Option 6, "Frosted shape — vertical name"**. Send the printer these four files:

| File | What it is |
|---|---|
| `pod-glass_OPTION6_LEFT-glass_frosted-vinyl-cut_23.03x83.86in_PRINT.pdf` | Left glass: the frosted-vinyl cut shape, full pane, 1:1 |
| `pod-glass_OPTION6_RIGHT-glass_printed-graphics_23.03x83.86in_PRINT.pdf` | Right glass: QR / BOOK A POD / name / logo, full pane, 1:1, transparent |
| `pod-glass_OPTION6_PRINTER-SPEC-SHEET.pdf` | 2 pages: front elevation, materials and colours, dimensioned placement |
| `EMAIL-to-printer.txt` | Cover email draft |

To rebuild:
```
python3 build_option6.py <fonts_dir>   # fonts_dir needs inter.ttf. Writes left.svg, right.svg, spec.json
node render6.js                         # then: python3 ../../fixbox.py <pdf> 23.03 83.86 for each PRINT pdf
python3 spec6.py && node render6_spec.js out.png
```
- The QR code links to https://workspacepodrentals.com/ (verified with OpenCV).
- The frame overlaps are estimates from the vendor drawing, so check them on site.
