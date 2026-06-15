import logging
import unittest

# ==================================================
# PHÂN TÍCH THIẾT KẾ (CODE REVIEW & ARCHITECTURE)
# ==================================================

"""
REFATORING PLAN

1. Sử dụng snake_case cho tên biến và hàm.
2. Mỗi hàm chỉ thực hiện một nhiệm vụ (Single Responsibility).
3. Viết Docstring cho toàn bộ hàm.
4. Sử dụng logging thay cho print để lưu lịch sử hoạt động.
5. Xử lý ngoại lệ bằng try-except để tránh chương trình bị crash.

LOGGING STRATEGY

File log:
    roster_app.log

Format:
    [Thời gian] - [Level] - [Message]

Ví dụ:
    [2026-06-04 09:10:15,123] - [INFO] - Coach viewed the team roster.

PHÂN TÍCH HÀM update_player_status()

Input:
    roster_list (list)

Output:
    Cập nhật lương hoặc trạng thái tuyển thủ.

Exceptions:
    - ValueError: nhập lương không hợp lệ.
    - Player ID không tồn tại.

Pseudo Code:

    nhập player_id

    tìm tuyển thủ

    nếu không tồn tại:
        báo lỗi
        ghi log

    hiển thị thông tin

    chọn cập nhật lương hoặc trạng thái

    nếu cập nhật lương:
        nhập lương mới
        kiểm tra > 0
        cập nhật

    nếu cập nhật trạng thái:
        chọn Active hoặc Benched
        cập nhật

    ghi log
"""

# ==================================================
# LOGGING CONFIG
# ==================================================

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

# ==================================================
# DATA
# ==================================================

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def calculate_actual_pay(player_dict):
    """
    Tính lương thực nhận.

    Args:
        player_dict (dict)

    Returns:
        float
    """

    if player_dict["status"] == "Benched":
        return player_dict["salary"] * 0.5

    return player_dict["salary"]


def find_player(roster_list, player_id):
    """
    Tìm tuyển thủ theo ID.
    """

    for player in roster_list:
        if player["player_id"] == player_id:
            return player

    return None


# ==================================================
# MENU 1
# ==================================================

def display_roster(roster_list):
    """
    Hiển thị đội hình.
    """

    logging.info(
        "Coach viewed the team roster."
    )

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(
        f"{'ID':<8}| {'Tên tuyển thủ':<20}| "
        f"{'Vị trí':<15}| {'Lương':<12}| Trạng thái"
    )

    print("-" * 80)

    for player in roster_list:

        try:
            status = player["status"]

        except KeyError:
            status = "Unknown"

        name = player["name"]

        if status == "Benched":
            name += " [DỰ BỊ]"

        print(
            f"{player['player_id']:<8}| "
            f"{name:<20}| "
            f"{player['role']:<15}| "
            f"{player.get('salary', 0):<12,.1f}| "
            f"{status}"
        )


# ==================================================
# MENU 2
# ==================================================

def sign_player(roster_list):
    """
    Chiêu mộ tuyển thủ mới.
    """

    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    if find_player(roster_list, player_id):

        print(
            f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại."
        )

        logging.warning(
            f"Failed to sign player - Duplicate player ID {player_id}"
        )

        return

    name = input(
        "Nhập tên tuyển thủ: "
    ).title()

    role = input(
        "Nhập vị trí thi đấu: "
    ).title()

    while True:

        try:
            salary = float(
                input(
                    "Nhập mức lương hàng tháng: "
                )
            )

            if salary <= 0:
                print(
                    "Lương phải là số dương. Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:

            print(
                "Lương phải là số. Vui lòng nhập lại."
            )

            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

    roster_list.append({
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    })

    print(
        f"Thành công: Đã chiêu mộ tuyển thủ {name}."
    )

    logging.info(
        f"Signed new player {name} with salary {salary}"
    )


# ==================================================
# MENU 3
# ==================================================

def update_player_status(roster_list):
    """
    Cập nhật lương hoặc trạng thái.
    """

    print(
        "\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    player = find_player(
        roster_list,
        player_id
    )

    if player is None:

        print(
            f"Không tìm thấy tuyển thủ mang mã {player_id}."
        )

        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )

        return

    print(f"\nTuyển thủ: {player['name']}")
    print(f"Vị trí: {player['role']}")
    print(f"Lương hiện tại: {player['salary']}")
    print(f"Trạng thái hiện tại: {player['status']}")

    print("\n1. Cập nhật lương")
    print("2. Cập nhật trạng thái")

    choice = input(
        "Chọn chức năng cập nhật (1-2): "
    )

    if choice == "1":

        old_salary = player["salary"]

        while True:

            try:
                new_salary = float(
                    input("Nhập mức lương mới: ")
                )

                if new_salary <= 0:
                    print(
                        "Lương phải là số dương."
                    )
                    continue

                player["salary"] = new_salary

                logging.info(
                    f"Updated player {player_id} salary "
                    f"from {old_salary} to {new_salary}"
                )

                print(
                    f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}."
                )

                break

            except ValueError:
                print(
                    "Lương phải là số."
                )

    elif choice == "2":

        print("\n1. Active")
        print("2. Benched")

        status_choice = input(
            "Nhập lựa chọn trạng thái (1-2): "
        )

        old_status = player["status"]

        if status_choice == "1":
            player["status"] = "Active"

        elif status_choice == "2":
            player["status"] = "Benched"

        logging.info(
            f"Updated player {player_id} status "
            f"from {old_status} to {player['status']}"
        )

        print(
            f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}."
        )


# ==================================================
# MENU 4
# ==================================================

def generate_payroll_report(roster_list):
    """
    Báo cáo quỹ lương.
    """

    print(
        "\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---"
    )

    if not roster_list:
        print(
            "Đội hình hiện đang trống. Tổng quỹ lương: 0.0"
        )
        return

    total_payroll = 0

    print(
        f"{'ID':<8}| {'Tên':<15}| {'Trạng thái':<10}| "
        f"{'Lương gốc':<12}| Lương thực nhận"
    )

    print("-" * 80)

    try:

        for player in roster_list:

            actual_pay = calculate_actual_pay(
                player
            )

            total_payroll += actual_pay

            print(
                f"{player['player_id']:<8}| "
                f"{player['name']:<15}| "
                f"{player['status']:<10}| "
                f"{player['salary']:<12,.1f}| "
                f"{actual_pay:,.1f}"
            )

    except KeyError as error:

        print(
            "Lỗi: Một tuyển thủ đang bị thiếu dữ liệu."
        )

        logging.error(
            f"Missing key while generating payroll report: {error}"
        )

        return

    print("-" * 80)

    print(
        f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}"
    )

    logging.info(
        f"Generated monthly payroll report. Total: {total_payroll}"
    )


# ==================================================
# MAIN
# ==================================================

def main():

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":

            logging.info(
                "Roster management system closed."
            )

            print("Đã thoát hệ thống.")
            break

        else:

            print(
                "Lựa chọn không hợp lệ."
            )

            logging.warning(
                "Invalid menu choice selected"
            )


# ==================================================
# UNIT TEST
# ==================================================

class TestCalculateActualPay(unittest.TestCase):

    def test_active_player_salary(self):

        player = {
            "salary": 5000,
            "status": "Active"
        }

        self.assertEqual(
            calculate_actual_pay(player),
            5000
        )

    def test_benched_player_salary(self):

        player = {
            "salary": 6000,
            "status": "Benched"
        }

        self.assertEqual(
            calculate_actual_pay(player),
            3000
        )


if __name__ == "__main__":
    main()