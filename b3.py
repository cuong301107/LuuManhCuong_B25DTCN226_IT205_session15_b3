available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0


def calculate_cost(count, ticket_class):
    """
    Tính tổng chi phí vé máy bay.
    param count: int - số lượng vé
    param ticket_class: int - 1 Economy, 2 Business
    return: float - tổng tiền sau phí dịch vụ
    """
    if ticket_class == 1:
        price = BASE_PRICE
    else:
        price = BASE_PRICE * 1.5

    bill = price * count
    service = bill * 0.05
    total = bill + service
    return total


def book_tickets():
    global available_seats, flight_revenue

    print("--- ĐẶT VÉ MÁY BAY ---")
    try:
        count = int(input("Nhập số lượng vé: "))
        if count <= 0:
            print("Số lượng vé phải lớn hơn 0!")
            return

        ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
        if ticket_class not in (1, 2):
            print("Hạng vé không hợp lệ!")
            return

        if count > available_seats:
            print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
            return

        total_bill = calculate_cost(count, ticket_class)

        # cập nhật dữ liệu
        available_seats -= count
        flight_revenue += total_bill

        class_name = "Economy" if ticket_class == 1 else "Business"
        base_price = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5
        bill = base_price * count
        service = bill * 0.05

        print(f"""
-> Xác nhận đặt chỗ:
Số lượng: {count} | Hạng: {class_name}
Tạm tính: ${bill}
Phí dịch vụ (5%): ${service}
Tổng thanh toán: ${total_bill}
Đặt vé thành công! Ghế trống còn lại: {available_seats}
""")

    except ValueError:
        print("Dữ liệu nhập không hợp lệ!")


def refund_tickets():
    global available_seats, flight_revenue

    print("--- HỦY VÉ & HOÀN TIỀN ---")
    try:
        count = int(input("Nhập số lượng vé muốn hủy: "))
        if count <= 0:
            print("Số lượng vé phải lớn hơn 0!")
            return

        # ghost refund check
        if available_seats + count > 50:
            print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
            return

        refund_money = count * BASE_PRICE * 0.8

        available_seats += count
        flight_revenue -= refund_money

        print(f"""
Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_money}
Ghế trống hiện tại: {available_seats}
""")

    except ValueError:
        print("Dữ liệu nhập không hợp lệ!")


def show_status():
    """
    In ra báo cáo tình trạng chuyến bay VN2026.
    """
    booked = 50 - available_seats
    print(f"""
--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---
Sức chứa tối đa: 50
Ghế đã đặt: {booked}
Ghế trống: {available_seats}
Tổng doanh thu hiện tại: ${flight_revenue}
""")


def main():
    while True:
        choice = input("""
============= SKYBOOKING SYSTEM =============
Chuyến bay: VN2026 | Khởi hành: Hà Nội
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================
Chọn chức năng (1-4): """)

        if not choice.isdigit():
            print("Vui lòng nhập số từ 1 đến 4.")
            continue

        choice = int(choice)

        if choice == 1:
            book_tickets()
        elif choice == 2:
            refund_tickets()
        elif choice == 3:
            show_status()
        elif choice == 4:
            print("Hệ thống đã đóng. Tạm biệt!")
            break
        else:
            print("Sai cú pháp, vui lòng nhập lại!")


main()
