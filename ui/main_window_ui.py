from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                               QTableWidget, QTableWidgetItem, QPushButton,
                               QAbstractItemView, QHeaderView)
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize

class MainWindowUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Quản Lý Phim")
        self.setGeometry(100, 100, 900, 600)
        self.setMinimumSize(700, 400)

        # Main widget và layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Bảng hiển thị phim
        self.table_widget = QTableWidget()
        self.table_widget.setColumnCount(6)
        self.table_widget.setHorizontalHeaderLabels(["ID", "Tên Phim", "Đạo Diễn", "Năm SX", "Thể Loại", "Link Phim"])
        # Cấu hình bảng
        self.table_widget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table_widget.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table_widget.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table_widget.verticalHeader().setVisible(False)
        header = self.table_widget.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch) # Cột Tên Phim giãn ra
        header.setSectionResizeMode(5, QHeaderView.Stretch) # Cột Link Phim giãn ra
        self.table_widget.setColumnHidden(0, True) # Ẩn cột ID

        # Layout cho các nút bấm
        button_layout = QHBoxLayout()
        
        self.add_button = QPushButton("Thêm Phim")
        self.edit_button = QPushButton("Sửa Phim")
        self.delete_button = QPushButton("Xóa Phim")
        self.watch_button = QPushButton("▶ Xem Phim")
        
        # Thêm style cho nút "Xem Phim"
        self.watch_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50; /* Green */
                color: white;
                font-weight: bold;
                padding: 8px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addStretch() # Đẩy nút xem phim sang phải
        button_layout.addWidget(self.watch_button)

        # Thêm các widget vào layout chính
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.table_widget)