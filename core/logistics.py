import math


def display_flights_and_logistics(flights_list):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for i in range(len(flights_list)):
        current_flight = flights_list[i]

        flight_id = current_flight.get("flight_id")
        depart_time = current_flight.get("depart_time")
        passengers = current_flight.get("passengers")

        water_boxes = math.ceil(passengers / 10)

        print(f"{i + 1}. Mã: {flight_id} | Khởi hành: {depart_time} | Số khách: {passengers} | Hộp nước: {water_boxes}")
