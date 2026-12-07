"""Offline interaction and actual animation frame timing smoke test using Qt WebEngine."""
import json
import sys
from pathlib import Path

from PyQt6.QtCore import QTimer, QUrl
from PyQt6.QtWidgets import QApplication
from PyQt6.QtWebEngineWidgets import QWebEngineView

app = QApplication([sys.argv[0]])
view = QWebEngineView()
view.resize(900, 670)
view.show()
script = """
(() => {
  const key = k => document.dispatchEvent(new KeyboardEvent('keydown',{key:k, bubbles:true}));
  const track = document.querySelector('#track');
  const result = window.runnerTest = {frames:[], spriteDecoded:document.querySelector('#sprite').naturalWidth===560};
  key(' '); key('ArrowDown');
  result.keyboard = track.dataset.lane === '2';
  key('r');
  result.restarted = track.dataset.lane === '1' && track.dataset.state === 'running';
  let last, collision = false;
  function observe(t) {
    if(last !== undefined) result.frames.push(t-last);
    last=t;
    if (!collision && track.dataset.state === 'collision') {
      collision=true; result.collision=true;
      key('r');
    }
    if (collision && track.dataset.state === 'running') {
      const next=GenesisRunner.obstacles.find(o=>state.time < o.hit+180);
      if(next && state.lane===next.lane) key(next.lane===0?'ArrowDown':'ArrowUp');
    }
    if(track.dataset.state === 'finished') {
      result.finished=true;
      result.cleared=state.cleared;
      result.renderer=canvas.hidden?'sprite':'model';
      const sorted=result.frames.sort((a,b)=>a-b);
      result.frameCount=sorted.length;
      result.frameMedianMs=sorted[Math.floor(sorted.length*.5)];
      result.frameP95Ms=sorted[Math.floor(sorted.length*.95)];
      delete result.frames;
      return;
    }
    requestAnimationFrame(observe);
  }
  requestAnimationFrame(observe);
})()
"""
def poll():
    def receive(raw):
        if not raw:
            QTimer.singleShot(300, poll)
            return
        result = json.loads(raw)
        print(json.dumps(result, indent=2), flush=True)
        ok = all(result.get(k) for k in ("keyboard", "restarted", "collision", "finished", "spriteDecoded"))
        app.exit(0 if ok and result["cleared"] == 17 else 1)
    view.page().runJavaScript("window.runnerTest?.finished ? JSON.stringify(window.runnerTest) : ''", receive)

def begin(ok):
    if not ok:
        app.exit(2)
        return
    QTimer.singleShot(300, lambda: view.page().runJavaScript(script))
    QTimer.singleShot(500, poll)

url = QUrl.fromLocalFile(str(Path(__file__).with_name("index.html").resolve()))
if "--sprite" in sys.argv:
    url.setQuery("render=sprite")
view.loadFinished.connect(begin)
view.load(url)
QTimer.singleShot(48000, lambda: app.exit(3))
sys.exit(app.exec())
