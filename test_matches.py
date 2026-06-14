"""
test_matches.py - Unit Tests cho hàm determine_winner()
Hệ thống Quản lý Giải đấu Rikkei Esports
"""

import unittest
from main import determine_winner


class TestDetermineWinner(unittest.TestCase):
    """Bộ test kiểm tra hàm determine_winner(match)."""
    # TEST CASE 1: Đội A thắng
    def test_team_a_wins(self):
        """Trả về tên Đội A khi score_a > score_b."""
        match = {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }
        result = determine_winner(match)
        self.assertEqual(result, "T1")

    # TEST CASE 2: Đội B thắng
    def test_team_b_wins(self):
        """Trả về tên Đội B khi score_b > score_a."""
        match = {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 0,
            "score_b": 3,
            "status": "Completed"
        }
        result = determine_winner(match)
        self.assertEqual(result, "BLG")

    # TEST CASE 3: Trận hòa
    def test_draw(self):
        """Trả về 'Draw' khi score_a == score_b và trận đã hoàn thành."""
        match = {
            "match_id": "M03",
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }
        result = determine_winner(match)
        self.assertEqual(result, "Draw")
    # TEST CASE 4: Trận chưa diễn ra (Pending)
    def test_pending_match(self):
        """Trả về 'Not Started' khi status là 'Pending'."""
        match = {
            "match_id": "M04",
            "team_a": "Cloud9",
            "team_b": "NaVi",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
        result = determine_winner(match)
        self.assertEqual(result, "Not Started")
    # TEST CASE 5: Thiếu key dữ liệu (Edge Case — KeyError)
    def test_missing_score_key(self):
        """Trả về 'Unknown' khi dictionary thiếu key score_a hoặc score_b."""
        match = {
            "match_id": "M05",
            "team_a": "TeamX",
            "team_b": "TeamY",
            # Cố tình thiếu score_a và score_b
            "status": "Completed"
        }
        result = determine_winner(match)
        self.assertEqual(result, "Unknown")


if __name__ == "__main__":
    unittest.main(verbosity=2)