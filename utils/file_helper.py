import os


def create_log_folder(folder_name):
    is_exist = os.path.exists(folder_name)

    if is_exist:
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")
    else:
        print(
            f"[SYSTEM] Thư mục '{folder_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(folder_name)
        print("[SYSTEM] Tạo thư mục thành công!")
