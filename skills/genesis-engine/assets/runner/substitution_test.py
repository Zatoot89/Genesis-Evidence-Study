"""Run a real-browser negative control against a disposable fox-for-lion substitution."""
import base64
import json
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from PyQt6.QtCore import QTimer, QUrl
from PyQt6.QtWidgets import QApplication
from PyQt6.QtWebEngineWidgets import QWebEngineView

source = Path(__file__).resolve().parent
with TemporaryDirectory() as directory:
    root = Path(directory)
    shutil.copytree(source, root / "runner")
    model_dir = root / "model"
    model_dir.mkdir()
    shutil.copy(source.parent / "model" / "renderer.js", model_dir)
    fox = (source.parent / "model" / "fox.glb").read_bytes()
    forged = {"lion": base64.b64encode(fox).decode("ascii")}
    (model_dir / "models.js").write_text("window.GENESIS_MODELS=" + json.dumps(forged))
    app = QApplication([sys.argv[0]])
    view = QWebEngineView()
    view.show()
    def check():
        script = """(() => {
          const m = document.querySelector('#integrity');
          return JSON.stringify({rejected: !m.hidden, notice:m.textContent,
            spriteVisible: !sprite.hidden && sprite.naturalWidth>0, modelHidden: canvas.hidden});
        })()"""
        def done(raw):
            result = json.loads(raw or "{}")
            if not result.get("rejected"):
                QTimer.singleShot(150, check)
                return
            print(json.dumps(result), flush=True)
            app.exit(0 if result["spriteVisible"] and result["modelHidden"] else 1)
        view.page().runJavaScript(script, done)
    view.loadFinished.connect(lambda ok: QTimer.singleShot(100, check) if ok else app.exit(2))
    view.load(QUrl.fromLocalFile(str(root / "runner" / "index.html")))
    QTimer.singleShot(10000, lambda: app.exit(3))
    code = app.exec()
sys.exit(code)
