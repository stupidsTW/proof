import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont, QTextCharFormat
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class ProofreadingApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("校稿工具")
        self.setGeometry(100, 100, 1000, 700)

        # 六種校稿顏色
        self.proof_colors = {
            "校稿1": QColor("#E74C3C"),  # 紅
            "校稿2": QColor("#3498DB"),  # 藍
            "校稿3": QColor("#27AE60"),  # 綠
            "校稿4": QColor("#F39C12"),  # 橘
            "校稿5": QColor("#9B59B6"),  # 紫
            "校稿6": QColor("#1ABC9C"),  # 青
        }
        self.delete_color = QColor("#999999")

        # 字級
        self.base_font_size = 14
        self.current_font_size = self.base_font_size

        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        outer_layout = QHBoxLayout(central_widget)

        # 左側按鈕區
        sidebar = QVBoxLayout()
        sidebar.setSpacing(8)
        sidebar.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.btn_delete = QPushButton("刪除")
        self.btn_restore = QPushButton("回復")
        self.btn_proof1 = QPushButton("校稿1")
        self.btn_proof2 = QPushButton("校稿2")
        self.btn_proof3 = QPushButton("校稿3")
        self.btn_proof4 = QPushButton("校稿4")
        self.btn_proof5 = QPushButton("校稿5")
        self.btn_proof6 = QPushButton("校稿6")
        self.btn_clean = QPushButton("清稿")
        self.btn_zoom_in = QPushButton("放大")
        self.btn_zoom_out = QPushButton("縮小")
        self.btn_zoom_reset = QPushButton("預設字級")

        # 設定校稿按鈕樣式
        self.style_proof_button(self.btn_proof1, "校稿1")
        self.style_proof_button(self.btn_proof2, "校稿2")
        self.style_proof_button(self.btn_proof3, "校稿3")
        self.style_proof_button(self.btn_proof4, "校稿4")
        self.style_proof_button(self.btn_proof5, "校稿5")
        self.style_proof_button(self.btn_proof6, "校稿6")

        buttons = [
            self.btn_delete,
            self.btn_restore,
            self.btn_proof1,
            self.btn_proof2,
            self.btn_proof3,
            self.btn_proof4,
            self.btn_proof5,
            self.btn_proof6,
            self.btn_clean,
            self.btn_zoom_in,
            self.btn_zoom_out,
            self.btn_zoom_reset,
        ]
        for btn in buttons:
            btn.setMinimumWidth(90)
            btn.setMinimumHeight(36)
            sidebar.addWidget(btn)
        sidebar.addStretch()

        # 右側編輯區
        editor_layout = QVBoxLayout()

        # 原始文字編輯區
        editor_layout.addWidget(QLabel("原始文字："))
        self.source_edit = QTextEdit()
        self.source_edit.setPlaceholderText("請在此貼入原始文字...")
        self.source_edit.setFont(QFont("Microsoft JhengHei", self.current_font_size))
        editor_layout.addWidget(self.source_edit)

        # 清稿結果顯示區
        editor_layout.addWidget(QLabel("清稿結果："))
        self.result_edit = QTextEdit()
        self.result_edit.setReadOnly(True)
        self.result_edit.setFont(QFont("Microsoft JhengHei", self.current_font_size))
        editor_layout.addWidget(self.result_edit)

        outer_layout.addLayout(sidebar)
        outer_layout.addLayout(editor_layout, stretch=1)

        # 連結按鈕事件
        self.btn_delete.clicked.connect(self.apply_delete)
        self.btn_restore.clicked.connect(self.apply_restore)
        self.btn_proof1.clicked.connect(lambda: self.apply_proof_color("校稿1"))
        self.btn_proof2.clicked.connect(lambda: self.apply_proof_color("校稿2"))
        self.btn_proof3.clicked.connect(lambda: self.apply_proof_color("校稿3"))
        self.btn_proof4.clicked.connect(lambda: self.apply_proof_color("校稿4"))
        self.btn_proof5.clicked.connect(lambda: self.apply_proof_color("校稿5"))
        self.btn_proof6.clicked.connect(lambda: self.apply_proof_color("校稿6"))
        self.btn_clean.clicked.connect(self.clean_draft)
        self.btn_zoom_in.clicked.connect(self.zoom_in)
        self.btn_zoom_out.clicked.connect(self.zoom_out)
        self.btn_zoom_reset.clicked.connect(self.zoom_reset)

    def style_proof_button(self, btn, mode):
        color = self.proof_colors[mode].name()
        btn.setStyleSheet(
            f"QPushButton {{ background-color: {color}; color: white; }}"
            f"QPushButton:hover {{ background-color: {color}; color: white; }}"
            f"QPushButton:pressed {{ background-color: {color}; color: white; }}"
        )

    def apply_delete(self):
        cursor = self.source_edit.textCursor()
        if not cursor.hasSelection():
            QMessageBox.information(self, "提示", "請先選取要刪除的文字")
            return

        fmt = QTextCharFormat()
        fmt.setForeground(self.delete_color)
        fmt.setFontStrikeOut(True)
        cursor.mergeCharFormat(fmt)

    def apply_restore(self):
        cursor = self.source_edit.textCursor()
        if not cursor.hasSelection():
            QMessageBox.information(self, "提示", "請先選取要回復的文字")
            return

        fmt = QTextCharFormat()
        fmt.setForeground(QColor("#000000"))
        fmt.setFontStrikeOut(False)
        cursor.mergeCharFormat(fmt)

    def apply_proof_color(self, mode):
        cursor = self.source_edit.textCursor()
        if not cursor.hasSelection():
            QMessageBox.information(self, "提示", "請先選取要校稿的文字")
            return

        color = self.proof_colors[mode]
        fmt = QTextCharFormat()
        fmt.setForeground(color)
        cursor.mergeCharFormat(fmt)

    def zoom_in(self):
        self.current_font_size += 2
        self.update_font_size()

    def zoom_out(self):
        if self.current_font_size > 8:
            self.current_font_size -= 2
            self.update_font_size()

    def zoom_reset(self):
        self.current_font_size = self.base_font_size
        self.update_font_size()

    def update_font_size(self):
        self.source_edit.setFont(QFont("Microsoft JhengHei", self.current_font_size))
        self.result_edit.setFont(QFont("Microsoft JhengHei", self.current_font_size))

    def clean_draft(self):
        doc = self.source_edit.document()
        result = []

        block = doc.begin()
        while block.isValid():
            it = block.begin()
            while not it.atEnd():
                fragment = it.fragment()
                fmt = fragment.charFormat()
                if not fmt.fontStrikeOut():
                    result.append(fragment.text())
                it += 1

            block = block.next()
            if block.isValid():
                result.append("\n")

        self.result_edit.setPlainText("".join(result))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProofreadingApp()
    window.show()
    sys.exit(app.exec())
