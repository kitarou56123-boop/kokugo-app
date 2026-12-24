import http.server,ssl,os,re
from socketserver import ThreadingMixIn
NM='/tmp/ortweb/node_modules/'
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        p=s.path.split('?')[0]; f=None; open('/tmp/ext.log','a').write(s.headers.get('Host','')+s.path[:120]+'\n')
        if p=='/css2' or p.endswith('.woff2'):   # にせの書体
            d=''.join('@font-face{font-family:"Noto Serif JP";font-weight:500;src:url(https://fonts.gstatic.com/s/n%d.woff2) format("woff2");unicode-range:U+%x-%x}'%(i,0x4e00+i*400,0x4e00+i*400+399) for i in range(60)).encode() if p=='/css2' else b'x'*999
            s.send_response(200); s.send_header('Content-Type','text/css' if p=='/css2' else 'font/woff2'); s.send_header('Access-Control-Allow-Origin','*'); s.send_header('Content-Length',str(len(d))); s.end_headers(); s.wfile.write(d); return
        m=re.match(r'^/npm/((?:@[^/]+/)?[^/@]+)(?:@[^/]+)?/(.*)$',p)
        if m: f=NM+m[1]+'/'+m[2]
        elif 'det_onnx' in p: f='/home/claude/ocrtest/v5det.onnx'
        elif 'rec_onnx' in p: f='/home/claude/ocrtest/v5rec.onnx'
        elif 'LT8' in p: f='/home/claude/wik/cdn/'+os.path.basename(p)
        if not f or not os.path.exists(f):
            open('/tmp/miss.log','a').write(s.headers.get('Host','')+s.path+'\n'); s.send_response(404); s.send_header('Access-Control-Allow-Origin','*'); s.send_header('Content-Length','0'); s.end_headers(); return
        d=open(f,'rb').read(); s.send_response(200)
        s.send_header('Content-Type','application/wasm' if f.endswith('.wasm') else 'text/javascript' if f.endswith('.js') or f.endswith('.mjs') else 'application/json' if f.endswith('.json') else 'application/octet-stream')
        for k,v in(('Access-Control-Allow-Origin','*'),('Cross-Origin-Resource-Policy','cross-origin'),('Content-Length',str(len(d)))): s.send_header(k,v)
        s.end_headers(); s.wfile.write(d)
class S(ThreadingMixIn,http.server.HTTPServer): daemon_threads=True
h=S(('127.0.0.1',8443),H); c=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); c.load_cert_chain('/home/claude/wik/cdn/c.pem','/home/claude/wik/cdn/k.pem'); h.socket=c.wrap_socket(h.socket,server_side=True); h.serve_forever()
