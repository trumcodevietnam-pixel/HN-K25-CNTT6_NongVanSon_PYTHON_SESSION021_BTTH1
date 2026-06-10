import unittest
from BTTH1 import (
    Wallet,
    InsufficientBalanceError,
    InvalidAmountError,
)
class TestWallet(unittest.TestCase):
    """Tập hợp các ca kiểm thử tự động dành cho lớp nghiệp vụ Wallet."""

    def setUp(self) -> None:
        """Chạy trước mỗi test case để tạo một chiếc ví mới trống trơn."""
        self.wallet = Wallet()

    def test_deposit_success(self) -> None:
        """Kiểm tra xem nạp tiền đúng quy định có tăng số dư chính xác không."""
        self.assertEqual(self.wallet.balance, 0.0)
        new_balance = self.wallet.deposit(500000)
        self.assertEqual(new_balance, 500000)
        self.assertEqual(self.wallet.balance, 500000)

    def test_transfer_insufficient_balance(self) -> None:
        """Kiểm tra xem hàm chuyển tiền có kích hoạt lỗi khi vượt quá số dư."""
        self.wallet.deposit(300000)

        with self.assertRaises(InsufficientBalanceError):
            self.wallet.transfer("0987654321", 500000)

        self.assertEqual(self.wallet.balance, 300000)
    def test_invalid_amount(self) -> None:
        """Kiểm tra việc nạp hoặc chuyển số tiền âm có kích hoạt lỗi hợp lệ."""
        with self.assertRaises(InvalidAmountError):
            self.wallet.deposit(-100000)

        with self.assertRaises(InvalidAmountError):
            self.wallet.transfer("0987654321", 0)


if __name__ == "__main__":
    unittest.main()