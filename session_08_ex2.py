ten_shop = ""
ten_san_pham = ""
mo_ta = ""
danh_muc = ""
tu_khoa_chuoi = ""
ma_giam_gia_list = ""  
while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT SHOPEE =====")
    print("1. Nhập & thống kê sản phẩm")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm & thay thế trong mô tả")
    print("5. Thoát")

    lua_chon = input("Chọn (1-5): ")

    match lua_chon:
        case "1":
            ten_shop = input("Tên shop: ").strip()
            if ten_shop == "":
                print("Tên shop không được bỏ trống")
                continue

            ten_san_pham = input("Tên sản phẩm: ").strip().title()

            mo_ta = input("Mô tả: ").strip()
            if mo_ta == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            danh_muc = input("Danh mục: ").strip().lower()

            tu_khoa_chuoi = input("Từ khóa (phẩy): ")

            tu_khoa_sach = ""
            so_tu_khoa = 0

            for tk in tu_khoa_chuoi.split(","):
                tk = tk.strip()
                if tk != "":
                    if tu_khoa_sach != "":
                        tu_khoa_sach += " "
                    tu_khoa_sach += tk
                    so_tu_khoa += 1

            print("\n===== BÁO CÁO =====")
            print("Shop:", ten_shop)
            print("Sản phẩm:", ten_san_pham)
            print("Mô tả:", mo_ta)
            print("Độ dài:", len(mo_ta))
            print("Số từ:", len(mo_ta.split()))
            print("Danh mục:", danh_muc)
            print("Từ khóa:", tu_khoa_sach)
            print("Số từ khóa:", so_tu_khoa)
            print("Mô tả thường:", mo_ta.lower())
            print("Mô tả HOA:", mo_ta.upper())

        case "2":
            raw = input("Nhập tên shop: ")

            if raw.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            shop = raw.strip().lower()

            ket_qua = ""
            for c in shop:
                if c == " ":
                    ket_qua += "-"
                else:
                    ket_qua += c

            if not ket_qua.startswith("shop-"):
                ket_qua = "shop-" + ket_qua

            print("Chuẩn hóa:", ket_qua)

        case "3":
            ma = input("Nhập mã giảm giá: ")

            if ma == "":
                print("Không được rỗng")
                continue

            if " " in ma:
                print("Không được chứa khoảng trắng")
                continue

            if not (6 <= len(ma) <= 12):
                print("Độ dài phải 6-12")
                continue

            if not ma.isupper():
                print("Phải viết hoa")
                continue

            if not ma.isalnum():
                print("Chỉ chữ và số")
                continue

            if not ma.startswith("SALE"):
                print("Phải bắt đầu bằng SALE")
                continue

            print("Mã hợp lệ")

            if ma not in ma_giam_gia_list:
                if ma_giam_gia_list != "":
                    ma_giam_gia_list += " "
                ma_giam_gia_list += ma

            print("Danh sách mã:", ma_giam_gia_list)

        case "4":
            if mo_ta == "":
                print("Chưa có mô tả")
                continue

            tim = input("Từ cần tìm: ")
            thay = input("Từ thay: ")

            so_lan = mo_ta.count(tim)

            if so_lan == 0:
                print("Không tìm thấy")
            else:
                mo_ta = mo_ta.replace(tim, thay)
                print("Số lần:", so_lan)
                print("Mô tả mới:", mo_ta)

        case "5":
            print("Thoát chương trình")
            break
        
        case _:
            print("Lựa chọn không hợp lệ")
            continue