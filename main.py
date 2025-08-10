from src.network.node import Node
from src.ledger.blockchain import Blockchain
from src.consensus.pow import ProofOfWork
import threading
import time

def start_network(num_nodes=5):
    blockchain = Blockchain()
    pow_algo = ProofOfWork(difficulty=3)
    nodes = [Node(node_id=i, blockchain=blockchain, consensus=pow_algo) for i in range(num_nodes)]
    
    for node in nodes:
        t = threading.Thread(target=node.run)
        t.daemon = True
        t.start()

    while True:
        time.sleep(10)
        print("Current Blockchain Length:", len(blockchain.chain))

if __name__ == "__main__":
    start_network()
