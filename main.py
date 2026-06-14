"""
main.py - Hệ thống Quản lý Giải đấu Rikkei Esports
Refactored: Clean Code, Exception Handling, Logging
"""

import logging

# CẤU HÌNH LOGGING
logging.basicConfig(
    filename="tournament_app.log",
    level=logging.DEBUG,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    encoding="utf-8"
)
logger = logging.getLogger(__name__)


# DỮ LIỆU MẪU
matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

# HELPER FUNCTION
def determine_winner(match: dict) -> str:
    """
    Xác định đội thắng của một trận đấu đã hoàn thành.

    Args:
        match (dict): Dictionary chứa thông tin một trận đấu.

    Returns:
        str: Tên đội thắng, "Draw" nếu hòa, hoặc "Not Started"
             nếu trận chưa diễn ra.
    """
    try:
        if match.get("status") == "Pending":
            return "Not Started"

        score_a = match["score_a"]
        score_b = match["score_b"]

        if score_a > score_b:
            return match["team_a"]
        elif score_b > score_a:
            return match["team_b"]
        else:
            return "Draw"

    except KeyError as e:
        logger.error(f"Missing key in match data: {e}")
        return "Unknown"


def find_match_by_id(match_list: list, match_id: str) -> dict | None:
    """
    Tìm kiếm trận đấu theo mã ID.

    Args:
        match_list (list): Danh sách các trận đấu.
        match_id (str): Mã trận đấu cần tìm.

    Returns:
        dict | None: Dictionary của trận đấu nếu tìm thấy, None nếu không.
    """
    for match in match_list:
        if match["match_id"] == match_id:
            return match
    return None


def input_valid_score(prompt: str) -> int:
    """
    Nhắc người dùng nhập điểm số hợp lệ (số nguyên >= 0).
    Lặp lại đến khi nhập đúng, ghi log ERROR nếu nhập sai.

    Args:
        prompt (str): Chuỗi hiển thị khi nhập liệu.

    Returns:
        int: Điểm số hợp lệ.
    """
    while True:
        raw = input(prompt)
        try:
            score = int(raw)
            if score < 0:
                logger.error(f"Negative score input detected: {score}")
                print("Điểm số phải lớn hơn hoặc bằng 0.")
            else:
                return score
        except ValueError as e:
            logger.error(f"Invalid score input. Error: {e}")
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")


# CHỨC NĂNG 1: HIỂN THỊ LỊCH THI ĐẤU
def display_matches(match_list: list) -> None:
    """
    Hiển thị toàn bộ lịch thi đấu và kết quả theo định dạng bảng.

    Args:
        match_list (list): Danh sách các trận đấu cần hiển thị.

    Returns:
        None
    """
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        logger.info("User viewed the match list. (empty)")
        return

    header = f"{'Mã trận':<10}| {'Đội A':<16}| {'Đội B':<16}| {'Tỷ số':<9}| {'Trạng thái'}"
    print(header)
    print("-" * 70)

    for match in match_list:
        try:
            score = f"{match['score_a']}-{match['score_b']}"
            row = (
                f"{match['match_id']:<10}| "
                f"{match['team_a']:<16}| "
                f"{match['team_b']:<16}| "
                f"{score:<9}| "
                f"{match['status']}"
            )
            print(row)
        except KeyError as e:
            logger.error(f"Missing key when displaying match: {e}")

    logger.info("User viewed the match list.")


# CHỨC NĂNG 2: THÊM TRẬN ĐẤU MỚI
def add_match(match_list: list) -> None:
    """
    Nhận thông tin từ người dùng và thêm một trận đấu mới vào danh sách.
    Kiểm tra trùng mã và đầu vào rỗng trước khi thêm.

    Args:
        match_list (list): Danh sách các trận đấu hiện tại.

    Returns:
        None
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logger.warning("User tried to add a match with empty match ID.")
        return

    if find_match_by_id(match_list, match_id):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logger.warning(f"Match ID {match_id} already exists.")
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logger.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)

    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logger.info(f"Match {match_id} added successfully")

# CHỨC NĂNG 3: CẬP NHẬT TỶ SỐ
def update_score(match_list: list) -> None:
    """
    Cập nhật tỷ số cho một trận đấu theo mã ID.
    Bẫy ValueError khi nhập điểm không hợp lệ.
    Xử lý trường hợp đặc biệt khi tỷ số là 0-0.

    Args:
        match_list (list): Danh sách các trận đấu hiện tại.

    Returns:
        None
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = find_match_by_id(match_list, match_id)

    if not match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logger.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")

    score_a = input_valid_score("Nhập điểm Đội A: ")
    score_b = input_valid_score("Nhập điểm Đội B: ")

    # Edge Case: Tỷ số 0-0 — cần trọng tài xác nhận
    if score_a == 0 and score_b == 0:
        confirm = input("\nTỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        status = "Completed" if confirm == "y" else "Pending"
    else:
        status = "Completed"

    match["score_a"] = score_a
    match["score_b"] = score_b
    match["status"] = status

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logger.info(f"Match {match_id} score updated successfully")

# CHỨC NĂNG 4: BÁO CÁO THỐNG KÊ
def generate_report(match_list: list) -> None:
    """
    Tạo báo cáo thống kê các trận đấu đã hoàn thành.
    Sử dụng determine_winner() để xác định kết quả từng trận.

    Args:
        match_list (list): Danh sách các trận đấu.

    Returns:
        None
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed = [m for m in match_list if m.get("status") == "Completed"]

    if not completed:
        print("Chưa có trận đấu nào hoàn thành.")
        print("Tổng số trận đã hoàn thành: 0")
        logger.info("User generated tournament report. (no completed matches)")
        return

    for match in completed:
        try:
            winner = determine_winner(match)
            line = (
                f"{match['match_id']}: {match['team_a']} "
                f"{match['score_a']}-{match['score_b']} "
                f"{match['team_b']} | Kết quả: {winner}"
            )
            print(line)
        except KeyError as e:
            logger.error(f"Missing key in match data during report: {e}")

    print(f"\nTổng số trận đã hoàn thành: {len(completed)}")
    logger.info("User generated tournament report.")

# VÒNG LẶP MENU CHÍNH
def display_menu() -> None:
    """In ra menu chính của chương trình."""
    print("\n" + "=" * 54)
    print("   HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS")
    print("=" * 54)
    print("  1. Hiển thị lịch thi đấu & Kết quả")
    print("  2. Thêm trận đấu mới")
    print("  3. Cập nhật tỷ số trận đấu")
    print("  4. Báo cáo thống kê")
    print("  5. Thoát chương trình")
    print("=" * 54)


def main() -> None:
    """
    Hàm chính điều hướng toàn bộ chương trình.
    Xử lý vòng lặp menu và gọi các hàm nghiệp vụ tương ứng.
    """
    logger.info("Tournament Management System started.")

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_matches(matches)
            case "2":
                add_match(matches)
            case "3":
                update_score(matches)
            case "4":
                generate_report(matches)
            case "5":
                print("\nCảm ơn đã sử dụng hệ thống. Tạm biệt!")
                logger.info("Tournament Management System closed.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
                logger.warning("Invalid menu choice selected.")


if __name__ == "__main__":
    main()