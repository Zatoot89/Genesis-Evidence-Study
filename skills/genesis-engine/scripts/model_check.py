"""Exercise the offline quadruped viewer in Qt Chromium. Requires PyQt6-WebEngine."""
import json
import os
from pathlib import Path
import sys

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
from PyQt6.QtCore import QTimer, QUrl
from PyQt6.QtWidgets import QApplication
from PyQt6.QtWebEngineWidgets import QWebEngineView

VIEWER = Path(__file__).resolve().parents[1] / 'assets/model/index.html'
PROBE = """
(() => {
  run(false);
  const readings = {};
  function measure(key) {
    render(1);
    const data = ctx.getImageData(0, 0, cv.width, cv.height).data;
    let hash = 0;
    for (let i = 0; i < data.length; i += 16) hash = (Math.imul(31, hash) + data[i]) | 0;
    readings[key] = hash;
  }
  for (const animal of ['lion', 'fox']) {
    el('species').value = animal;
    el('species').dispatchEvent(new Event('change'));
    for (const clip of ['Walk', 'Idle']) {
      el('clip').value = clip;
      for (const frame of [0, 7, 13]) {
        el('frame').value = frame;
        el('frame').dispatchEvent(new Event('input'));
        measure([animal, clip, frame].join(' '));
      }
    }
  }
  for (const id of ['skeleton', 'collider', 'ground', 'gameCam', 'reset']) {
    el(id).click();
    measure(id);
  }
  cv.dispatchEvent(new KeyboardEvent('keydown', {key:'ArrowRight'}));
  measure('orbit');
  cv.dispatchEvent(new KeyboardEvent('keydown', {key:'+'}));
  measure('zoom');
  return JSON.stringify(readings);
})()
"""


def main():
    app = QApplication([sys.argv[0]])
    view = QWebEngineView()
    view.resize(1000, 720)
    view.show()

    def check(raw):
        values = json.loads(raw or '{}')
        # Reset camera returns to the pose after switching the ground overlay.
        distinct = len(set(values.values()))
        print(json.dumps({'render_checks': values, 'distinct_images': distinct}, indent=2))
        app.exit(0 if len(values) == 19 and distinct == 18 else 1)

    def load_finished(ok):
        if ok:
            QTimer.singleShot(300, lambda: view.page().runJavaScript(PROBE, check))
        else:
            app.exit(2)

    view.loadFinished.connect(load_finished)
    QTimer.singleShot(30000, lambda: app.exit(3))
    view.load(QUrl.fromLocalFile(str(VIEWER)))
    return app.exec()


if __name__ == '__main__':
    sys.exit(main())
