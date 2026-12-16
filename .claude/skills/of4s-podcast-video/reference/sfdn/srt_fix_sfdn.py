# post-fixes for the SFDN episode SRT (transcriber artefacts); idempotent
import re, sys
P = sys.argv[1]; s = open(P).read(); n0 = s
s = re.sub(r'\bOregon\b', 'organ', s)                 # "life-saving Oregon" / "Oregon wait list" = organ
s = re.sub(r'(\w) -(\w)', r'\1-\2', s)                # "life -saving" -> "life-saving"
s = re.sub(r'(\w) \.(org|com)\b', r'\1.\2', s)        # "sfdn .org" -> "sfdn.org"
s = re.sub(r'(\d)\n,(\d{3}) ?', r'\1,\2\n', s)             # number split across lines: "2\n,000" -> "2,000"
s = re.sub(r'(\d) ,(\d{3})', r'\1,\2', s)             # "110 ,000" -> "110,000"
s = re.sub(r',000 \n', ',000\n', s)
open(P, 'w').write(s); print('changed' if s != n0 else 'no change')
