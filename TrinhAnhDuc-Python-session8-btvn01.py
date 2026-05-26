# Khai bao bien luu du lieu video
video_account = ""
video_title = ""
video_description = ""
video_hashtags = []

# Vong lap menu chinh
while True:

    # Hien thi menu
    print("\n===== HỆ THỐNG KIỂM DUYỆT TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:

        # Chuc nang 1: Nhap du lieu va hien thi bao cao
        case "1":

            # Nhap ten tai khoan
            video_account = input("Nhập tên tài khoản: ").strip()

            # Validate rong
            if video_account == "":
                print("Tên tài khoản không được rỗng")
                continue

            # Nhap tieu de
            video_title = input("Nhập tiêu đề video: ").strip()

            # Nhap mo ta
            video_description = input("Nhập mô tả video: ").strip()

            # Validate rong
            if video_description == "":
                print("Mô tả video không được rỗng")
                continue

            # Nhap hashtag
            hashtag_input = input("Nhập hashtag (cách nhau bởi dấu phẩy): ")

            # Tach hashtag thanh list
            video_hashtags = hashtag_input.split(",")

            # Lam sach khoang trang
            clean_hashtags = []

            for tag in video_hashtags:
                clean_hashtags.append(tag.strip())

            video_hashtags = clean_hashtags

            # In bao cao
            print("\n===== BÁO CÁO =====")
            print("Tài khoản:", video_account)
            print("Tiêu đề:", video_title.title())
            print("Mô tả:", video_description)

            # Thong ke mo ta
            print("Độ dài mô tả:", len(video_description))
            print("Số từ:", len(video_description.split()))

            # Thong ke hashtag
            print("Danh sách hashtag:", video_hashtags)
            print("Số hashtag:", len(video_hashtags))

            # In mo ta dang chu thuong
            print("Mô tả chữ thường:")
            print(video_description.lower())

            # In mo ta dang chu hoa
            print("Mô tả chữ hoa:")
            print(video_description.upper())

        # Chuc nang 2: Chuan hoa ten tai khoan
        case "2":

            account = input("Nhập tên tài khoản: ")

            # Validate rong
            if account.strip() == "":
                print("Tên tài khoản không được rỗng")

            else:
                print("Ban đầu:", account)
                print("Chuẩn hóa:", "@" + account.strip().lower())

        # Chuc nang 3: Kiem tra hashtag hop le
        case "3":

            hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

            # Validate hashtag rong
            if hashtag == "":
                print("Hashtag không được rỗng")

            # Phai bat dau bang #
            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng #")

            # Khong duoc co khoang trang
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")

            # Do dai toi thieu
            elif len(hashtag) < 2:
                print("Hashtag quá ngắn")

            else:

                valid = True

                # Kiem tra ky tu hop le
                for char in hashtag[1:]:

                    if not (char.isalnum() or char == "_"):
                        valid = False
                        break

                if valid:
                    print("Hashtag hợp lệ")

                    # Them vao danh sach hashtag
                    video_hashtags.append(hashtag)

                else:
                    print("Hashtag chứa ký tự không hợp lệ")

        # Chuc nang 4: Tim va thay the tu khoa
        case "4":

            # Kiem tra da co mo ta chua
            if video_description == "":
                print("Chưa có mô tả video")
                continue

            # Nhap tu khoa
            old_word = input("Nhập từ khóa cần tìm: ")
            new_word = input("Nhập từ khóa thay thế: ")

            # Neu tim thay
            if old_word in video_description:

                # Dem so lan xuat hien
                count = video_description.count(old_word)

                # Thay the tu khoa
                new_description = video_description.replace(
                    old_word,
                    new_word
                )

                print("Mô tả mới:")
                print(new_description)

                print("Số lần xuất hiện:", count)

            else:
                print("Không tìm thấy từ khóa")

        # Chuc nang 5: Thoat chuong trinh
        case "5":
            print("Thoát chương trình")
            break

        # Truong hop nhap sai menu
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")