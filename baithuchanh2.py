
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
Nhập lựa chọn của bạn: """)
    match (choice):
        case '1':
            while True:
                choice1 = input("""
--------- THÊM BAI HÁT ----------
1. Thêm vào cuối danh sách
2. Chèn vào vị trí cụ thể
---------------------------------
Nhập Lựa chọn: """)
            
            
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
                        
        case '5':
            print('Cảm ơn bạn đã sử dụng chương trình !')
            break
        case _ :
            print('Lựa chọn không hợp lệ, vui lòng nhập số nguyên')

                                       
