video_account = ""
video_title = ""
video_description = ""
video_hashtags = []

while True:

    print("\n===== HỆ THỐNG KIỂM DUYỆT TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:

        case "1":

            video_account = input("Nhập tên tài khoản: ").strip()

            if video_account == "":
                print("Tên tài khoản không được rỗng")
                continue

            video_title = input("Nhập tiêu đề video: ").strip()

            video_description = input("Nhập mô tả video: ").strip()

            if video_description == "":
                print("Mô tả video không được rỗng")
                continue

            hashtag_input = input("Nhập hashtag (cách nhau bởi dấu phẩy): ")

            video_hashtags = hashtag_input.split(",")

            clean_hashtags = []

            for tag in video_hashtags:
                clean_hashtags.append(tag.strip())

            video_hashtags = clean_hashtags

            print("\n===== BÁO CÁO =====")
            print("Tài khoản:", video_account)
            print("Tiêu đề:", video_title.title())
            print("Mô tả:", video_description)

            print("Độ dài mô tả:", len(video_description))
            print("Số từ:", len(video_description.split()))

            print("Danh sách hashtag:", video_hashtags)
            print("Số hashtag:", len(video_hashtags))

            print("Mô tả chữ thường:")
            print(video_description.lower())

            print("Mô tả chữ hoa:")
            print(video_description.upper())

        case "2":

            account = input("Nhập tên tài khoản: ")

            if account.strip() == "":
                print("Tên tài khoản không được rỗng")
            else:
                print("Ban đầu:", account)
                print("Chuẩn hóa:", "@" + account.strip().lower())

        case "3":

            hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

            if hashtag == "":
                print("Hashtag không được rỗng")

            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng #")

            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")

            elif len(hashtag) < 2:
                print("Hashtag quá ngắn")

            else:

                valid = True

                for char in hashtag[1:]:

                    if not (char.isalnum() or char == "_"):
                        valid = False
                        break

                if valid:
                    print("Hashtag hợp lệ")
                    video_hashtags.append(hashtag)

                else:
                    print("Hashtag chứa ký tự không hợp lệ")

        case "4":

            if video_description == "":
                print("Chưa có mô tả video")
                continue

            old_word = input("Nhập từ khóa cần tìm: ")
            new_word = input("Nhập từ khóa thay thế: ")

            if old_word in video_description:

                count = video_description.count(old_word)

                new_description = video_description.replace(
                    old_word,
                    new_word
                )

                print("Mô tả mới:")
                print(new_description)

                print("Số lần xuất hiện:", count)

            else:
                print("Không tìm thấy từ khóa")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")