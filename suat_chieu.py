"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]



def check_time(text):
    text = text.strip()

    if len(text) != 5 or text[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    try:
        gio = int(text[:2])
        phut = int(text[3:5])
    except ValueError:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    if gio < 8 or gio > 23 or phut < 0 or phut > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    return text


def find_show(shows, code):
    code = code.strip().upper()

    for show in shows:
        if show[0].upper() == code:
            return show

    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    code = code.strip().upper()
    film = film.strip()

    if code == "":
        raise ValueError("Mã suất trống hoặc đã có: " + code)

    for show in shows:
        if show[0].upper() == code:
            raise ValueError("Mã suất trống hoặc đã có: " + code)

    if film == "":
        raise ValueError("Tên phim không được để trống")

    time_text = check_time(time_text)

    try:
        seats = int(seats_text)
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code, film, time_text, seats])

    return code


def sort_shows(shows, mode):
    # Tạo danh sách mới để không thay đổi lịch gốc
    result = []

    for show in shows:
        result.append(show.copy())

    so_luot = 0

    for i in range(len(result) - 1):
        doi_cho = False

        for j in range(len(result) - 1 - i):
            a = result[j]
            b = result[j + 1]

            if mode == "gio":
                if a[2] > b[2] or (a[2] == b[2] and a[0] > b[0]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    doi_cho = True

            elif mode == "ghe":
                if a[3] < b[3] or (a[3] == b[3] and a[0] > b[0]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    doi_cho = True

        so_luot += 1

        if doi_cho == False:
            break

    return result, so_luot


def book(shows, code, qty_text):
    try:
        qty = int(qty_text)
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    show = find_show(shows, code)

    if show[3] < qty:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] = show[3] - qty

    return show[3]
