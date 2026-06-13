
from datetime import datetime, timedelta

def calculate_eta(flights_list: list) -> None:
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    
    flight_id_input = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    

    target_flight = None
    for flight in flights_list:
        if flight["flight_id"].strip().upper() == flight_id_input:
            target_flight = flight
            break
            
    if not target_flight:
        print(f"Không tìm thấy chuyến bay nào có mã '{flight_id_input}'!")
        return

    depart_time_str = target_flight["depart_time"]
    duration_min = target_flight["duration_min"]

    try:
        depart_datetime = datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
        
        eta_datetime = depart_datetime + timedelta(minutes=duration_min)
        
        eta_str = eta_datetime.strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"-> Chuyến bay {flight_id_input} cất cánh lúc: {depart_time_str}")
        print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_str}")
        
    except ValueError as parse_error:
        print(f"Lỗi: Không thể chuyển đổi thời gian của chuyến bay này. Chi tiết: {parse_error}")