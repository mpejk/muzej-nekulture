import gzip,struct,json,sys
for f in sys.argv[1:]:
    b=gzip.open(f).read();n=struct.unpack('<I',b[:4])[0];H=json.loads(b[4:4+n]);print(f.split('/')[-1],H['proba'],H['raspon'],H['rasponV'],len(H['dijelovi']));print(sorted({d['m'] for d in H['dijelovi']}));print(sorted({d.get('cvor','') for d in H['dijelovi']}))
