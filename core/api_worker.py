import json
import urllib.request
import urllib.error

from PySide6.QtCore import QThread, Signal

from core.config import TIMEOUT


class ApiWorker(QThread):

    success = Signal(object)
    error = Signal(str, int)

    def __init__(self, method: str, url: str, payload: dict | None = None):
        super().__init__()
        self.method = method
        self.url = url
        self.payload = payload

    def run(self):
        try:
            data = json.dumps(self.payload).encode() if self.payload else None

            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json"
            }

            req = urllib.request.Request(
                self.url,
                data=data,
                headers=headers,
                method=self.method
            )

            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                body = resp.read().decode()
                self.success.emit(json.loads(body) if body.strip() else {})

        except urllib.error.HTTPError as e:

            body = e.read().decode()

            try:
                detail = json.loads(body)
            except Exception:
                detail = {"message": body}

            code = e.code
            msg = detail.get("message", str(detail))

            if code == 422:
                errors = detail.get("errors", {})
                parts = []

                for field, msgs in errors.items():
                    m = msgs[0] if isinstance(msgs, list) else msgs
                    parts.append(f"• {field}: {m}")

                if parts:
                    msg = "Validasi gagal:\n" + "\n".join(parts)

            self.error.emit(msg, code)

        except urllib.error.URLError as e:
            self.error.emit(f"Koneksi gagal: {e.reason}", 0)

        except TimeoutError:
            self.error.emit("Request timeout (>15 detik)", 0)

        except Exception as e:
            self.error.emit(str(e), 0)