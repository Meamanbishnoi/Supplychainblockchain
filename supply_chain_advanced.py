import hashlib
import json
import time

# ---- BLOCK CLASS ----
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = str(self.index) + str(self.timestamp) + json.dumps(self.data) + self.previous_hash
        return hashlib.sha256(block_string.encode()).hexdigest()

# ---- BLOCKCHAIN CLASS ----
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, time.ctime(), {"info": "Genesis Block"}, "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, data):
        prev_block = self.get_last_block()
        new_block = Block(len(self.chain), time.ctime(), data, prev_block.hash)
        self.chain.append(new_block)

    def display_chain(self):
        print("\n===== SUPPLY CHAIN BLOCKCHAIN =====")
        for block in self.chain:
            print("\nBlock Index:", block.index)
            print("Timestamp:", block.timestamp)
            print("Data:", block.data)
            print("Hash:", block.hash)
            print("Previous Hash:", block.previous_hash)
        print("\n===================================\n")

# ---- SUPPLY CHAIN FUNCTIONS ----
def manufacturer_add_product(blockchain):
    pid = input("Enter Product ID: ")
    pname = input("Enter Product Name: ")
    data = {
        "Stage": "Manufactured",
        "Product_ID": pid,
        "Product_Name": pname,
        "From": "Manufacturer",
        "To": "Distributor"
    }
    blockchain.add_block(data)
    print(f"✅ Product '{pname}' added by Manufacturer.")

def distributor_receive(blockchain):
    pid = input("Enter Product ID: ")
    data = {
        "Stage": "Distributed",
        "Product_ID": pid,
        "From": "Distributor",
        "To": "Retailer"
    }
    blockchain.add_block(data)
    print(f"📦 Product ID '{pid}' sent to Retailer.")

def retailer_receive(blockchain):
    pid = input("Enter Product ID: ")
    data = {
        "Stage": "Retailing",
        "Product_ID": pid,
        "From": "Retailer",
        "To": "Customer"
    }
    blockchain.add_block(data)
    print(f"🏪 Product ID '{pid}' is now available to Customer.")

def customer_receive(blockchain):
    pid = input("Enter Product ID: ")
    data = {
        "Stage": "Delivered",
        "Product_ID": pid,
        "From": "Retailer",
        "To": "Customer"
    }
    blockchain.add_block(data)
    print(f"🎉 Product ID '{pid}' delivered to Customer.")

# ---- MAIN MENU ----
def menu():
    print("\n===== SUPPLY CHAIN TRACKER =====")
    print("1. Manufacturer adds product")
    print("2. Distributor updates product")
    print("3. Retailer updates product")
    print("4. Customer receives product")
    print("5. Show Blockchain")
    print("6. Exit")
    print("================================")

if __name__ == "__main__":
    sc_chain = Blockchain()

    while True:
        menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            manufacturer_add_product(sc_chain)
        elif choice == '2':
            distributor_receive(sc_chain)
        elif choice == '3':
            retailer_receive(sc_chain)
        elif choice == '4':
            customer_receive(sc_chain)
        elif choice == '5':
            sc_chain.display_chain()
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")
