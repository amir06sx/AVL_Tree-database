import json
import os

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
            node.value = value   # set the new value for that key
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
        if self.root is None:
            return None

        current = self.root

        while current.left is not None:
            current = current.left

        return current.key

    def max(self):
        if self.root is None:
            return None

        current = self.root

        while current.right is not None:
            current = current.right

        return current.key

    def floor(self, key):
        current = self.root
        candidate = None

        while current is not None:
            if current.key == key:
                return current.key

            elif current.key > key:
                current = current.left

            else:
                candidate = current
                current = current.right

        return candidate.key if candidate is not None else None

    def ceil(self, key):
        current = self.root
        candidate = None

        while current is not None:
            if current.key == key:
                return current.key

            elif current.key < key:
                current = current.right

            else:
                candidate = current
                current = current.left

        return candidate.key if candidate is not None else None


    def range(self, a, b):
        pass



    # load / save
    def save(self, filename):
        temp_name = filename + ".tmp"
        count = 0
        stack = Stack()
        node = self.root
        with open(temp_name, "w", encoding="utf-8") as f:
            while node is not None or not stack.is_empty():
                while node is not None:
                    stack.push(node)
                    node = node.left
                node = stack.pop()
                f.write(json.dumps([node.key, node.value], ensure_ascii=False) + "\n")
                count += 1
                node = node.right
        os.replace(temp_name, filename)
        return count

    def load(self, filename):
        new_tree = AvlTree()
        with open(filename, "r", encoding="utf-8") as f:
            for number, line in enumerate(f, start=1):
                if not line.strip():
                    continue
                try:
                    key, value = json.loads(line)
                except (ValueError, TypeError):
                    raise ValueError(f"invalid data on line {number}")
                new_tree.insert(key, value)
        self.root = new_tree.root
        self.size = new_tree.size
        return self.size



    def validate(self):
        if self.root is None:
            return True

        unbounded = object()
        # (node, lower bound, upper bound, children already processed)
        stack = [(self.root, unbounded, unbounded, False)]
        visited = set()
        calculated_heights = {}

        while stack:
            node, lower, upper, children_processed = stack.pop()

            # A node must have the attributes used by this AVL implementation.
            try:
                key = node.key
                left = node.left
                right = node.right
            except AttributeError:
                return False

            node_id = id(node)

            if not children_processed:
                # A repeated identity indicates a cycle or a shared child;
                # either means the structure is not a proper tree.
                if node_id in visited:
                    return False
                visited.add(node_id)

                # Strict bounds also reject duplicate keys and catch ordering
                # violations that are not visible from a node's parent alone.
                try:
                    if lower is not unbounded and not lower < key:
                        return False
                    if upper is not unbounded and not key < upper:
                        return False
                except (TypeError, ValueError):
                    return False

                stack.append((node, lower, upper, True))
                if right is not None:
                    stack.append((right, key, upper, False))
                if left is not None:
                    stack.append((left, lower, key, False))
            else:
                # Calculate heights from the actual structure rather than
                # trusting the stored child heights being validated.
                left_height = calculated_heights.get(id(left), 0)
                right_height = calculated_heights.get(id(right), 0)
                expected_height = 1 + max(left_height, right_height)

                try:
                    if abs(left_height - right_height) > 1:
                        return False
                    if node.height != expected_height:
                        return False
                except (AttributeError, TypeError, ValueError):
                    return False

                calculated_heights[node_id] = expected_height

        return True




    def height(self):
        return self._height(self.root)

    def print_tree(self):
       if self.root is None:
           print("(empty)")
           return
       lines, _ = self._draw(self.root)
       for line in lines:
           print(line.rstrip())

    def _draw(self, node):
        # returns (lines, column of this node's key); all lines have equal width
       label = str(node.key)
       if node.left is None and node.right is None:
           return [label], len(label) // 2

       left, left_mid = self._draw(node.left) if node.left else ([], 0)
       right, right_mid = self._draw(node.right) if node.right else ([], 0)
       lw = len(left[0]) if left else 0
       rw = len(right[0]) if right else 0
       gap = " " * len(label)

       top, branch = label, gap
       if left:
           top = " " * (left_mid + 1) + "_" * (lw - left_mid - 1) + top
           branch = " " * left_mid + "/" + " " * (lw - left_mid - 1) + branch
       if right:
           top += "_" * right_mid + " " * (rw - right_mid)
           branch += " " * right_mid + "\\" + " " * (rw - right_mid - 1)

       lines = [top, branch]
       for i in range(max(len(left), len(right))):
           l = left[i] if i < len(left) else " " * lw
           r = right[i] if i < len(right) else " " * rw
           lines.append(l + gap + r)

       return lines, lw + len(label) // 2


