class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, item):
        new_node = Node(item, None)
        new_node.left = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")

        item = self.top.key
        self.top = self.top.left
        self.size -= 1
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty stack")

        return self.top.key

    def is_empty(self):
        return self.top is None

    def __len__(self):
        return self.size

class AvlTree:
    def __init__(self):
        self.root = None
        self.size = 0
        self.is_new = False

    def _height(self, node):
        if node == None :
            return 0
        return node.height

    #AVL self-balance rules
    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node):
        #BF formula , BF = {-1 , 0 , 1}
        if node == None :
            return 0
        return self._height(node.left) - self._height(node.right)


    #AVL rotating methods
    def _rotate_left(self, z):
        y = z.right
        x = y.left

        y.left = z
        z.right = x

        self ._update_height(z)
        self._update_height(y)
        return y


    def _rotate_right(self, z):
        y = z.left
        x = y.right

        y.right = z
        z.left = x

        self._update_height(z)
        self._update_height(y)
        return y

    def _rebalance(self, node):
        #LL, RR, LR, RL rotation
        self._update_height(node)

        bf = self._balance_factor(node)

        if bf > 1 :            #left heavy
            if self._balance_factor(node.left) < 0 :  #LR
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)      #LL (and LR second part)

        if bf < -1 :  #right heavy
            if self._balance_factor(node.right) > 0 :  #RL
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)   #RR (and RL second part)
        return node

    # main AVL methods
    def insert(self, key, value):
        self.is_new = False
        self.root = self._insert(self.root,key,value)   # recursive
        if self.is_new :
            self.size +=1

    def _insert(self, node , key , value):
        if node is None :
            self.is_new = True        # finding the blank spot
            return Node(key, value)
        # finding insertion spot (BST rules)
        elif key < node.key :
            node.left = self._insert(node.left, key, value)

        elif key > node.key :
            node.right = self._insert(node.right , key , value)

        else :             #duplicated key
            node.vlaue = value   # set the new value for that key
            return node

        return self._rebalance(node)

    def delete(self, key):
        pass

    def search(self, key):
        node = self.root
        # same as BST
        while node :
            if key < node.key :
                node = node.left
            elif key > node.key :
                node = node.right
            else :
                return node.value
        return None




    def exists(self, key):
        node = self.root
        # same as search just different return
        while node:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return True
        return False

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
        return self._height(self.root)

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
