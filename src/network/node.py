import time
import random
from src.ledger.transaction import Transaction

class Node:
    def __init__(self, node_id, blockchain, consensus):
        self.node_id = node_id
        self.blockchain = blockchain
        self.consensus = consensus

    def run(self):
        while True:
            tx = Transaction(sender=f"User{random.randint(1,10)}", recipient=f"User{random.randint(1,10)}", amount=random.randint(1,100))
            self.blockchain.add_transaction(tx)
            if len(self.blockchain.pending_transactions) >= 2:
                block = self.consensus.mine_block(self.blockchain)
                if block:
                    print(f"Node {self.node_id} mined block {block.index}")
            time.sleep(random.randint(1,3))
