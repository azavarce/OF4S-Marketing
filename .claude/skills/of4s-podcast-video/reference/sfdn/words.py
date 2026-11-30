import json,sys
S=sys.argv[1]; W=[w for z in json.load(open(S+'/long/a1.json'))['segments'] for w in z['words']]
for a,b in zip(sys.argv[2::2],sys.argv[3::2]):
    a,b=float(a),float(b); print(f'--- {a}-{b}')
    print(' '.join(f'{w[2].strip()}[{w[0]:.2f}-{w[1]:.2f}]' for w in W if a<=w[0]<b))
