# INPUT:
# - Menu (1-5)
# - Mã đơn hàng (string)
# OUTPUT:
# - Danh sách đơn hàng "CODE - STATUS"
# - Thông báo gán / cập nhật / hủy
# - Thông báo lỗi
# TRẠNG THÁI:
# PENDING → ASSIGNED → DELIVERING → COMPLETED
# CANCELLED (không cập nhật tiếp)
# XỬ LÝ:
# - strip + upper để chuẩn hóa mã
# - tìm đơn theo mã (loop list)
# - split " - " để lấy status
# - kiểm tra trạng thái trước khi update

# START
# order_list
# WHILE True:
# nhập menu
# IF 1:
#   in danh sách
# IF 2:
#   tìm order
#   chỉ PENDING → đổi ASSIGNED
# IF 3:
#   ASSIGNED → DELIVERING → COMPLETED
#   sai trạng thái → báo lỗi
# IF 4:
#   PENDING/ASSIGNED → CANCELLED
#   còn lại → báo lỗi
# IF 5:
#   thoát
# END

order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    match choice:
        case '1':
            if not order_list:
                print('Đơn hàng đang trống')
            else:
                for i, order in enumerate(order_list, start=1):
                    print(f"{i}. {order}")

        case '2':
            order_code = input('Nhập mã đơn hàng: ').strip().upper()
            found = False

            for i in range(len(order_list)):
                parts = order_list[i].split(" - ")

                if parts[0] == order_code:
                    found = True

                    if parts[1] == 'PENDING':
                        order_list[i] = f'{order_code} - ASSIGNED'
                        print('Đã gán tài xế thành công')
                    else:
                        print("Chỉ có thể gán cho đơn PENDING")
                    break

            if not found:
                print('Không tìm thấy đơn hàng')

        case '3':
            order_code = input('Nhập mã đơn hàng: ').strip().upper()
            found = False

            for i in range(len(order_list)):
                parts = order_list[i].split(" - ")

                if parts[0] == order_code:
                    found = True
                    status = parts[1]

                    if status == 'ASSIGNED':
                        order_list[i] = f'{order_code} - DELIVERING'
                        print('Đã chuyển sang DELIVERING')

                    elif status == 'DELIVERING':
                        order_list[i] = f'{order_code} - COMPLETED'
                        print('Đã hoàn tất')

                    elif status == 'PENDING':
                        print('Chưa gán tài xế')

                    elif status == 'COMPLETED':
                        print('Đã hoàn tất')

                    elif status == 'CANCELLED':
                        print('Đã bị hủy')

                    break

            if not found:
                print('Không tìm thấy đơn hàng')

        case '4':
            order_code = input('Nhập mã đơn hàng: ').strip().upper()
            found = False

            for i in range(len(order_list)):
                parts = order_list[i].split(" - ")

                if parts[0] == order_code:
                    found = True
                    status = parts[1]

                    if status in ['PENDING', 'ASSIGNED']:
                        order_list[i] = f'{order_code} - CANCELLED'
                        print('Đã hủy đơn hàng')

                    elif status == 'DELIVERING':
                        print("Đang giao, không thể hủy")

                    elif status == 'COMPLETED':
                        print("Đã hoàn tất")

                    elif status == 'CANCELLED':
                        print("Đã bị hủy rồi")

                    break

            if not found:
                print('Không tìm thấy đơn hàng')

        case '5':
            print('Thoát chương trình')
            break

        case _:
            print('Lựa chọn không hợp lệ')
        




            






