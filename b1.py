def display_balances(atm_vault_balance, user_account_balance):
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,.0f} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,.0f} VND")


def deposit_money(atm_vault_balance, user_account_balance):
    try:
        amount = int(input("Nhập số tiền muốn nạp: "))
    except ValueError:
        print("Giao dịch thất bại: Vui lòng nhập một số nguyên hợp lệ.")
        return atm_vault_balance, user_account_balance

    if amount <= 0:
        print("Giao dịch thất bại: Số tiền không hợp lệ.")
        return atm_vault_balance, user_account_balance

    user_account_balance += amount
    atm_vault_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,.0f} VND.")
    return atm_vault_balance, user_account_balance


def check_withdrawal_rules(amount, atm_vault_balance, user_account_balance):
    if amount % 50000 != 0:
        return "INVALID_MULTIPLE"
        
    fee = 1100  
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
        
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"


def execute_withdrawal(amount, atm_vault_balance, user_account_balance):
    fee = 1100
    total_deduction = amount + fee
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount
    
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,.0f} VND")
    print(f"Bạn đã rút thành công {amount:,.0f} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,.0f} VND.")
    
    return atm_vault_balance, user_account_balance

atm_vault_balance = 50000000      
user_account_balance = 10000000    

while True:
    choose = input("""
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4): """).strip()

    match choose:
        case '1':
            display_balances(atm_vault_balance, user_account_balance)
            
        case '2':
            print("\n--- NẠP TIỀN ---")
            atm_vault_balance, user_account_balance = deposit_money(atm_vault_balance, user_account_balance)
            
        case '3':
            print("\n--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
            except ValueError:
                print("Giao dịch thất bại: Vui lòng nhập một số nguyên hợp lệ.")
                continue

            if amount <= 0:
                print("Giao dịch thất bại: Số tiền không hợp lệ.")
                continue
                
            status = check_withdrawal_rules(amount, atm_vault_balance, user_account_balance)
            
            if status == "INVALID_MULTIPLE":
                print("Giao dịch thất bại: Số tiền rút phải là bội số của 50,000.")
            elif status == "INSUFFICIENT_FUNDS":
                print("Giao dịch thất bại: Tài khoản của bạn không đủ số dư để thực hiện.")
            elif status == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            elif status == "OK":
                atm_vault_balance, user_account_balance = execute_withdrawal(amount, atm_vault_balance, user_account_balance)
                
        case '4':
            print("\nCảm ơn quý khách đã sử dụng dịch vụ!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")