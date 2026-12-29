"""Start Loacal Volcal on loopback. Close the window to stop the server."""
import sys, pathlib, json, asyncio, webbrowser, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
root = pathlib.Path(__file__).resolve().parent
import edge_tts

host = '127.0.0.1:18765'
origin = 'http://' + host
async def speech(text, speed, pitch):
    voice = edge_tts.Communicate(text, 'en-IN-NeerjaNeural',
        rate=f'{speed-100:+d}%', pitch=f'{pitch-100:+d}Hz')
    return b''.join([c['data'] async for c in voice.stream() if c['type']=='audio'])

class Handler(BaseHTTPRequestHandler):
    def send(self, kind, data):
        self.send_response(200)
        self.send_header('Content-Type',kind)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.headers.get('Host')!=host or self.path!='/':
            return self.send_error(404)
        self.send('text/html; charset=utf-8',(root/'VoicePrompt.html').read_bytes())
    def do_POST(self):
        if self.path!='/neerja' or self.headers.get('Host')!=host or self.headers.get('Origin')!=origin or self.headers.get('Content-Type')!='application/json':
            return self.send_error(403)
        try:
            n=int(self.headers['Content-Length'])
            if not 0<n<20000: raise ValueError()
            d=json.loads(self.rfile.read(n))
            text=d['text'].strip()
            speed,pitch=int(d['speed']),int(d['pitch'])
            if not (0<len(text)<=2000 and 60<=speed<=140 and 60<=pitch<=140): raise ValueError()
        except Exception:
            return self.send_error(400)
        try:
            async def render():
                return await asyncio.wait_for(speech(text,speed,pitch),55)
            data=asyncio.run(render())
            if not data: raise ValueError()
        except Exception as err:
            print('Voice service unavailable:',type(err).__name__,flush=True)
            return self.send_error(502)
        self.send('audio/mpeg',data)

if __name__=='__main__':
    service=ThreadingHTTPServer(('127.0.0.1',18765),Handler)
    print('Loacal Volcal is running at',origin,'   Press Ctrl+C to stop.',flush=True)
    if '--no-browser' not in sys.argv: threading.Timer(.4,webbrowser.open,args=(origin,)).start()
    try: service.serve_forever()
    except KeyboardInterrupt: pass
