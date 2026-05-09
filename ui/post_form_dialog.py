from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QHBoxLayout,
    QPushButton
)

from core.api_worker import ApiWorker
from core.config import BASE_URL


class PostFormDialog(QDialog):

    def __init__(self, parent=None, post=None):
        super().__init__(parent)

        self._post = post
        self._worker = None
        self._result = {}

        self._build()

        if post:
            self._fill(post)

    def _build(self):

        edit = self._post is not None

        self.setWindowTitle(
            "Edit Post" if edit else "Tambah Post Baru"
        )

        self.setMinimumWidth(500)

        self.setModal(True)

        root = QVBoxLayout(self)

        root.setSpacing(16)

        root.setContentsMargins(24, 24, 24, 24)

        hdr = QLabel(
            "Edit Post" if edit else "Tambah Post Baru"
        )

        hdr.setObjectName("dialogTitle")

        root.addWidget(hdr)

        form = QFormLayout()

        form.setSpacing(10)

        form.setLabelAlignment(
            Qt.AlignRight | Qt.AlignVCenter
        )

        self._f_title = QLineEdit()
        self._f_title.setPlaceholderText(
            "Judul post…"
        )

        self._f_author = QLineEdit()
        self._f_author.setPlaceholderText(
            "Nama penulis…"
        )

        self._f_slug = QLineEdit()
        self._f_slug.setPlaceholderText(
            "url-friendly-slug"
        )

        self._f_status = QComboBox()

        self._f_status.addItems([
            "published",
            "draft"
        ])

        self._f_body = QTextEdit()

        self._f_body.setPlaceholderText(
            "Isi konten post…"
        )

        self._f_body.setFixedHeight(110)

        form.addRow(
            "Title *",
            self._f_title
        )

        form.addRow(
            "Author *",
            self._f_author
        )

        form.addRow(
            "Slug *",
            self._f_slug
        )

        form.addRow(
            "Status",
            self._f_status
        )

        form.addRow(
            "Body *",
            self._f_body
        )

        root.addLayout(form)

        if not edit:
            self._f_title.textChanged.connect(
                self._auto_slug
            )

        self._err_lbl = QLabel()

        self._err_lbl.setObjectName(
            "formError"
        )

        self._err_lbl.setWordWrap(True)

        self._err_lbl.hide()

        root.addWidget(self._err_lbl)

        btn_row = QHBoxLayout()

        btn_row.addStretch()

        self._btn_cancel = QPushButton("Batal")

        self._btn_cancel.setObjectName(
            "cancelBtn"
        )

        self._btn_cancel.clicked.connect(
            self.reject
        )

        self._btn_save = QPushButton("Simpan")

        self._btn_save.setObjectName(
            "primaryBtn"
        )

        self._btn_save.clicked.connect(
            self._submit
        )

        btn_row.addWidget(self._btn_cancel)

        btn_row.addWidget(self._btn_save)

        root.addLayout(btn_row)

    def _auto_slug(self, text):

        slug = text.lower().strip()

        slug = "".join(
            c if c.isalnum() or c == " "
            else ""
            for c in slug
        )

        slug = "-".join(slug.split())

        self._f_slug.setText(slug)

    def _fill(self, post):

        self._f_title.setText(
            post.get("title", "")
        )

        self._f_author.setText(
            post.get("author", "")
        )

        self._f_slug.setText(
            post.get("slug", "")
        )

        self._f_body.setPlainText(
            post.get("body", "")
        )

        self._f_status.setCurrentIndex(
            0 if post.get("status") == "published"
            else 1
        )

    def _submit(self):

        title = self._f_title.text().strip()

        author = self._f_author.text().strip()

        slug = self._f_slug.text().strip()

        status = self._f_status.currentText()

        body = self._f_body.toPlainText().strip()

        missing = [

            n for n, v in [

                ("Title", title),
                ("Author", author),
                ("Slug", slug),
                ("Body", body)

            ] if not v
        ]

        if missing:

            self._show_err(
                "Field wajib diisi: "
                + ", ".join(missing)
            )

            return

        self._btn_save.setEnabled(False)

        self._btn_save.setText("Menyimpan…")

        self._err_lbl.hide()

        payload = {
            "title": title,
            "author": author,
            "slug": slug,
            "status": status,
            "body": body
        }

        if self._post:

            method = "PUT"

            url = f"{BASE_URL}/{self._post['id']}"

        else:

            method = "POST"

            url = BASE_URL

        self._worker = ApiWorker(
            method,
            url,
            payload
        )

        self._worker.success.connect(
            self._on_ok
        )

        self._worker.error.connect(
            self._on_err
        )

        self._worker.start()

    def _on_ok(self, data):

        self._result = data

        self.accept()

    def _on_err(self, msg, code):

        self._btn_save.setEnabled(True)

        self._btn_save.setText("Simpan")

        self._show_err(
            f"[{code}] {msg}"
            if code else msg
        )

    def _show_err(self, msg):

        self._err_lbl.setText(msg)

        self._err_lbl.show()

    def get_result(self):

        return self._result