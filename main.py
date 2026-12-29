"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    shows = make_shows()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-4): ")

        if chon == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")

            cach_xep = input("Xếp theo (1-2): ")

            if cach_xep == "1":
                ket_qua, so_luot = sort_shows(shows, "time")
            elif cach_xep == "2":
                ket_qua, so_luot = sort_shows(shows, "seats")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue

            for show in ket_qua:
                ma = show["id"]
                gio = show["time"]
                ten_phim = show["movie"]
                ghe = show["seats"]

                if ghe == 0:
                    print(f"{ma} | {gio} | {ten_phim} | Hết vé")
                else:
                    print(f"{ma} | {gio} | {ten_phim} | {ghe} ghế trống")

            print(f"(xếp xong sau {so_luot} lượt)")

        elif chon == "2":
            ma = input("Mã suất: ")
            ten_phim = input("Tên phim: ")
            gio = input("Giờ chiếu (HH:MM): ")

            try:
                ghe = int(input("Số ghế trống: "))
                thong_bao = add_show(shows, ma, ten_phim, gio, ghe)

                if thong_bao is None:
                    print(f"Đã thêm suất {ma.upper()}")
                else:
                    print("Lỗi:", thong_bao)

            except ValueError:
                print("Lỗi: Số ghế phải là số nguyên từ 0 đến 200")

        elif chon == "3":
            ma = input("Mã suất: ")

            try:
                so_ve = int(input("Số vé: "))
                thong_bao = book(shows, ma, so_ve)

                if thong_bao is None:
                    print("Đặt vé thành công")
                else:
                    print("Lỗi:", thong_bao)

            except ValueError:
                print("Lỗi: Số vé phải từ 1 đến 10")

        elif chon == "4":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ.")