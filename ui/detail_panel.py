from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QFrame,
    QHBoxLayout,
    QScrollArea
)


class DetailPanel(QWidget):

    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        hdr = QFrame()
        hdr.setObjectName("panelHeader")
        hdr.setFixedHeight(48)

        hl = QHBoxLayout(hdr)
        hl.setContentsMargins(16, 0, 16, 0)

        lbl = QLabel("DETAIL POST")
        lbl.setObjectName("panelTitle")

        hl.addWidget(lbl)

        root.addWidget(hdr)

        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setObjectName("sep")

        root.addWidget(sep)

        scroll = QScrollArea()

        scroll.setWidgetResizable(True)

        scroll.setFrameShape(QFrame.NoFrame)

        scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )

        self._body_widget = QWidget()

        self._body_layout = QVBoxLayout(
            self._body_widget
        )

        self._body_layout.setContentsMargins(
            16, 16, 16, 24
        )

        self._body_layout.setSpacing(12)

        scroll.setWidget(self._body_widget)

        root.addWidget(scroll)

        self._show_placeholder()

    def _clear(self):

        while self._body_layout.count():

            item = self._body_layout.takeAt(0)

            if item.widget():
                item.widget().deleteLater()

    def _show_placeholder(self):

        self._clear()

        lbl = QLabel(
            "← Pilih post dari tabel\nuntuk melihat detail"
        )

        lbl.setObjectName("placeholder")

        lbl.setAlignment(Qt.AlignCenter)

        lbl.setWordWrap(True)

        self._body_layout.addStretch()

        self._body_layout.addWidget(lbl)

        self._body_layout.addStretch()

    def show_loading(self):

        self._clear()

        lbl = QLabel("⏳  Memuat detail...")

        lbl.setObjectName("placeholder")

        lbl.setAlignment(Qt.AlignCenter)

        self._body_layout.addStretch()

        self._body_layout.addWidget(lbl)

        self._body_layout.addStretch()

    def show_error(self, msg: str):

        self._clear()

        lbl = QLabel(
            f"⚠  Gagal memuat:\n{msg}"
        )

        lbl.setObjectName("errorText")

        lbl.setAlignment(Qt.AlignCenter)

        lbl.setWordWrap(True)

        self._body_layout.addStretch()

        self._body_layout.addWidget(lbl)

        self._body_layout.addStretch()

    def clear(self):
        self._show_placeholder()

    def show_post(self, data: dict):

        self._clear()

        post = data.get("post", data)

        comments = data.get("comments", [])

        status = post.get("status", "draft")

        badge = QLabel(
            "● PUBLISHED"
            if status == "published"
            else "○ DRAFT"
        )

        badge.setObjectName(
            "badge_" + status
        )

        self._body_layout.addWidget(badge)

        title_lbl = QLabel(
            post.get("title", "(tanpa judul)")
        )

        title_lbl.setObjectName("postTitle")

        title_lbl.setWordWrap(True)

        self._body_layout.addWidget(title_lbl)

        for icon, value in [

            ("👤", post.get("author", "")),

            ("🔗", post.get("slug", ""))

        ]:

            row = QHBoxLayout()

            row.setSpacing(6)

            il = QLabel(icon)

            il.setFixedWidth(18)

            vl = QLabel(str(value))

            vl.setObjectName("metaChip")

            vl.setTextInteractionFlags(
                Qt.TextSelectableByMouse
            )

            row.addWidget(il)

            row.addWidget(vl)

            row.addStretch()

            self._body_layout.addLayout(row)

        id_lbl = QLabel(
            f"ID: {post.get('id', '')}"
        )

        id_lbl.setObjectName("metaId")

        self._body_layout.addWidget(id_lbl)

        self._add_sep()

        self._add_section_label("Konten")

        body_lbl = QLabel(
            post.get("body", "")
        )

        body_lbl.setObjectName("bodyText")

        body_lbl.setWordWrap(True)

        body_lbl.setTextInteractionFlags(
            Qt.TextSelectableByMouse
        )

        self._body_layout.addWidget(body_lbl)

        self._add_sep()

        self._add_section_label(
            f"Komentar ({len(comments)})"
        )

        if comments:

            for c in comments:

                card = QFrame()

                card.setObjectName(
                    "commentCard"
                )

                cl = QVBoxLayout(card)

                cl.setContentsMargins(
                    12, 10, 12, 10
                )

                cl.setSpacing(3)

                nl = QLabel(
                    c.get("name", "Anonim")
                )

                nl.setObjectName("cName")

                el = QLabel(
                    c.get("email", "")
                )

                el.setObjectName("cEmail")

                bl = QLabel(
                    c.get("body", "")
                )

                bl.setObjectName("cBody")

                bl.setWordWrap(True)

                cl.addWidget(nl)

                cl.addWidget(el)

                cl.addWidget(bl)

                self._body_layout.addWidget(card)

        else:

            no = QLabel(
                "Belum ada komentar."
            )

            no.setObjectName("placeholder")

            no.setAlignment(Qt.AlignCenter)

            self._body_layout.addWidget(no)

        self._body_layout.addStretch()

    def _add_sep(self):

        sep = QFrame()

        sep.setFrameShape(QFrame.HLine)

        sep.setObjectName("innerSep")

        self._body_layout.addWidget(sep)

    def _add_section_label(self, text: str):

        lbl = QLabel(text)

        lbl.setObjectName("sectionLabel")

        self._body_layout.addWidget(lbl)