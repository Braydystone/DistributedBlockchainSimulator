import time
from src.ledger.block import Block

class ProofOfWork:
    def __init__(self, difficulty):
        self.difficulty = difficulty

    def mine_block(self, blockchain):
        last_block = blockchain.chain[-1]
        new_block = Block(len(blockchain.chain), blockchain.hash_block(last_block), blockchain.pending_transactions, time.time())
        prefix = '0' * self.difficulty
        while not blockchain.hash_block(new_block).startswith(prefix):
            new_block.nonce += 1
        blockchain.add_block(new_block)
        return new_block
