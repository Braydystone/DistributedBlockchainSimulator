import time
import hashlib
from src.ledger.block import Block

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.pending_transactions = []

    def create_genesis_block(self):
        return Block(0, "0", [], time.time())

    def add_transaction(self, transaction):
        self.pending_transactions.append(transaction)

    def add_block(self, block):
        self.chain.append(block)
        self.pending_transactions = []

    def hash_block(self, block):
        block_string = str(block.__dict__).encode()
        return hashlib.sha256(block_string).hexdigest()
