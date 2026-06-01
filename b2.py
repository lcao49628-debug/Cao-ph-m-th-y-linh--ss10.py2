playlist = []

while True:
    choice = input("""
        =========================================
            PLAYLIST MANAGEMENT SYSTEM
        =========================================
        1. Thêm bài hát
        2. Xem danh sách phát
        3. Xóa bài hát
        4. Sắp xếp và Trích xuất
        5. Thoát
        =========================================
        Mời bạn chọn chức năng (1-5):
        """)

    match choice:
        case "1":
            sub_choice = input("""
            1. Thêm vào cuối danh sách
            2. Chèn vào vị trí bất kỳ

            Lựa chọn:
        """)

            if sub_choice == "1":
                song_name = input("Nhập tên bài hát: ")
                playlist.append(song_name)
                print("Thêm bài hát thành công")
                print("Số lượng bài hát:", len(playlist))
            elif sub_choice == "2":
                song_name = input("Nhập tên bài hát: ")
                try:
                    index = int(input("Nhập vị trí muốn chèn: "))

                    if index < 0 or index > len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        playlist.insert(index, song_name)
                        print("Chèn bài hát thành công")
                        print("Số lượng bài hát:", len(playlist))
                except ValueError:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "2":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("===== DANH SÁCH PHÁT =====")
                for index, song in enumerate(playlist, start=1):
                    print(f"{index}. {song}")
        case "3":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            sub_choice = input("""
            1. Xóa theo tên bài hát
            2. Xóa theo vị trí

            Lựa chọn:
        """)
            if sub_choice == "1":
                song_name = input("Nhập tên bài hát cần xóa: ")
                if song_name in playlist:
                    playlist.remove(song_name)
                    print(f"Đã xóa bài hát {song_name} khỏi danh sách")
                else:
                    print("Không tìm thấy bài hát trong danh sách phát.")
            elif sub_choice == "2":
                try:
                    position = int(input("Nhập vị trí cần xóa: "))

                    if position < 1 or position > len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        removed_song = playlist.pop(position - 1)
                        print(
                            f"Đã xóa bài hát {removed_song} khỏi danh sách"
                        )
                except ValueError:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "4":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue

            sub_choice = input("""
            1. Sắp xếp theo bảng chữ cái
            2. Nghe thử 3 bài hát đầu tiên

            Lựa chọn:
        """)
            if sub_choice == "1":
                playlist.sort()
                print("Danh sách sau khi sắp xếp:")
                for index, song in enumerate(playlist, start=1):
                    print(f"{index}. {song}")
            elif sub_choice == "2":
                print("3 bài hát đầu tiên:")
                for index, song in enumerate(playlist[:3], start=1):
                    print(f"{index}. {song}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")