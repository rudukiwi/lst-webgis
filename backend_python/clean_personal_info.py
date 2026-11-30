import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_PASSWORD = os.getenv("DB_PASSWORD")

if not DB_PASSWORD:
    raise RuntimeError("Thiếu DB_PASSWORD. Không thể chạy script.")

conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME", "lst-hcm"),
    user=os.getenv("DB_USER", "postgres"),
    password=DB_PASSWORD,
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5432")
)

cur = conn.cursor()

# Xóa hoặc ẩn danh hóa thông tin cá nhân trong bảng nguoi_dung
cur.execute("UPDATE nguoi_dung SET email='admin@webgis.local' WHERE ten_dang_nhap='admin123'")
cur.execute("UPDATE nguoi_dung SET ten_dang_nhap='viewer', email='viewer@webgis.local' WHERE ten_dang_nhap='khoi'")
conn.commit()

cur.execute("SELECT ma_nguoi_dung, ten_dang_nhap, email, vai_tro FROM nguoi_dung")
rows = cur.fetchall()

print("Users after cleaning:")
for r in rows:
    print(r)

cur.close()
conn.close()