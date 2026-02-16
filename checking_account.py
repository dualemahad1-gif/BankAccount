from bank_account import BankAccount


class CheckingAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number, transfer_limit):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.transfer_limit = transfer_limit
        self.transfers_used = 0

    def transfer_to(self, other_account, amount):
        if self.transfers_used >= self.transfer_limit:
            print("Transfer denied: transfer limit reached.")
            return

        if amount <= 0:
            print("Transfer amount must be positive.")
            return

        remaining = self.current_balance - amount
        if remaining < self.minimum_balance:
            print("Transfer denied: would go below minimum balance.")
            return

        self.current_balance = remaining
        other_account.current_balance += amount
        self.transfers_used += 1

        print(f"Transfer successful: {amount:.2f} sent to {other_account.customer_name}.")
        print(f"Transfers used: {self.transfers_used}/{self.transfer_limit}")
