# ================================
# FILE: ui/main_window.py
# ================================

from PySide6.QtCore import Qt, QSortFilterProxyModel
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableView,
    QHeaderView,
    QSplitter,
    QFrame,
    QMessageBox,
    QStatusBar,
    QProgressBar,
    QAbstractItemView,
    QLineEdit
)

from core.api_worker import ApiWorker
from core.config import BASE_URL

from models.post_table_model import PostTableModel

from ui.detail_panel import DetailPanel
from ui.post_form_dialog import PostFormDialog
from ui.styles import APP_STYLE


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Post Manager — Tugas 5 Threading & REST API"
        )

        self.resize(1100, 680)

        self._workers = []
        self._selected_post = None

        self.setStyleSheet(APP_STYLE)

        self._build_ui()

        self._load_posts()

    # ==========================================
    # UI
    # ==========================================

    def _build_ui(self):

        central = QWidget()

        self.setCentralWidget(central)

        vbox = QVBoxLayout(central)

        vbox.setContentsMargins(0, 0, 0, 0)
        vbox.setSpacing(0)

        # ======================================
        # TOP BAR
        # ======================================

        top = QFrame()

        top.setObjectName("topBar")
        top.setFixedHeight(52)

        tl = QHBoxLayout(top)

        tl.setContentsMargins(16, 0, 16, 0)
        tl.setSpacing(10)

        title = QLabel("⬡  Post Manager")
        title.setObjectName("appTitle")

        chip = QLabel("api.pahrul.my.id")
        chip.setObjectName("apiChip")

        tl.addWidget(title)
        tl.addWidget(chip)

        tl.addStretch()

        self._progress = QProgressBar()

        self._progress.setRange(0, 0)
        self._progress.setFixedWidth(80)
        self._progress.hide()

        tl.addWidget(self._progress)

        vbox.addWidget(top)

        # ======================================
        # SPLITTER
        # ======================================

        splitter = QSplitter(Qt.Horizontal)

        splitter.setHandleWidth(1)

        # ======================================
        # LEFT PANEL
        # ======================================

        left = QWidget()

        ll = QVBoxLayout(left)

        ll.setContentsMargins(0, 0, 0, 0)
        ll.setSpacing(0)

        # ======================================
        # TOOLBAR
        # ======================================

        tb = QFrame()

        tb.setObjectName("topBar")
        tb.setFixedHeight(48)

        tbl = QHBoxLayout(tb)

        tbl.setContentsMargins(10, 0, 12, 0)
        tbl.setSpacing(6)

        self._btn_refresh = QPushButton("↻ Refresh")
        self._btn_refresh.clicked.connect(
            self._load_posts
        )

        self._btn_add = QPushButton("+ Tambah")

        self._btn_add.setObjectName("addBtn")

        self._btn_add.clicked.connect(
            self._add_post
        )

        self._btn_edit = QPushButton("✎ Edit")

        self._btn_edit.setObjectName("editBtn")

        self._btn_edit.setEnabled(False)

        self._btn_edit.clicked.connect(
            self._edit_post
        )

        self._btn_del = QPushButton("✕ Hapus")

        self._btn_del.setObjectName("deleteBtn")

        self._btn_del.setEnabled(False)

        self._btn_del.clicked.connect(
            self._delete_post
        )

        self._search = QLineEdit()

        self._search.setObjectName("searchBox")

        self._search.setPlaceholderText(
            "🔍  Cari post…"
        )

        self._search.setFixedWidth(170)

        self._search.textChanged.connect(
            self._on_search
        )

        for w in (
            self._btn_refresh,
            self._btn_add,
            self._btn_edit,
            self._btn_del
        ):
            tbl.addWidget(w)

        tbl.addStretch()

        tbl.addWidget(self._search)

        ll.addWidget(tb)

        # ======================================
        # TABLE
        # ======================================

        self._model = PostTableModel()

        self._proxy = QSortFilterProxyModel()

        self._proxy.setSourceModel(
            self._model
        )

        self._proxy.setFilterCaseSensitivity(
            Qt.CaseInsensitive
        )

        self._proxy.setFilterKeyColumn(-1)

        self._table = QTableView()

        self._table.setModel(self._proxy)

        self._table.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self._table.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        self._table.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self._table.setShowGrid(False)

        self._table.verticalHeader().setVisible(False)

        self._table.verticalHeader().setDefaultSectionSize(42)

        self._table.setFocusPolicy(Qt.StrongFocus)

        hh = self._table.horizontalHeader()

        hh.setHighlightSections(False)

        hh.setSectionResizeMode(
            0,
            QHeaderView.Fixed
        )

        hh.setSectionResizeMode(
            1,
            QHeaderView.Stretch
        )

        hh.setSectionResizeMode(
            2,
            QHeaderView.ResizeToContents
        )

        hh.setSectionResizeMode(
            3,
            QHeaderView.Fixed
        )

        self._table.setColumnWidth(0, 55)

        self._table.setColumnWidth(3, 105)

        self._table.selectionModel().selectionChanged.connect(
            self._on_selection
        )

        self._table.doubleClicked.connect(
            lambda _: self._edit_post()
        )

        ll.addWidget(self._table)

        # ======================================
        # RIGHT PANEL
        # ======================================

        self._detail = DetailPanel()

        splitter.addWidget(left)

        splitter.addWidget(self._detail)

        splitter.setSizes([640, 440])

        splitter.setStretchFactor(0, 1)

        vbox.addWidget(splitter)

        # ======================================
        # STATUS BAR
        # ======================================

        sb = QStatusBar()

        self.setStatusBar(sb)

        self._lbl_status = QLabel("Siap")

        self._lbl_thread = QLabel()

        self._lbl_thread.setStyleSheet(
            "color: #4f8ef7;"
        )

        sb.addWidget(self._lbl_status)

        sb.addPermanentWidget(self._lbl_thread)

    # ==========================================
    # HELPERS
    # ==========================================

    def _set_busy(self, msg: str):

        self._progress.show()

        self._lbl_status.setText(
            f"⏳  {msg}"
        )

        self._lbl_status.setStyleSheet(
            "color: #4f8ef7;"
        )

        self._lbl_thread.setText(
            "▶ Worker thread berjalan"
        )

    def _set_idle(self, msg: str = "Siap", ok: bool = True):

        self._progress.hide()

        color = "#3ecf74" if ok else "#ef4444"

        self._lbl_status.setText(msg)

        self._lbl_status.setStyleSheet(
            f"color: {color};"
        )

        self._lbl_thread.setText("")

    def _on_search(self, text: str):

        self._proxy.setFilterFixedString(text)

    def _on_selection(self):

        idx = self._table.currentIndex()

        has = idx.isValid()

        self._btn_edit.setEnabled(has)

        self._btn_del.setEnabled(has)

        if has:

            src = self._proxy.mapToSource(idx)

            post = self._model.get_post(src.row())

            self._selected_post = post

            self._load_detail(post["id"])

    def _current_post(self):

        idx = self._table.currentIndex()

        if not idx.isValid():
            return None

        src = self._proxy.mapToSource(idx)

        return self._model.get_post(src.row())

    def _spawn(self, worker: ApiWorker):

        self._workers.append(worker)

        worker.finished.connect(
            lambda: self._workers.remove(worker)
            if worker in self._workers else None
        )

        worker.start()

    # ==========================================
    # GET ALL POSTS
    # ==========================================

    def _load_posts(self):

        self._set_busy(
            "Mengambil semua posts via GET…"
        )

        w = ApiWorker(
            "GET",
            BASE_URL
        )

        w.success.connect(
            self._on_posts_ok
        )

        w.error.connect(
            self._on_posts_err
        )

        self._spawn(w)

    def _on_posts_ok(self, data):

        posts = (
            data if isinstance(data, list)
            else data.get(
                "data",
                data.get("posts", [])
            )
        )

        self._model.set_posts(posts)

        self._selected_post = None

        self._btn_edit.setEnabled(False)

        self._btn_del.setEnabled(False)

        self._detail.clear()

        self._set_idle(
            f"✓  {len(posts)} posts berhasil dimuat",
            ok=True
        )

    def _on_posts_err(self, msg: str, code: int):

        self._set_idle(
            f"✕  Error {code}: {msg[:60]}",
            ok=False
        )

        QMessageBox.critical(
            self,
            "Gagal Memuat",
            f"[{code}] {msg}"
        )

    # ==========================================
    # GET DETAIL
    # ==========================================

    def _load_detail(self, post_id: int):

        self._detail.show_loading()

        w = ApiWorker(
            "GET",
            f"{BASE_URL}/{post_id}"
        )

        w.success.connect(
            self._detail.show_post
        )

        w.error.connect(
            lambda msg, _: self._detail.show_error(msg)
        )

        self._spawn(w)

    # ==========================================
    # ADD POST
    # ==========================================

    def _add_post(self):

        dlg = PostFormDialog(self)

        if dlg.exec() != QDialog.Accepted:
            return

        result = dlg.get_result()

        post = result.get(
            "post",
            result.get(
                "data",
                result
            )
        )

        if isinstance(post, dict) and post.get("id"):

            self._model.upsert_post(post)

            self._set_idle(
                f"✓  Post ditambahkan — ID dikembalikan server: {post['id']}",
                ok=True
            )

            QMessageBox.information(
                self,
                "Berhasil",
                f"Post baru berhasil ditambahkan!\n\nID yang dikembalikan server: {post['id']}"
            )

        else:
            self._load_posts()

    # ==========================================
    # EDIT POST
    # ==========================================

    def _edit_post(self):

        post = self._current_post()

        if not post:
            return

        dlg = PostFormDialog(
            self,
            post
        )

        if dlg.exec() != QDialog.Accepted:
            return

        result = dlg.get_result()

        updated = result.get(
            "post",
            result.get(
                "data",
                result
            )
        )

        if isinstance(updated, dict) and updated.get("id"):

            self._model.upsert_post(updated)

            self._detail.show_post(updated)

            self._set_idle(
                f"✓  Post ID {updated['id']} berhasil diperbarui",
                ok=True
            )

            QMessageBox.information(
                self,
                "Berhasil",
                "Post berhasil diperbarui!"
            )

        else:
            self._load_posts()

    # ==========================================
    # DELETE POST
    # ==========================================

    def _delete_post(self):

        post = self._current_post()

        if not post:
            return

        ret = QMessageBox.warning(
            self,
            "Konfirmasi Hapus",
            f'Hapus post ini?\n\n'
            f'"{post.get("title", "")}"  (ID: {post.get("id", "")})\n\n'
            f'⚠  Cascade delete — semua komentar ikut terhapus!',
            QMessageBox.Yes | QMessageBox.Cancel,
            QMessageBox.Cancel
        )

        if ret != QMessageBox.Yes:
            return

        post_id = post["id"]

        self._set_busy(
            f"Menghapus post ID {post_id} via DELETE…"
        )

        self._btn_del.setEnabled(False)

        w = ApiWorker(
            "DELETE",
            f"{BASE_URL}/{post_id}"
        )

        w.success.connect(
            lambda _: self._on_deleted(post_id)
        )

        w.error.connect(
            self._on_delete_err
        )

        self._spawn(w)

    def _on_deleted(self, post_id: int):

        self._model.remove_post(post_id)

        self._detail.clear()

        self._selected_post = None

        self._btn_edit.setEnabled(False)

        self._btn_del.setEnabled(False)

        self._set_idle(
            f"✓  Post ID {post_id} dihapus (cascade delete)",
            ok=True
        )

        QMessageBox.information(
            self,
            "Berhasil",
            f"Post ID {post_id} berhasil dihapus."
        )

    def _on_delete_err(self, msg: str, code: int):

        self._btn_del.setEnabled(True)

        self._set_idle(
            f"✕  Gagal hapus: {msg[:60]}",
            ok=False
        )

        QMessageBox.critical(
            self,
            "Gagal Menghapus",
            f"[{code}] {msg}"
        )

    def closeEvent(self, event):

        for w in list(self._workers):
            w.quit()

        event.accept()