from savings_account import SavingsAccount
from checking_account import CheckingAccount


def main():
    sav1 = SavingsAccount("Mahad", 500, 100, "SA-1001", "011000015", 0.03)
    sav2 = SavingsAccount("Amina", 200, 50, "SA-1002", "011000015", 0.02)

    chk1 = CheckingAccount("Mahad", 300, 50, "CA-2001", "011000015", transfer_limit=2)
    chk2 = CheckingAccount("Noor", 150, 25, "CA-2002", "011000015", transfer_limit=1)

    print("=== Savings Scenario ===")
    sav1.print_customer_information()
    sav1.apply_interest()
    sav1.withdraw(50)
    print("----")
    sav2.print_customer_information()
    sav2.deposit(25)
    sav2.apply_interest()

    print("\n=== Checking Scenario ===")
    chk1.print_customer_information()
    chk1.withdraw(100)

    chk1.transfer_to(chk2, 50)
    chk1.transfer_to(chk2, 25)
    chk1.transfer_to(chk2, 10)

    print("----")
    chk2.print_customer_information()
    chk2.transfer_to(chk1, 10)
    chk2.transfer_to(chk1, 5)


if __name__ == "__main__":
    main()
