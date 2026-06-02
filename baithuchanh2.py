

Playlist = []
while True:
    choice = input("""
====== MENU QUẢN LÝ DANH SÁCH PHÁT ======
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
=========================================
Nhập lựa chọn của bạn:

""")
    match (choice):
        case '1':
            while True:
                choice1 = input("""
--------- THÊM BAI HÁT ----------
1. Thêm vào cuối danh sách
2. Chèn vào vị trí cụ thể
---------------------------------
Nhập Lựa chọn:
""")


                match choice1:
                    case '1':
                        name_music_new = input('Nhập tên bài hát:')
                        Playlist.append(name_music_new)
                        print(f'Đã thêm bài {name_music_new} vào cuối danh sách')
                        break
                    case '2':
                        name_music_new = input('Nhập tên bài hát:')
                        while True:
                            index_music_new = int(input('Nhập vị trí bạn muốn chèn'))
                            if(index_music_new > len(Playlist)):
                                print("Chỉ số vượt quá mức cho phép!")
                            else:
                                break
                        Playlist.insert(index_music_new,name_music_new)
                        print(f'Đã thêm bài {name_music_new} vào vị trí {index_music_new}')
                        break
                    case _ :
                        print('Không hợp lệ vui lòng nhập lại')
        case '2':
            print('--- DANH SÁCH PHÁT ---')
            for index, value in enumerate(Playlist):
                print(f'{index+1}. {value}')

            print(f'\nTổng số bài hát: {len(Playlist)}')
        case '3':
            while True:
                choice = input("""
                    --- XÓA BÀI HÁT ---
                    1. Xóa theo tên bài hát
                    2. Xóa theo số thứ tự
                    Nhập lựa chọn: """)
                if choice == '1':
                    name = input('Nhập vào tên bài hát cần xóa: ')
                    Playlist.remove(name)
                    print(f'Đã xóa bài  hát {name} khỏi danh sách')
                    break
                elif choice == '2':
                    index = int(input("Nhập vào số thứ tự bài hát cần xóa: "))
                    Playlist.pop(index)
                    print(f'Đã xóa bài hát vị trí {index} khỏi danh sách')
                    break
                else:
                    print('Lựa chọn không hợp lệ!')
                    continue
        case "4":
            if (len(Playlist) == 0):
                print("Danh sách phát hiện đang trống!")
                continue

            print("--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
            print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bài hát đầu tiên")
            menu_sort = input("Nhập lựa chọn: ").strip()

            match menu_sort:
                case "1":
                    Playlist.sort()

                    print("Danh sách sau khi sắp xếp")
                    for index, song in enumerate(Playlist, start=1):
                        print(f"{index}. {song}")
                    print()
                case "2":
                    print("3 bài hát đầu tiên")

                    for index, song in enumerate(Playlist[:3], start=1):
                        print(f"{index}. {song}")
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case '5':
            print('Cảm ơn bạn đã sử dụng chương trình !')
        case _ :
            print('Vui lòng nhập lại')                    
