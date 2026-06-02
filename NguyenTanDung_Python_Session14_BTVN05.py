"""
1. Phân tích Input/Output của các hàm:
   - find_student(records, student_id):
     * Input: Danh sách học viên (records), Mã cần tìm (student_id).
     * Output: Trả về vị trí (index) nếu tìm thấy, ngược lại trả về -1.
     * Luồng dữ liệu: Không thay đổi dữ liệu gốc.
   - display_statements(records):
     * Input: Danh sách học viên.
     * Output: In ra màn hình bảng sao kê kèm trạng thái tính toán dựa trên current_points.
   - redeem_rewards(records):
     * Input: Danh sách học viên. Nhập id và số điểm cần tiêu từ bàn phím.
     * Luồng dữ liệu: Thay đổi trực tiếp 'current_points' (giảm) và 'spent_points' (tăng) của học viên tìm thấy.
   - appeal_score(records):
     * Input: Danh sách học viên. Nhập id và điểm hoàn lại từ bàn phím.
     * Luồng dữ liệu: Giảm 'spent_points', tăng 'current_points' và tăng 'refunded_points'.
   - activate_multiplier(records):
     * Input: Danh sách học viên. Nhập id và hệ số mới từ bàn phím.
     * Luồng dữ liệu: Cập nhật giá trị 'multiplier'.
   - grade_assignment(records):
     * Input: Danh sách học viên. Nhập id và điểm gốc từ bàn phím.
     * Luồng dữ liệu: Tính điểm thực nhận = điểm gốc * multiplier, cộng vào 'current_points'.

2. Đề xuất giải pháp (Modular Design) & Lợi ích hàm phụ trợ:
   - Thiết kế hàm phụ trợ `find_student(records, student_id)` nhận nhiệm vụ tìm kiếm học viên sau khi 
     đã được chuẩn hóa mã (viết hoa).
   - Lợi ích: giúp tái sử dụng mã nguồn, tránh việc viết lặp đi lặp lại vòng lặp `for` tìm kiếm ở 
     cả 4 chức năng (2, 3, 4, 5). Nếu sau này cấu trúc tìm kiếm thay đổi (ví dụ tìm theo tên), ta chỉ 
     cần sửa duy nhất ở hàm này.

3. Thiết kế thuật toán (Pseudocode):
   * Chức năng 2 (Đổi điểm lấy phần thưởng):
     Bước 1: Nhập mã học viên -> Chuẩn hóa viết hoa.
     Bước 2: Tìm vị trí học viên bằng hàm find_student. Nếu bằng -1 -> Báo lỗi "Không tìm thấy...".
     Bước 3: Nhập số điểm cần tiêu.
     Bước 4: Kiểm tra bẫy dữ liệu âm/0 (Bẫy 5). Nếu không hợp lệ -> Báo lỗi và dừng.
     Bước 5: Kiểm tra bẫy điểm quá trán (Bẫy 2): Nếu điểm nhập > current_points -> Báo lỗi và dừng.
     Bước 6: Nếu hợp lệ, current_points -= điểm nhập; spent_points += điểm nhập. In thông báo thành công.

   * Chức năng 5 (Chấm bài):
     Bước 1: Nhập mã học viên -> Chuẩn hóa viết hoa.
     Bước 2: Tìm vị trí học viên bằng hàm find_student. Nếu bằng -1 -> Báo lỗi.
     Bước 3: Nhập số điểm gốc đạt được.
     Bước 4: Kiểm tra bẫy dữ liệu âm/0 (Bẫy 5). Nếu không hợp lệ -> Báo lỗi và dừng.
     Bước 5: Điểm thực nhận = Điểm gốc * học_viên['multiplier'].
     Bước 6: Học_viên['current_points'] += Điểm thực nhận. In thông báo.
"""

# Dữ liệu ban đầu đề bài cho
student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]

# Hàm phụ trợ tìm kiếm và chuẩn hóa mã học viên (Bẫy 1)
def find_student(records, student_id):
    # Bẫy 1: Chuẩn hóa mã nhập vào thành chữ in hoa (ví dụ: ra01 -> RA01)
    normalized_id = student_id.strip().upper()
    for index, student in enumerate(records):
        if student["student_id"] == normalized_id:
            return index
    return -1

# Chức năng 1: Hiển thị sao kê điểm số
def display_statements(records):
    print("\n--- SAO KÊ ĐIỂM SỐ ---")
    for i, sv in enumerate(records, 1):
        # Xác định trạng thái dựa trên số điểm hiện tại
        points = sv["current_points"]
        if points < 500:
            status = "Cần tích lũy thêm"
        elif points <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"
            
        print(f"{i}. Mã: {sv['student_id']} | Tên: {sv['name']} | "
              f"Hiện có: {points} | Đã tiêu: {sv['spent_points']} | "
              f"Hoàn trả: {sv['refunded_points']} | Hệ số: x{sv['multiplier']:.1f} | "
              f"Trạng thái: {status}")
    print("-" * 22)

