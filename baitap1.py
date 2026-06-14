player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

# HÀM TÍNH KDA
def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

# HÀM XỬ LÝ DANH SÁCH TUYỂN THỦ
def process_player_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue

    print("--- HOÀN TẤT ---")

# HÀM MAIN
def main():
    process_player_stats(player_stats)

# CHẠY CHƯƠNG TRÌNH
if __name__ == "__main__":
    main()