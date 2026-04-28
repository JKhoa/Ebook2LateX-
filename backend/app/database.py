import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Tải các biến môi trường từ tập tin .env
load_dotenv()

# Lấy chuỗi kết nối từ biến môi trường
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

# Tạo Engine: Đây là "nguồn" kết nối chính tới Database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# autocommit=False: Đảm bảo dữ liệu chỉ được lưu khi ta ra lệnh commit()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Tạo Base class: Các models (User, Document...) sẽ kế thừa từ đây
Base = declarative_base()
