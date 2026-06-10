import logging
import os
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S,%f",
)
for handler in logging.root.handlers:
    if isinstance(handler, logging.FileHandler):
        handler.formatter.default_msec_format = "%s,%03d"

class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class Wallet:
    """Lớp xử lý tính toán tiền bạc cốt lõi."""
    def __init__(self) -> None:
        self._balance: float = 0.0

    @property
    def balance(self) -> float:
        return self._balance
    def deposit(self, amount: float) -> float:
        if amount <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to process {int(amount)} VND."
            )
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")

        self._balance += amount
        logging.info(
            f"Deposit successful: +{int(amount)} VND. "
            f"Current Balance: {int(self._balance)}"
        )
        return self._balance

    def transfer(self, phone: str, amount: float) -> float:
        if amount <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to process {int(amount)} VND."
            )
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")

        if amount > self._balance:
            logging.error(
                f"InsufficientBalanceError: Attempted to transfer "
                f"{int(amount)} VND with balance {int(self._balance)} VND."
            )
            raise InsufficientBalanceError(
                "Giao dịch thất bại: Số dư của bạn không đủ."
            )

        match amount:
            case float(val) if val >= 10000000:
                logging.warning(
                    f"High value transaction detected: "
                    f"{int(amount)} VND to {phone}"
                )

        self._balance -= amount
        logging.info(
            f"Transfer successful: -{int(amount)} VND to {phone}. "
            f"Current Balance: {int(self._balance)}"
        )
        return self._balance

    def check_balance_log(self) -> None:
        logging.info(f"Balance checked. Current Balance: {int(self._balance)}")

def read_system_logs() -> None:
    """Đọc file log và hiển thị 5 sự kiện gần nhất."""
    log_file = "momo_transactions.log"
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

    if not os.path.exists(log_file) or os.path.getsize(log_file) == 0:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    with open(log_file, "r", encoding="utf-8") as f:
        lines = f.readlines()
        last_five_logs = lines[-5:]
        for idx, log in enumerate(last_five_logs, 1):
            print(f"{idx}. {log.strip()}")

def main() -> None:
    """Hàm main chứa vòng lặp Menu và điều hướng match...case."""
    momo_wallet = Wallet()

    while True:
        print("\n========== VÍ MOMO GIẢ LẬP ==========")
        print("1. Nạp tiền vào ví")
        print("2. Chuyển tiền")
        print("3. Xem lịch sử hệ thống")
        print("4. Xem số dư tài khoản")
        print("5. Thoát chương trình")
        print("===============================================")

        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                print("\n--- NẠP TIỀN VÀO VÍ ---")
                try:
                    amount_str = input("Nhập số tiền cần nạp: ")
                    amount = float(amount_str)

                    new_balance = momo_wallet.deposit(amount)
                    print(f"\nNạp tiền thành công: +{amount:,.0f} VND")
                    print(f"Số dư hiện tại: {new_balance:,.0f} VND")
                except ValueError:
                    logging.error(
                        "ValueError: Invalid numeric input for deposit."
                    )
                    print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
                except InvalidAmountError as e:
                    print(f"\nLỗi: {e}")

            case "2":
                print("\n--- CHUYỂN TIỀN ---")
                phone = input("Nhập số điện thoại người nhận: ").strip()

                if not re.match(r"^\d{10}$", phone):
                    print(
                        "Lỗi: Số điện thoại không hợp lệ (phải gồm 10 số)."
                    )
                    continue 
                try:
                    amount = float(input("Nhập số tiền cần chuyển: "))
                    remain_balance = momo_wallet.transfer(phone, amount)
                    print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
                    print(f"Số tiền đã chuyển: {amount:,.0f} VND")
                    print(f"Số dư còn lại: {remain_balance:,.0f} VND")
                except ValueError:
                    print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
                except (InvalidAmountError, InsufficientBalanceError) as e:
                    print(f"\n{e}")
                    if isinstance(e, InsufficientBalanceError):
                        print(f"Số dư hiện tại: {momo_wallet.balance:,.0f} VND")

            case "3":
                read_system_logs()

            case "4":
                print("\n--- SỐ DƯ VÍ MOMO ---")
                print(f"Số dư hiện tại: {momo_wallet.balance:,.0f} VND")
                momo_wallet.check_balance_log()

            case "5":
                print("Cảm ơn bạn đã sử dụng dịch vụ")
                logging.info("System shutdown")
                break  

            case _:
                print("Chức năng không hợp lệ, vui lòng chọn lại (1-5).")


if __name__ == "__main__":
    main()