class KeyValueDB:
    def __init__(self):
        self.tree = AvlTree()
        self._commands = {
            "SET":self.cmd_set ,
            "GET":self.cmd_get ,
            "DEL":self.cmd_del ,
            "EXISTS":self.cmd_exists , 
            "MIN":self.cmd_min ,
            "MAX":self.cmd_max ,
            "FLOOR":self.cmd_floor ,
            "CEIL":self.cmd_ceil ,
            "RANGE":self.cmd_range ,
            "SAVE":self.cmd_save ,
            "LOAD":self.cmd_load ,
            "VALIDATE":self.cmd_validate ,
            "STATS":self.cmd_stats ,
            "PRINT":self.cmd_print
        }

    def execute(self, line):
        parts = line.split(maxsplit=2)
        if not parts :
            return None
        cmd = parts[0].upper()
        args = parts[1:]
        call_method = self._commands.get(cmd)
        if call_method is None :
            return f"unkown command {parts[0]}"
        try :
            return call_method(args)
        except (OSError,ValueError) as err :
            return f"error:{err}"

    def cmd_set(self,args):
        if len(args) != 2 :
            return f"usage: SET key value"
        self.tree.insert(args[0],args[1])
        return "OK"

    def cmd_get(self,args):
        if len(args) != 1 :
            return f"usage: GET key"
        value = self.tree.search(args[0])
        if value != None :
            return value
        else :
            return "not founded"
    
    def cmd_del(self,args):
        if len(args) != 1 :
            return f"usage: DEL key"
        if self.tree.delete(args[0]):
            return "OK"
        else :
            return "not found"


    def cmd_exists(self,args):
        if len(args) != 1 :
            return f"usage: EXISTS key"
        return self.tree.exists(args[0])

    def cmd_min(self,args):
        k = self.tree.min()
        return k if k is not None else "empty"

    def cmd_max(self,args):
        k = self.tree.max()
        return k if k is not None else "empty"

    def cmd_floor(self,args):
        if len(args) != 1:
            return "usage: FLOOR key"
        k = self.tree.floor(args[0])
        return k if k is not None else "not found"


    def cmd_ceil(self,args):
        if len(args) != 1:
            return "usage: CEIL key"
        k = self.tree.ceil(args[0])
        return k if k is not None else "not found"


    def cmd_range(self,args):
            pass

    def cmd_save(self,args):
        if len(args) != 1:
            return "usage: SAVE filename"
        return f"{self.tree.save(args[0])} keys written"

    def cmd_load(self,args):
        if len(args) != 1:
            return "usage: LOAD filename"
        return f"{self.tree.load(args[0])} keys loaded"

    def cmd_validate(self,args):
        if self.tree.validate() :
            return "OK (order, balance, heights)"
        else :
            return "invalid"

    def cmd_stats(self,args):
            return f"n ={self.tree.size} height ={self.tree.height()}"

    def cmd_print(self,args):
        self.tree.print_tree()

def main():
    db = KeyValueDB()
    while True:
        try:
            line = input("kv> ").strip()
        except EOFError:
            break

        if line.lower() in ("exit", "quit"):
            break
        if line:
            out = db.execute(line)
            if out is not None:
                print(out)


if __name__ == "__main__":
    main()
