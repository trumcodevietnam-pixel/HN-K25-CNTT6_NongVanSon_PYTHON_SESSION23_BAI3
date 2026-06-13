
import os

def create_log_directory(directory_name: str = "aviation_logs") -> None:

    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    
    if os.path.exists(directory_name):
        print(f"[SYSTEM] Thư mục '{directory_name}' đã tồn tại, bỏ qua bước khởi tạo.")
    else:
        print(f"[SYSTEM] Thư mục '{directory_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        try:
            os.mkdir(directory_name)
            print("[SYSTEM] Tạo thư mục thành công!")
        except OSError as sys_error:
            print(f"[SYSTEM ERROR] Có lỗi xảy ra trong quá trình ghi đĩa: {sys_error}")