# Chức năng 2: Đổi điểm lấy phần thưởng
def redeem_rewards(records):
    id_input = input("Nhập mã học viên đổi quà: ")
    idx = find_student(records, id_input)
    
    if idx == -1:
        print("Báo lỗi: \"Không tìm thấy hồ sơ học viên!\"")
        return

    # Nhập điểm và kiểm tra dữ liệu đầu vào là số
    points_str = input("Nhập số điểm cần tiêu: ")
    if not points_str.isdigit():
        print("Báo lỗi: \"Hệ thống yêu cầu nhập số nguyên dương.\"")
        return
        
    points_to_spend = int(points_str)
    
    # Bẫy 5: Lỗi nhập liệu âm hoặc số 0
    if points_to_spend <= 0:
        print("Báo lỗi: \"Hệ thống yêu cầu nhập số nguyên dương.\"")
        return
        
    # Bẫy 2: Tiêu điểm quá trán
    if points_to_spend > records[idx]["current_points"]:
        print("Báo lỗi: \"Số điểm không đủ để thực hiện giao dịch!\"")
        return
        
    # Xử lý nghiệp vụ hợp lệ
    records[idx]["current_points"] -= points_to_spend
    records[idx]["spent_points"] += points_to_spend
    print(f">> Giao dịch thành công! '{records[idx]['name']}' đã tiêu {points_to_spend} điểm. "
          f"Số dư còn lại: {records[idx]['current_points']} điểm.")

# Chức năng 3: Phúc khảo bài thi (Hoàn điểm)
def appeal_score(records):
    id_input = input("Nhập mã học viên cần phúc khảo: ")
    idx = find_student(records, id_input)
    
    if idx == -1:
        print("Báo lỗi: \"Không tìm thấy hồ sơ học viên!\"")
        return

    points_str = input("Nhập số điểm cần hoàn: ")
    if not points_str.isdigit():
        print("Báo lỗi: \"Hệ thống yêu cầu nhập số nguyên dương.\"")
        return
        
    points_to_refund = int(points_str)
    
    # Bẫy 5: Lỗi nhập liệu âm hoặc số 0
    if points_to_refund <= 0:
        print("Báo lỗi: \"Hệ thống yêu cầu nhập số nguyên dương.\"")
        return
        
    # Bẫy 3: Hoàn điểm ảo (vượt quá tổng số điểm đã tiêu spent_points)
    if points_to_refund > records[idx]["spent_points"]:
        print("Báo lỗi: \"Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!\"")
        return
        
    # Xử lý nghiệp vụ hợp lệ
    records[idx]["spent_points"] -= points_to_refund
    records[idx]["current_points"] += points_to_refund
    records[idx]["refunded_points"] += points_to_refund
    print(f">> Hoàn điểm thành công! '{records[idx]['name']}' được cộng lại {points_to_refund} điểm.")

# Chức năng 4: Kích hoạt hệ số nhân điểm
def activate_multiplier(records):
    id_input = input("Nhập mã học viên nhận hệ số: ")
    idx = find_student(records, id_input)
    
    if idx == -1:
        print("Báo lỗi: \"Không tìm thấy hồ sơ học viên!\"")
        return

    mult_input = input("Nhập hệ số nhân mới (1.0 - 3.0): ")
    
    # Bẫy 4: Hệ số lạm phát (kiểm tra kiểu số thực float và khoảng giá trị)
    try:
        new_mult = float(mult_input)
    except ValueError:
        print("Báo lỗi \"Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0\".")
        return
        
    if new_mult < 1.0 or new_mult > 3.0:
        print("Báo lỗi \"Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0\".")
        return
        
    # Xử lý nghiệp vụ hợp lệ
    records[idx]["multiplier"] = new_mult
    print(f">> Đã kích hoạt hệ số x{new_mult} cho học viên '{records[idx]['name']}'.")

# Chức năng 5: Chấm bài (Thêm điểm)
def grade_assignment(records):
    id_input = input("Nhập mã học viên vừa nộp bài: ")
    idx = find_student(records, id_input)
    
    if idx == -1:
        print("Báo lỗi: \"Không tìm thấy hồ sơ học viên!\"")
        return

    score_input = input("Nhập số điểm gốc đạt được: ")
    if not score_input.isdigit():
        print("Báo lỗi: \"Hệ thống yêu cầu nhập số nguyên dương.\"")
        return
        
    base_points = int(score_input)
    
    # Bẫy 5: Lỗi nhập liệu âm hoặc số 0
    if base_points <= 0:
        print("Báo lỗi: \"Hệ thống yêu cầu nhập số nguyên dương.\"")
        return
        
    # Xử lý nghiệp vụ hợp lệ có nhân hệ số
    current_multiplier = records[idx]["multiplier"]
    earned_points = int(base_points * current_multiplier)
    
    records[idx]["current_points"] += earned_points
    print(f">> Hệ số hiện tại của '{records[idx]['name']}' là x{current_multiplier}. Điểm thực nhận: {earned_points}.")
    print(f">> Đã cộng {earned_points} điểm vào tài khoản!")

# Hàm main điều hướng menu chương trình chính
def main():
    while True:
        print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
        print("1. Hiển thị sao kê điểm số")
        print("2. Đổi điểm lấy phần thưởng")
        print("3. Phúc khảo bài thi (Hoàn điểm)")
        print("4. Kích hoạt (Hệ số nhân điểm)")
        print("5. Chấm bài (thêm điểm)")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_statements(student_records)
        elif choice == "2":
            redeem_rewards(student_records)
        elif choice == "3":
            appeal_score(student_records)
        elif choice == "4":
            activate_multiplier(student_records)
        elif choice == "5":
            grade_assignment(student_records)
        elif choice == "6":
            print("chào tạm biệt và kết thúc vòng lặp.")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6.")

# Điểm khởi chạy của chương trình Python
if __name__ == "__main__":
    main()