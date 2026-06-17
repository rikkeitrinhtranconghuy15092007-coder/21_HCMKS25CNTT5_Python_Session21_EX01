import logging
from datetime import datetime

logging.basicConfig(
    filename='momo_transactions.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S,%f'[:-3]
)

class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class Wallet:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")
        self.balance += amount
        logging.info(f"Deposit successful: +{amount} VND. Current Balance: {self.balance}")
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư hiện tại: {self.balance:,} VND")

    def transfer(self, phone, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")
        if amount > self.balance:
            raise InsufficientBalanceError(f"Attempted to transfer {amount} VND with balance {self.balance} VND.")
        
        self.balance -= amount
        logging.info(f"Transfer successful: -{amount} VND to {phone}. Current Balance: {self.balance}")
        
        if amount >= 10000000:
            logging.warning(f"High value transaction detected: {amount} VND to {phone}")
        
        print(f"Chuyển tiền thành công tới số điện thoại {phone}.")
        print(f"Số tiền đã chuyển: {amount:,} VND")
        print(f"Số dư còn lại: {self.balance:,} VND")

    def check_balance(self):
        logging.info(f"Balance checked. Current Balance: {self.balance}")
        print(f"--- SỐ DƯ VÍ MOMO ---")
        print(f"Số dư hiện tại: {self.balance:,} VND")


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("======================================")


# Các hàm xử lý riêng biệt
def handle_deposit(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount_input = input("Nhập số tiền cần nạp: ").strip()
            amount = int(amount_input)
            wallet.deposit(amount)
            break
        except ValueError:
            logging.error("ValueError: Invalid numeric input for deposit.")
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
        except InvalidAmountError as e:
            logging.error(str(e))
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")


def handle_transfer(wallet):
    print("\n--- CHUYỂN TIỀN ---")
    phone = input("Nhập số điện thoại người nhận: ").strip()
    while True:
        try:
            amount_input = input("Nhập số tiền cần chuyển: ").strip()
            amount = int(amount_input)
            wallet.transfer(phone, amount)
            break
        except ValueError:
            logging.error("ValueError: Invalid numeric input for transfer.")
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
        except InvalidAmountError as e:
            logging.error(str(e))
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
        except InsufficientBalanceError as e:
            logging.error(str(e))
            print("Giao dịch thất bại: Số dư của bạn không đủ.")
            print(f"Số dư hiện tại: {wallet.balance:,} VND")


def handle_check_balance(wallet):
    wallet.check_balance()


def handle_exit(wallet):
    logging.info("System shutdown")
    print("Cảm ơn bạn đã sử dụng dịch vụ")
    return True  


def main():
    wallet = Wallet()
    print("Chào mừng bạn đến với Ví MoMo Giả Lập!")
    
    menu_actions = {
        "1": handle_deposit,
        "2": handle_transfer,
        "3": handle_check_balance,
        "4": handle_exit,
    }
    
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice in menu_actions:
            action = menu_actions[choice]
            if action == handle_exit:
                if action(wallet):  
                    break
            else:
                action(wallet)
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn 1-4.")


if __name__ == "__main__":
    main()