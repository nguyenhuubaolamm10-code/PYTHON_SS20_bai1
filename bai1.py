# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

# Hàm xử lý dữ liệu
def parse_player_stats(record):
    """Chuyển dữ liệu string → số, kiểm tra hợp lệ."""
    name, kills_str, deaths_str, assists_str = record

    try:
        kills = int(kills_str)
        deaths = int(deaths_str)
        assists = int(assists_str)
    except ValueError:
        raise ValueError(f"Dữ liệu không hợp lệ: {record}")

    return name, kills, deaths, assists

# Hàm tính KDA
def calculate_kda(kills, deaths, assists):
    """Tính KDA theo chuẩn. Deaths = 0 → Perfect Game."""
    if deaths == 0:
        return None
    return (kills + assists) / deaths

# Hàm in bảng xếp hạng
def print_kda_table(records):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for record in records:
        try:
            name, kills, deaths, assists = parse_player_stats(record)
            kda = calculate_kda(kills, deaths, assists)

            if kda is None:
                print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            else:
                print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.2f}")

        except ValueError:
            print(f"Tuyển thủ {record[0]}: Lỗi dữ liệu không hợp lệ!")

    print("--- HOÀN TẤT ---")

print_kda_table(data)