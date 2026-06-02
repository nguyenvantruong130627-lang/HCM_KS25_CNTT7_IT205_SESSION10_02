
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
            
            
                if choice1 == '1':
                    name_music_new = input('Nhập tên bài hát:')
                    Playlist.append(name_music_new)
                    break
                elif choice1 == '2':
                    name_music_new = input('Nhập tên bài hát:')
                    index_music_new = int(input('Nhập vị trí bạn muốn chèn'))
                    Playlist.insert(index_music_new,name_music_new)
                    break
                else:
                    print('Không hợp lệ vui lòng nhập lại')
        case '5':
            print('Cảm ơn bạn đã sử dụng chương trình !')
        case _ :
            print('Vui lòng nhập lại')

                    