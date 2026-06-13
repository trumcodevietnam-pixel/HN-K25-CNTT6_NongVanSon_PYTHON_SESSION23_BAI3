from datetime import datetime

def check_duplicate_id(flight_id: str, flights_list: list) -> bool:
    clean_id = flight_id.strip().upper()
    for flight in flights_list:
        if flight["flight_id"].strip().upper() == clean_id:
            return True
    return False

def add_flight(flights_list: list) -> None:
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    
    flight_id_input = input("Nhập mã chuyến bay: ").strip()
    if not flight_id_input:
        print("Lỗi: Mã chuyến bay không được để trống!")
        return

    if check_duplicate_id(flight_id_input, flights_list):
        print(f"Lỗi: Mã chuyến bay '{flight_id_input.upper()}' đã tồn tại trong hệ thống!")
        return

    try:
        passengers_input = int(input("Nhập số lượng hành khách: "))
        if passengers_input < 0:
            print("Lỗi: Số lượng hành khách không thể là số âm!")
            return
    except ValueError:
        print("Lỗi: Số lượng hành khách phải là một số nguyên hợp lệ!")
        return

    depart_time_input = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
    try:
        datetime.strptime(depart_time_input, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print("Lỗi: Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return

    try:
        duration_input = int(input("Nhập số phút bay: "))
        if duration_input <= 0:
            print("Lỗi: Thời gian bay phải lớn hơn 0 phút!")
            return
    except ValueError:
        print("Lỗi: Số phút bay phải là một số nguyên hợp lệ!")
        return

    new_flight = {
        "flight_id": flight_id_input.upper(),
        "passengers": passengers_input,
        "depart_time": depart_time_input,
        "duration_min": duration_input
    }
    flights_list.append(new_flight)
    print(f"Thêm chuyến bay {new_flight['flight_id']} thành công!")