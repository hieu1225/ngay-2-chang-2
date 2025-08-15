import psycopg2
from psycopg2 import sql

class DatabaseManager:
    def __init__(self, dbname='movie_db', user='hieu', password='hieu', host='localhost'):
        """
        Khởi tạo kết nối đến database PostgreSQL.
        !!! THAY ĐỔI 'your_password' thành mật khẩu PostgreSQL của bạn !!!
        """
        try:
            self.conn = psycopg2.connect(
                dbname=dbname,
                user=user,
                password=password,
                host=host
            )
            self.cur = self.conn.cursor()
            print("Kết nối database thành công!")
        except psycopg2.OperationalError as e:
            print(f"Lỗi kết nối database: {e}")
            # Có thể thêm xử lý thoát ứng dụng ở đây nếu muốn
            self.conn = None
            self.cur = None

    def get_all_movies(self):
        """Lấy tất cả phim từ database, sắp xếp theo tên."""
        if not self.cur: return []
        self.cur.execute("SELECT id, title, director, release_year, genre, movie_url FROM movies ORDER BY title;")
        return self.cur.fetchall()

    def get_movie_by_id(self, movie_id):
        """Lấy thông tin một phim dựa vào ID."""
        if not self.cur: return None
        self.cur.execute("SELECT * FROM movies WHERE id = %s;", (movie_id,))
        return self.cur.fetchone()

    def add_movie(self, title, director, year, genre, url):
        """Thêm một phim mới vào database."""
        if not self.cur: return
        query = sql.SQL("""
            INSERT INTO movies (title, director, release_year, genre, movie_url)
            VALUES (%s, %s, %s, %s, %s);
        """)
        self.cur.execute(query, (title, director, year, genre, url))
        self.conn.commit()

    def update_movie(self, movie_id, title, director, year, genre, url):
        """Cập nhật thông tin một phim."""
        if not self.cur: return
        query = sql.SQL("""
            UPDATE movies
            SET title = %s, director = %s, release_year = %s, genre = %s, movie_url = %s
            WHERE id = %s;
        """)
        self.cur.execute(query, (title, director, year, genre, url, movie_id))
        self.conn.commit()

    def delete_movie(self, movie_id):
        """Xóa một phim khỏi database."""
        if not self.cur: return
        self.cur.execute("DELETE FROM movies WHERE id = %s;", (movie_id,))
        self.conn.commit()

    def close(self):
        """Đóng kết nối database."""
        if self.cur: self.cur.close()
        if self.conn: self.conn.close()
        print("Đã đóng kết nối database.")