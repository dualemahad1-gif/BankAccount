class BankAccount:
    bank_title = "My Bank"

    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number):
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance

        self._account_number = account_number          # protected
        self.__routing_number = routing_number         # private

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.current_balance += amount
        print(f"Deposit successful. New balance: {self.current_balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive.")
            return
        remaining = self.current_balance - amount
        if remaining < self.minimum_balance:
            print("Withdrawal denied: would go below minimum balance.")
            return
        self.current_balance = remaining
        print(f"Withdrawal successful. New balance: {self.current_balance}")

    def print_customer_information(self):
        print(f"Bank: {BankAccount.bank_title}")
        print(f"Customer: {self.customer_name}")
        print(f"Account number: {self._account_number}")
        print(f"Current balance: {self.current_balance}")
        print(f"Minimum balance: {self.minimum_balance}")

    def _get_routing_number_for_bank_use(self):
        return self.__routing_number
