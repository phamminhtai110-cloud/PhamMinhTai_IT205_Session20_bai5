import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]


def calculate_actual_pay(player):
    if player["status"] == "Benched":
        return player["salary"] * 0.5
    return player["salary"]


def display_roster(players):
    for p in players:
        name = p["name"]
        if p.get("status", "Unknown") == "Benched":
            name += " [DỰ BỊ]"

        print(
            p["player_id"],
            name,
            p["role"],
            p["salary"],
            p.get("status", "Unknown")
        )

    logging.info("Coach viewed the team roster.")


def sign_player(players):
    player_id = input("ID: ").strip().upper()

    for p in players:
        if p["player_id"] == player_id:
            print("Mã tuyển thủ đã tồn tại.")
            return

    name = input("Tên: ")
    role = input("Vị trí: ")

    while True:
        try:
            salary = float(input("Lương: "))
            if salary <= 0:
                print("Lương phải > 0")
                continue
            break
        except ValueError:
            print("Lương phải là số.")

    players.append({
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    })

    logging.info(f"Signed new player {name}")


def update_player_status(players):
    player_id = input("ID: ").strip().upper()

    for p in players:
        if p["player_id"] == player_id:

            print("1. Cập nhật lương")
            print("2. Cập nhật trạng thái")

            choice = input("Chọn: ")

            if choice == "1":
                while True:
                    try:
                        salary = float(input("Lương mới: "))
                        if salary <= 0:
                            print("Lương phải > 0")
                            continue

                        p["salary"] = salary
                        break

                    except ValueError:
                        print("Lương phải là số.")

            elif choice == "2":
                p["status"] = (
                    "Benched"
                    if p["status"] == "Active"
                    else "Active"
                )

            logging.info(f"Updated {player_id}")
            return

    print("Không tìm thấy tuyển thủ.")


def generate_payroll_report(players):
    total = 0

    try:
        for p in players:
            pay = calculate_actual_pay(p)
            total += pay

        print("Tổng quỹ lương:", total)

        logging.info(
            f"Generated monthly payroll report. Total: {total}"
        )

    except KeyError as e:
        logging.error(f"Missing key: {e}")


def main():
    while True:

        print("\n1.Xem đội hình")
        print("2.Chiêu mộ")
        print("3.Cập nhật")
        print("4.Báo cáo lương")
        print("5.Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":
            break


main()