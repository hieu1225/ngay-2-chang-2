import sys
import webbrowser # Import module để mở trình duyệt web
from PySide6.QtWidgets import QTableWidgetItem, QMessageBox

from database.db_manager import DatabaseManager
from ui.main_window_ui import MainWindowUI
from ui.movie_dialog_ui import MovieDialogUI

class AppController:
    """
    "Bộ não" của ứng dụng, chịu trách nhiệm kết nối giao diện người dùng (UI),
    xử lý logic nghiệp vụ và tương tác với cơ sở dữ liệu (Database).
    """
    def __init__(self):
        """Khởi tạo controller, tạo instance của UI và Database Manager."""
        # Kiểm tra kết nối DB trước khi khởi tạo UI
        self.db = DatabaseManager()
        if self.db.conn is None:
            QMessageBox.critical(
                None, 
                "Lỗi kết nối Database", 
                "Không thể kết nối đến PostgreSQL. Vui lòng kiểm tra lại cấu hình trong db_manager.py và đảm bảo server đang chạy."
            )
            sys.exit(1) # Thoát ứng dụng nếu không kết nối được DB

        self.ui = MainWindowUI()

        # Kết nối signals (tín hiệu từ UI) tới slots (hàm xử lý)
        self.connect_signals()
        
        # Tải dữ liệu ban đầu lên giao diện
        self.load_movies_to_table()

    def connect_signals(self):
        """Kết nối các sự kiện của widget với các hàm xử lý tương ứng."""
        self.ui.add_button.clicked.connect(self.show_add_dialog)
        self.ui.edit_button.clicked.connect(self.show_edit_dialog)
        self.ui.delete_button.clicked.connect(self.delete_movie)
        self.ui.watch_button.clicked.connect(self.watch_movie)
        self.ui.table_widget.doubleClicked.connect(self.watch_movie) # Double click cũng xem phim

    def load_movies_to_table(self):
        """Tải danh sách tất cả các phim từ database và hiển thị lên QTableWidget."""
        try:
            movies = self.db.get_all_movies()
        except Exception as e:
            QMessageBox.critical(self.ui, "Lỗi Database", f"Không thể tải danh sách phim: {e}")
            return
            
        table = self.ui.table_widget
        table.setRowCount(0) # Xóa tất cả các hàng cũ trước khi tải lại

        for row_index, movie in enumerate(movies):
            table.insertRow(row_index)
            # movie là một tuple: (id, title, director, year, genre, url)
            for col_index, data in enumerate(movie):
                item = QTableWidgetItem(str(data))
                table.setItem(row_index, col_index, item)

    def get_selected_movie_info(self):
        """
        Lấy thông tin (ID, URL, Tiêu đề) của phim đang được chọn trong bảng.
        Trả về None nếu không có phim nào được chọn.
        """
        selected_items = self.ui.table_widget.selectedItems()
        if not selected_items:
            QMessageBox.warning(self.ui, "Chưa chọn phim", "Vui lòng chọn một phim trong danh sách.")
            return None, None, None

        selected_row = selected_items[0].row()
        movie_id = int(self.ui.table_widget.item(selected_row, 0).text())
        movie_title = self.ui.table_widget.item(selected_row, 1).text()
        movie_url = self.ui.table_widget.item(selected_row, 5).text()
        
        return movie_id, movie_url, movie_title

    def show_add_dialog(self):
        """Hiển thị hộp thoại để thêm một bộ phim mới."""
        dialog = MovieDialogUI(self.ui)
        if dialog.exec(): # .exec() sẽ hiển thị dialog và đợi người dùng tương tác
            data = dialog.get_data()
            if not data['title'] or not data['url']:
                QMessageBox.warning(self.ui, "Thiếu thông tin", "Tên phim và Link phim không được để trống.")
                return
            
            # Gọi hàm trong db_manager để thêm phim
            self.db.add_movie(data['title'], data['director'], data['year'], data['genre'], data['url'])
            self.load_movies_to_table() # Tải lại bảng để hiển thị phim mới
            QMessageBox.information(self.ui, "Thành công", f"Đã thêm phim '{data['title']}' thành công.")

    def show_edit_dialog(self):
        """Hiển thị hộp thoại để sửa thông tin của phim đã chọn."""
        movie_id, _, _ = self.get_selected_movie_info()
        if movie_id is None:
            return

        movie_data = self.db.get_movie_by_id(movie_id)
        if not movie_data:
            QMessageBox.critical(self.ui, "Lỗi", f"Không tìm thấy phim với ID {movie_id} trong database.")
            return
            
        dialog = MovieDialogUI(self.ui, movie_data=movie_data)
        if dialog.exec():
            new_data = dialog.get_data()
            if not new_data['title'] or not new_data['url']:
                QMessageBox.warning(self.ui, "Thiếu thông tin", "Tên phim và Link phim không được để trống.")
                return

            # Gọi hàm trong db_manager để cập nhật phim
            self.db.update_movie(movie_id, new_data['title'], new_data['director'], new_data['year'], new_data['genre'], new_data['url'])
            self.load_movies_to_table()
            QMessageBox.information(self.ui, "Thành công", f"Đã cập nhật phim '{new_data['title']}' thành công.")


    def delete_movie(self):
        """Xóa bộ phim đã được chọn khỏi database."""
        movie_id, _, movie_title = self.get_selected_movie_info()
        if movie_id is None:
            return

        # Hiển thị hộp thoại xác nhận trước khi xóa
        reply = QMessageBox.question(
            self.ui,
            "Xác nhận xóa",
            f"Bạn có chắc chắn muốn xóa phim '{movie_title}' không?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.db.delete_movie(movie_id)
            self.load_movies_to_table()
            QMessageBox.information(self.ui, "Thành công", f"Đã xóa phim '{movie_title}'.")

    def watch_movie(self):
        """
        Lấy link của phim được chọn và mở nó trong trình duyệt web mặc định của hệ thống.
        Đây là phương pháp thay thế cho việc nhúng WebEngine.
        """
        _, movie_url, movie_title = self.get_selected_movie_info()
        
        if movie_url is None:
            return # Thoát nếu không có phim nào được chọn

        # Kiểm tra đơn giản xem URL có vẻ hợp lệ không
        if not movie_url.startswith(('http://', 'https://')):
            QMessageBox.warning(self.ui, "Link không hợp lệ", f"Link phim '{movie_url}' không phải là một địa chỉ web hợp lệ.")
            return

        print(f"Đang mở phim '{movie_title}' tại link: {movie_url}")
        try:
            # Dòng lệnh quan trọng: Mở URL bằng trình duyệt mặc định
            webbrowser.open(movie_url, new=2) # new=2 để mở trong tab mới nếu có thể
        except Exception as e:
            QMessageBox.critical(self.ui, "Lỗi", f"Không thể mở link phim. Lỗi: {e}")

    def run(self):
        """Hiển thị cửa sổ chính và bắt đầu chạy ứng dụng."""
        self.ui.show()

    def close_db_connection(self):
        """Đảm bảo kết nối database được đóng lại một cách an toàn khi thoát."""
        self.db.close()