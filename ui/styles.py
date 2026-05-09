# ================================
# FILE: ui/styles.py
# ================================

APP_STYLE = """

* {
    font-family: 'Segoe UI', 'Inter', sans-serif;
    font-size: 13px;
}

QMainWindow, QWidget {
    background: #0e0f11;
    color: #f0f2f5;
}

/* ==========================================
   TOP BAR
========================================== */

#topBar {
    background: #15171a;
    border-bottom: 1px solid #22262e;
}

#appTitle {
    font-size: 15px;
    font-weight: 700;
    color: #f0f2f5;
    letter-spacing: 0.5px;
}

#apiChip {
    font-family: 'Consolas', 'JetBrains Mono', monospace;
    font-size: 10px;
    color: #4f8ef7;
    background: #0d1829;
    border: 1px solid #1e3258;
    padding: 2px 8px;
    border-radius: 10px;
}

/* ==========================================
   BUTTONS
========================================== */

QPushButton {
    background: #1c1f24;
    color: #d0d5de;
    border: 1px solid #2a2e38;
    border-radius: 6px;
    padding: 6px 14px;
    font-weight: 500;
}

QPushButton:hover {
    background: #242830;
    border-color: #4f8ef7;
    color: #f0f2f5;
}

QPushButton:pressed {
    background: #1a1e26;
}

QPushButton:disabled {
    color: #3a3f4a;
    border-color: #1e2028;
    background: #15171a;
}

#primaryBtn {
    background: #1a4c9e;
    border-color: #2563b0;
    color: #e8f0ff;
}

#primaryBtn:hover {
    background: #1e5cb8;
}

#primaryBtn:disabled {
    background: #111a2e;
    border-color: #1a2540;
    color: #2a3a5a;
}

#addBtn {
    background: #0c2518;
    border-color: #1a5c3a;
    color: #3ecf74;
}

#addBtn:hover {
    background: #0f3020;
    border-color: #3ecf74;
}

#editBtn {
    background: #1a1e26;
    border-color: #2a2e38;
    color: #9aa5b4;
}

#editBtn:hover {
    background: #1e2a3e;
    border-color: #4f8ef7;
    color: #7ab3f5;
}

#editBtn:disabled {
    color: #2e343f;
}

#deleteBtn {
    background: #1a0f0f;
    border-color: #3a1818;
    color: #7a3535;
}

#deleteBtn:hover {
    background: #2a1010;
    border-color: #ef4444;
    color: #ef4444;
}

#deleteBtn:disabled {
    color: #2e1a1a;
}

#cancelBtn {
    color: #6b7280;
}

#cancelBtn:hover {
    color: #9aa5b4;
}

/* ==========================================
   SEARCH BOX
========================================== */

#searchBox {
    background: #1c1f24;
    border: 1px solid #2a2e38;
    border-radius: 6px;
    padding: 6px 12px;
    color: #f0f2f5;
}

#searchBox:focus {
    border-color: #4f8ef7;
}

/* ==========================================
   TABLE
========================================== */

QTableView {
    background: #0e0f11;
    border: none;
    gridline-color: transparent;
    selection-background-color: #0d1829;
    selection-color: #f0f2f5;
    outline: none;
}

QTableView::item {
    padding: 3px 8px;
    border-bottom: 1px solid #16191e;
}

QTableView::item:selected {
    background: #0d1829;
}

QTableView::item:hover:!selected {
    background: #14161a;
}

QHeaderView::section {
    background: #15171a;
    color: #4a5568;
    border: none;
    border-bottom: 1px solid #22262e;
    padding: 8px 16px;
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

QHeaderView::section:first {
    padding-left: 16px;
}

/* ==========================================
   SCROLLBAR
========================================== */

QScrollBar:vertical {
    background: #0e0f11;
    width: 7px;
}

QScrollBar::handle:vertical {
    background: #2a2e38;
    border-radius: 3px;
    min-height: 30px;
}

QScrollBar::handle:vertical:hover {
    background: #383e4d;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0;
}

QScrollBar:horizontal {
    height: 0;
}

/* ==========================================
   DETAIL PANEL
========================================== */

#panelHeader {
    background: #15171a;
    border-bottom: 1px solid #22262e;
}

#panelTitle {
    font-size: 10px;
    font-weight: 700;
    color: #3a4252;
    letter-spacing: 0.12em;
}

#sep {
    color: #22262e;
}

#innerSep {
    color: #1a1e26;
}

#postTitle {
    font-size: 16px;
    font-weight: 700;
    color: #f0f2f5;
    line-height: 1.4;
}

#metaChip {
    font-family: 'Consolas', monospace;
    font-size: 11px;
    color: #4a5568;
    background: #15171a;
    border: 1px solid #22262e;
    border-radius: 4px;
    padding: 2px 8px;
}

#metaId {
    font-family: 'Consolas', monospace;
    font-size: 11px;
    color: #2e343f;
}

#sectionLabel {
    font-size: 10px;
    font-weight: 700;
    color: #2e343f;
    text-transform: uppercase;
    letter-spacing: 0.12em;
}

#bodyText {
    font-size: 13px;
    color: #8892a4;
    line-height: 1.6;
}

#placeholder {
    color: #2e343f;
    font-size: 13px;
    padding: 24px;
}

#errorText {
    color: #ef4444;
    font-size: 13px;
    padding: 16px;
}

#badge_published {
    font-size: 10px;
    font-weight: 700;
    color: #3ecf74;
    letter-spacing: 0.1em;
}

#badge_draft {
    font-size: 10px;
    font-weight: 700;
    color: #f59e0b;
    letter-spacing: 0.1em;
}

#commentCard {
    background: #14161a;
    border: 1px solid #22262e;
    border-radius: 7px;
}

#cName {
    font-size: 12px;
    font-weight: 600;
    color: #d0d5de;
}

#cEmail {
    font-size: 11px;
    color: #4f8ef7;
    font-family: 'Consolas', monospace;
}

#cBody {
    font-size: 12px;
    color: #6b7280;
    margin-top: 4px;
}

/* ==========================================
   DIALOG
========================================== */

QDialog {
    background: #13151a;
}

#dialogTitle {
    font-size: 15px;
    font-weight: 700;
    color: #f0f2f5;
}

QFormLayout QLabel {
    color: #6b7280;
    font-size: 12px;
}

QLineEdit,
QTextEdit,
QComboBox {
    background: #1c1f24;
    border: 1px solid #2a2e38;
    border-radius: 6px;
    padding: 7px 12px;
    color: #f0f2f5;
}

QLineEdit:focus,
QTextEdit:focus {
    border-color: #4f8ef7;
}

QComboBox {
    padding-right: 8px;
}

QComboBox::drop-down {
    border: none;
    width: 20px;
}

QComboBox QAbstractItemView {
    background: #1c1f24;
    border: 1px solid #2a2e38;
    selection-background-color: #0d1829;
}

#formError {
    color: #ef4444;
    background: #180d0d;
    border: 1px solid #3d1515;
    border-radius: 6px;
    padding: 10px 12px;
    font-size: 12px;
}

/* ==========================================
   STATUS BAR
========================================== */

QStatusBar {
    background: #13151a;
    border-top: 1px solid #22262e;
    color: #3a4252;
    font-size: 11px;
}

QStatusBar::item {
    border: none;
}

/* ==========================================
   PROGRESS BAR
========================================== */

QProgressBar {
    background: #1c1f24;
    border: none;
    border-radius: 2px;
    height: 3px;
    max-height: 3px;
}

QProgressBar::chunk {
    background: #4f8ef7;
}

/* ==========================================
   SPLITTER
========================================== */

QSplitter::handle {
    background: #22262e;
}

"""