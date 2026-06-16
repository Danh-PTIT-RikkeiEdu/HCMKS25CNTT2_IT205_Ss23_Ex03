import datetime


def calculate_eta(flights_list, flight_id):
    found_flight = None
    for i in range(len(flights_list)):
        if flights_list[i].get("flight_id") == flight_id:
            found_flight = flights_list[i]
            break

    if found_flight is None:
        print("Không tìm thấy mã chuyến bay!")
        return

    depart_time_str = found_flight.get("depart_time")
    duration_min = found_flight.get("duration_min")

    depart_time = datetime.datetime.strptime(
        depart_time_str, "%Y-%m-%d %H:%M:%S")
    eta = depart_time + datetime.timedelta(minutes=duration_min)

    print(f"-> Chuyến bay {flight_id} cất cánh lúc: {depart_time_str}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta}")
