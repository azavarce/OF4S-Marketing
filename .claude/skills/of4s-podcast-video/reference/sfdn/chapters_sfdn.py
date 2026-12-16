# master time -> output time for the YouTube chapters (uses the builder's body plan + cold-open lines)
import json, sys
S = sys.argv[1]; FPS = 30
B = json.load(open(S + '/yt/build/body_plan.json'))
CO = [tuple(map(float, l.split())) for l in open(S + '/yt/coldopen_lines.txt')]
CO_F = sum(round((e + 0.25 - s) * FPS) for s, e in CO); T0_BODY = (CO_F + 90) / FPS
def out(m):
    t = T0_BODY
    for s, e, _ in B:
        if m < s: return t            # inside a cut -> next kept frame
        if m < e: return t + (m - s)
        t += round((e - s) * FPS) / FPS
    return t
CH = [(None, 'Intro'), (8.04, 'Welcome & a gift'), (181.26, "Tyre's kidney transplant story"), (410.88, 'Moving to South Florida (and the Miami Heat)'),
      (536.10, 'What an organ procurement organization does'), (714.76, 'How organ donation works'), (841.58, 'Donation myths'),
      (952.90, 'How Miami welcomed South Florida Donor Network'), (1037.54, "What's next & the transplant waitlist"),
      (1168.82, '50-60 open jobs'), (1202.10, 'Where grief and gratitude meet'), (1229.20, 'Furnishing their new office'),
      (1308.22, 'Working with OfficeFurniture4Sale'), (1396.66, 'From cubicles to collaboration'), (1479.86, 'Selfless, relentless, joyful')]
L = []
for m, t in CH:
    o = 0 if m is None else out(m); L.append('%d:%02d %s' % (int(o) // 60, int(o) % 60, t))
print('\n'.join(L))
