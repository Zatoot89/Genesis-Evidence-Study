"""Check the student-facing lesson in Chromium through Qt WebEngine."""
import base64
import hashlib
import json
import sys
from pathlib import Path

from PyQt6.QtCore import QTimer, QUrl
from PyQt6.QtWidgets import QApplication
from PyQt6.QtWebEngineWidgets import QWebEngineView

app = QApplication([sys.argv[0]])
view = QWebEngineView()
view.resize(1280, 800)
view.show()
expected = hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()
def inspect():
    script = """(() => {
      const button = Array.from(document.querySelectorAll('button')).find(b=>b.textContent==='How a plant builds new material');
      if (!button) return '';
      button.click();
      const image = Array.from(document.querySelectorAll('.study-flow img')).find(i=>i.alt.includes('canopy'));
      if (!image) return '';
      image.scrollIntoView();
      return image.src;
    })()"""
    view.page().runJavaScript(script, lambda src: QTimer.singleShot(400, lambda: measure(src)))

def measure(src):
    script = """(() => {
      const i = Array.from(document.querySelectorAll('.study-flow img')).find(i=>i.alt.includes('canopy'));
      if (!i) return '{}';
      const r=i.getBoundingClientRect();
      return JSON.stringify({width:i.naturalWidth,height:i.naturalHeight,visible:r.width>0 && r.height>0 && r.top<innerHeight && r.bottom>0,caption:i.closest('figure').innerText});
    })()"""
    def done(raw):
        details=json.loads(raw or '{}')
        digest=hashlib.sha256(base64.b64decode(src.partition(',')[2])).hexdigest() if src else None
        passed=digest==expected and details.get('width')==1000 and details.get('visible')
        print(json.dumps(dict(passed=bool(passed),sha256=digest,**details),indent=2),flush=True)
        app.exit(0 if passed else 1)
    view.page().runJavaScript(script, done)
view.loadFinished.connect(lambda ok: QTimer.singleShot(200,inspect) if ok else app.exit(2))
QTimer.singleShot(30000, lambda: app.exit(3))
view.load(QUrl.fromLocalFile(str(Path(sys.argv[1]).resolve())))
sys.exit(app.exec())
