import logging
logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    
)

momo_transactions = logging.getLogger()



current_balance = 0

def add_balance(balance):
    global current_balance
    current_balance += balance
    return current_balance

def transfer(amount, balance):
    if amount <= 0:
        return "InvalidAmountError"
    if amount > balance:
        return "InsufficientBalanceError"
    return balance - amount

def deposit_balance():
    global current_balance
    print("--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            deposit_balance = int(input("Nhập số tiền cần nạp: "))
        except ValueError:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            momo_transactions.error("ValueError: Invalid numeric input for deposit.")
        else:
            if deposit_balance <=0:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                momo_transactions.error(f"InvalidAmountError: Attempted to process {deposit_balance} VND.")
            else:
                print(f"Nạp tiền thành công: +{deposit_balance:,} VND")
                add_balance(deposit_balance)
                print(f"Số dư hiện tại: {current_balance:,} VND")
                momo_transactions.info(f"Deposit successful: +{deposit_balance} VND. Current Balance: {current_balance}")
                break

def transfer_balance():
    global current_balance
    print("--- CHUYỂN TIỀN ---")
    while True:
        receiver_phone = input("Nhập số điện thoại người nhận:").strip()
        if receiver_phone == "":
            print("Không để trống số điện thoại người nhận")
        elif not receiver_phone.isdigit():
            print("Số điện thoại chỉ được chứa số")
        elif len(receiver_phone) <10 or len(receiver_phone) >10:
            print("Số điện thoại cần chứa chính xác 10 số")
        elif not receiver_phone.startswith("0"):
            print("Số điện thoại cần bắt đầu bằng số 0")
        else:
            break

    while True:
        try:
            transfer_amount = int(input("Nhập số tiền cần chuyển: "))
        except ValueError:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
        else:
            if transfer_amount <= 0:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                momo_transactions.error(f"InvalidAmountError: Attempted to process {transfer_amount} VND.")
            elif transfer_amount > current_balance:
                print("Giao dịch thất bại: Số dư của bạn không đủ.\n"
                      f"Số dư còn lại: {current_balance:,} VND"
                      )
                momo_transactions.error(f"InsufficientBalanceError: Attempted to transfer {transfer_amount} VND with balance {current_balance} VND.")
            elif transfer_amount > 10000000:
                current_balance-=transfer_amount
                momo_transactions.warning(f"High value transaction detected: {transfer_amount} VND to {receiver_phone}")
                momo_transactions.info(f"Transfer successful: -{transfer_amount} VND to {receiver_phone}. Current Balance: {current_balance}")
                break
            else:
                current_balance-=transfer_amount
                momo_transactions.info(f"Transfer successful: -{transfer_amount} VND to {receiver_phone}. Current Balance: {current_balance}")
                break
    print(f"Chuyển tiền thành công tới số điện thoại {receiver_phone}.\n"
          f"Số tiền đã chuyển: {transfer_amount:,} VND\n"
          f"Số dư còn lại: {current_balance:,} VND\n"

          )

def read_logs():
        print(momo_transactions.log)

def display_balance():
    global current_balance
    print("--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {current_balance:,} VND ")
    momo_transactions.info(f"Balance checked. Current Balance: {current_balance}")
if __name__ == "__main__":
    while True:
        check_decision = input("""========== VÍ MOMO GIẢ LẬP ==========
    1. Nạp tiền vào ví
    2. Chuyển tiền
    3. Xem lịch sử hệ thống
    4. Xem số dư tài khoản
    5. Thoát chương trình 
    ===============================================
    Chọn chức năng (1-5): """).strip()
        if check_decision == "":
            print("Lựa chọn không hợp lệ, chỉ chọn 1-5")
        elif not check_decision.isdigit():
            print("Lựa chọn không hợp lệ, chỉ chọn 1-5")
        else:
            decision = int(check_decision)
            match decision:
                case 1:
                    deposit_balance()
                case 2:
                    transfer_balance()
                case 3:
                    read_logs()
                case 4:
                    display_balance()
                case 5:
                    print("Cảm ơn bạn đã sử dụng dịch vụ")
                    momo_transactions.info("System shutdown")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, chỉ chọn 1-5")
'''
    Cách giải quyết các bẫy dữ liệu đề bài đưa ra:
    Ngoại lệ 1 — InvalidAmountError (Lỗi số tiền không hợp lệ) Xảy ra khi người dùng nạp hoặc chuyển số tiền âm (<= 0).

    Bắt lỗi, hiển thị thông báo thân thiện cho người dùng.
    ghi log mức ERROR: [ERROR] - InvalidAmountError: Attempted to process [Amount] VND.
    sử dụng try - except trong trường hợp không dính phải value error thì so sánh số tiền người dùng nhập vào với 0. Nếu không hợp lệ, yêu cầu người dùng nhập lại
    và ghi lại logging ở mức error. Ngược lại, cho break khỏi vòng while 
    Ngoại lệ 2 — InsufficientBalanceError (Lỗi số dư không đủ) Xảy ra tại Chức năng 2 khi số tiền muốn chuyển lớn hơn số dư hiện tại trong ví.
    Bắt lỗi, thông báo: "Giao dịch thất bại: Số dư của bạn không đủ".
    Ghi log mức ERROR.
    sử dụng try-except, trong trường hợp không rơi vào lỗi value error thì so sánh số tiền được nhập vào với trường hợp nhỏ hơn hoặc bằng thì cho phép trừ tiền,
    ngược lại, thông báo để người dùng nhập lại số tiền và ghi log ở mức đô error 
    Ngoại lệ 3 — Lỗi định dạng dữ liệu (ValueError) Xảy ra khi hệ thống yêu cầu nhập số tiền nhưng người dùng nhập chữ (VD: abc, mười nghìn).

    Bắt lỗi ValueError mặc định của Python, yêu cầu nhập lại.
    sử dụng try-except value error để bắt lỗi này, nếu rơi vào trường hợp value error, yêu cầu người dùng nhập lại, nếu đúng, cho người dùng break khỏi vòng while 
    để lưu giá trị hoặc tiếp tục so sánh các điều kiện khác 
'''