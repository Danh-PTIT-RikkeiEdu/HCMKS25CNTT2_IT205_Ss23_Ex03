import datetime


def check_duplicate_id(flight_id, flights_list):
    for i in range(len(flights_list)):
        if flights_list[i].get("flight_id") == flight_id:
            return True
    return False


def add_new_flight(flights_list):
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")

    flight_id = input("Nhập mã chuyến bay: ").strip().upper()

    is_duplicate = check_duplicate_id(flight_id, flights_list)
    if is_duplicate:
        print("Lỗi: Mã chuyến bay đã tồn tại!")
        return flights_list

    try:
        passengers = int(input("Nhập số lượng hành khách: ").strip())
    except ValueError:
        print("Lỗi: Số lượng hành khách phải là số nguyên!")
        return flights_list

    depart_time_str = input(
        "Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
    try:
        datetime.datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return flights_list

    try:
        duration_min = int(input("Nhập số phút bay: ").strip())
    except ValueError:
        print("Lỗi: Số phút bay phải là số nguyên!")
        return flights_list

    new_flight = {
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }

    flights_list.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id} thành công!")

    return flights_list
