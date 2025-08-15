import sys
from PySide6.QtWidgets import QApplication
from logic.app_controller import AppController

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Khởi tạo "bộ não" của chương trình
    controller = AppController()
    
    # Hiển thị giao diện chính
    controller.run()
    
    # Bắt đầu vòng lặp sự kiện của ứng dụng
    exit_code = app.exec()
    
    # Đóng kết nối database trước khi thoát
    controller.close_db_connection()
    
    sys.exit(exit_code)