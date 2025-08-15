from PySide6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QLineEdit,
                               QSpinBox, QDialogButtonBox, QLabel)
from PySide6.QtCore import Qt

class MovieDialogUI(QDialog):
    def __init__(self, parent=None, movie_data=None):
        super().__init__(parent)
        
        # Nếu có movie_data, là chế độ sửa, ngược lại là thêm
        title = "Sửa Thông Tin Phim" if movie_data else "Thêm Phim Mới"
        self.setWindowTitle(title)
        self.setMinimumWidth(400)

        layout = QVBoxLayout(self)
        form_layout = QFormLayout()

        self.title_edit = QLineEdit()
        self.director_edit = QLineEdit()
        self.year_spinbox = QSpinBox()
        self.year_spinbox.setRange(1900, 2100)
        self.year_spinbox.setValue(2023)
        self.genre_edit = QLineEdit()
        self.url_edit = QLineEdit()
        self.url_edit.setPlaceholderText("https://...")

        form_layout.addRow(QLabel("Tên phim:"), self.title_edit)
        form_layout.addRow(QLabel("Đạo diễn:"), self.director_edit)
        form_layout.addRow(QLabel("Năm sản xuất:"), self.year_spinbox)
        form_layout.addRow(QLabel("Thể loại:"), self.genre_edit)
        form_layout.addRow(QLabel("Link phim:"), self.url_edit)

        layout.addLayout(form_layout)

        # Nút OK và Cancel
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        layout.addWidget(self.button_box)

        # Kết nối tín hiệu
        self.button_box.accepted.connect(self.accept)
        self.button_box.rejected.connect(self.reject)

        # Nếu là chế độ sửa, điền dữ liệu cũ vào
        if movie_data:
            # movie_data là tuple (id, title, director, year, genre, url)
            self.title_edit.setText(movie_data[1])
            self.director_edit.setText(movie_data[2])
            self.year_spinbox.setValue(movie_data[3])
            self.genre_edit.setText(movie_data[4])
            self.url_edit.setText(movie_data[5])

    def get_data(self):
        """Lấy dữ liệu từ các ô nhập liệu."""
        return {
            "title": self.title_edit.text().strip(),
            "director": self.director_edit.text().strip(),
            "year": self.year_spinbox.value(),
            "genre": self.genre_edit.text().strip(),
            "url": self.url_edit.text().strip()
        }