from core.logistics import display_flights_and_logistics
from core.manager import add_new_flight
from utils.time_helper import calculate_eta
from utils.file_helper import create_log_folder

flights_list = [
    {"flight_id": "RA001", "passengers": 154,
        "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,
        "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]


def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")

        choice_input = input("Nhập lựa chọn của bạn: ").strip()

        try:
            choice = int(choice_input)
        except ValueError:
            print("Lỗi: Vui lòng nhập đúng chức năng từ 1 đến 5!")
            continue

        match choice:
            case 1:
                display_flights_and_logistics(flights_list)
            case 2:
                add_new_flight(flights_list)
            case 3:
                print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
                flight_id_input = input(
                    "Nhập mã chuyến bay cần tính: ").strip().upper()
                calculate_eta(flights_list, flight_id_input)
            case 4:
                print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
                create_log_folder("aviation_logs")
            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case _:
                print("Lỗi: Vui lòng nhập đúng chức năng từ 1 đến 5!")


if __name__ == "__main__":
    main()
