# Câu 1: Phân loại hàng hóa

quantity = int(input("Nhập số lượng tồn kho: "))

if quantity >= 50:
    print('Tình trạng: Hàng đầy kho')
elif 10 <= quantity < 50:
    print('Tình trạng: Mức an toàn')
else:
    print('Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm')


# Câu 2:Thống kê hàng lỗi thu hồi
total_product = 0
while True:
    quantity_pro = int(input("Nhập số lượng hàng lỗi:"))
    if quantity_pro == -1:
        print("Đã thống kê xong")
        break
    else:
        total_product += quantity_pro

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_product}")

# Câu 3: Xác thực lệnh xuất kho
ton_kho = 100 
while True:
    quantity_out = int(input("Nhập số lượng muốn xuất:"))
    if quantity_out < 0:
        print("Không được nhập số âm")
        continue
    if quantity_out > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue
    if 0 < quantity_out < 100:
        print("Xuất kho thành công")
        print(f"Tồn kho còn lại: {ton_kho - quantity_out}")
        break


