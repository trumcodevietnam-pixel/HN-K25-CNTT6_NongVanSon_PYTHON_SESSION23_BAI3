import math

def display_flights_and_logistics(flights_list: list) -> None:
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    
    if not flights_list:
        print("[THÔNG BÁO] Hiện chưa có chuyến bay nào trong hệ thống.")
        return

    for index, flight in enumerate(flights_list, start=1):
        flight_id = flight["flight_id"]
        depart_time = flight["depart_time"]
        passengers = flight["passengers"]
        
        required_water_boxes = math.ceil(passengers / 10)
        
        print(f"{index}. Mã: {flight_id} | Khởi hành: {depart_time} | "
            f"Số khách: {passengers:<3} | Dự phòng: {required_water_boxes} thùng nước.")