from PySide6.QtCore import Qt, QModelIndex, QAbstractTableModel
from PySide6.QtGui import QColor, QFont

COLUMNS = ["ID", "Title", "Author", "Status"]


class PostTableModel(QAbstractTableModel):

    def __init__(self):
        super().__init__()
        self._rows = []

    def rowCount(self, parent=QModelIndex()):
        return len(self._rows)

    def columnCount(self, parent=QModelIndex()):
        return len(COLUMNS)

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if orientation == Qt.Horizontal and role == Qt.DisplayRole:
            return COLUMNS[section]

    def data(self, index, role=Qt.DisplayRole):

        if not index.isValid():
            return None

        row = self._rows[index.row()]
        col = index.column()

        if role == Qt.DisplayRole:

            if col == 0:
                return str(row.get("id", ""))

            if col == 1:
                return row.get("title", "")

            if col == 2:
                return row.get("author", "")

            if col == 3:
                return row.get("status", "").capitalize()

        if role == Qt.ForegroundRole:

            if col == 3:
                return QColor("#3ecf74") if row.get("status") == "published" else QColor("#f59e0b")

            if col == 0:
                return QColor("#5c6778")

        if role == Qt.TextAlignmentRole:

            if col in (0, 3):
                return Qt.AlignCenter

        if role == Qt.FontRole and col == 3:
            f = QFont()
            f.setWeight(QFont.Medium)
            return f

        if role == Qt.UserRole:
            return row

        return None

    def set_posts(self, posts):
        self.beginResetModel()
        self._rows = posts
        self.endResetModel()

    def get_post(self, row):
        return self._rows[row] if 0 <= row < len(self._rows) else {}

    def remove_post(self, post_id):

        for i, p in enumerate(self._rows):

            if p.get("id") == post_id:
                self.beginRemoveRows(QModelIndex(), i, i)
                self._rows.pop(i)
                self.endRemoveRows()
                return

    def upsert_post(self, post):

        pid = post.get("id")

        for i, p in enumerate(self._rows):

            if p.get("id") == pid:
                self._rows[i] = post
                self.dataChanged.emit(self.index(i, 0), self.index(i, 3))
                return

        self.beginInsertRows(QModelIndex(), 0, 0)
        self._rows.insert(0, post)
        self.endInsertRows()