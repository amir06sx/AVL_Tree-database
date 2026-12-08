class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1  

class Stack:
    def __init__(self):
        pass

    def push(self, item):
        pass

    def pop(self):
        pass

    def peek(self):
        pass

    def is_empty(self):
        pass

    def __len__(self):
        pass


class AvlTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def _height(self, node):
        pass

    #AVL self-balance rules
    def _update_height(self, node):
        pass

    def _balance_factor(self, node):
        #BF formula , BF = {-1 , 0 , 1}
        pass


    #AVL rotating methods
    def _rotate_left(self, z):
        pass

    def _rotate_right(self, z):
        pass

    def _rebalance(self, node):
        #LL, RR, LR, RL rotation
        pass


    # main AVL methods
    def insert(self, key, value):
        pass

    def delete(self, key):
        pass

    def search(self, key):
        pass




    def exists(self, key):
        pass

    def min(self):
        pass

    def max(self):
        pass

    def floor(self, key):
        pass

    def ceil(self, key):
        pass




    def range(self, a, b):
        pass



    # load / save
    def save(self, filename):
        pass

    def load(self, filename):
        pass




    def validate(self):
        pass




    def height(self):
        pass

    def print_tree(self):
        pass


class KeyValueDB:
    def __init__(self):
        self.tree = AvlTree()

    def execute(self, line):
        pass

def main():
    db = KeyValueDB()
    while True:
        line = input("kv> ").strip()

        if line.lower() in ("exit", "quit"):
            break
        if line:
            out = db.execute(line)
            if out is not None:
                print(out)


if __name__ == "__main__":
    main()