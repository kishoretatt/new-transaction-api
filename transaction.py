class Transaction:
    def __init__(self, transaction_id, amount, sender, receiver):
        self.transaction_id = transaction_id
        self.amount = amount
        self.sender = sender
        self.receiver = receiver

    def process_transaction(self):
        return f"Transaction {self.transaction_id} processed successfully"

