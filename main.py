import sys

from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Post Manager")
    app.setStyle("Fusion")

    pal = QPalette()

    for role, hex_color in [
        (QPalette.Window,          "#0e0f11"),
        (QPalette.WindowText,      "#f0f2f5"),
        (QPalette.Base,            "#15171a"),
        (QPalette.AlternateBase,   "#1c1f24"),
        (QPalette.Text,            "#f0f2f5"),
        (QPalette.Button,          "#1c1f24"),
        (QPalette.ButtonText,      "#f0f2f5"),
        (QPalette.BrightText,      "#ef4444"),
        (QPalette.Highlight,       "#0d1829"),
        (QPalette.HighlightedText, "#f0f2f5"),
        (QPalette.Link,            "#4f8ef7"),
        (QPalette.ToolTipBase,     "#1c1f24"),
        (QPalette.ToolTipText,     "#f0f2f5"),
    ]:
        pal.setColor(role, QColor(hex_color))

    app.setPalette(pal)

    win = MainWindow()
    win.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()