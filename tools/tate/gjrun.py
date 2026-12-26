import json,sys
s=open('sdrun.py').read()
s=s.replace("J=json.load(open('sd.json'))","J={x:[] for x in sys.argv[2:]}").replace("tuple(sys.argv[1:])","(sys.argv[1],)")
import re
i=s.index(" if l['y0']>.7*"); j=s.index("],flush=True)",i); s=s[:i]+s[j:]
s=s.replace("print(v,im,Q[0],[","print(v,im,Q[0],*['\\n  '+str(x) for x in [").replace("],flush=True)","]],flush=True)")
exec(s)
