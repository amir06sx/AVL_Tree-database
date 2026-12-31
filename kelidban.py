import json
import os


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1
        self.size = 1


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
        if node is None:
            return 0
        return node.height

    def _size(self, node):
        if node is None:
            return 0
        return node.size

    # Update both height and subtree size
    def _update_height(self, node):
        if node is None:
            return

        node.height = 1 + max(
            self._height(node.left),
            self._height(node.right)
        )

        node.size = (
            1
            + self._size(node.left)
            + self._size(node.right)
        )

    def _balance_factor(self, node):
        if node is None:
            return 0

        return self._height(node.left) - self._height(node.right)

    # AVL rotations
    def _rotate_left(self, z):
        y = z.right
        x = y.left

        y.left = z
        z.right = x

        self._update_height(z)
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
        if node is None:
            return None

        self._update_height(node)

        bf = self._balance_factor(node)

        if bf > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._rotate_left(node.left)

            return self._rotate_right(node)

        if bf < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._rotate_right(node.right)

            return self._rotate_left(node)

        return node

    # Insert
    def insert(self, key, value):
        self.is_new = False
        self.root = self._insert(self.root, key, value)

        if self.is_new:
            self.size += 1

    def _insert(self, node, key, value):
        if node is None:
            self.is_new = True
            return Node(key, value)

        if key < node.key:
            node.left = self._insert(node.left, key, value)

        elif key > node.key:
            node.right = self._insert(node.right, key, value)

        else:
            node.value = value
            return node

        return self._rebalance(node)

    # Delete
    def delete(self, key):
        self.is_new = False
        self.root = self._delete(self.root, key)

        if self.is_new:
            self.size -= 1
            return True

        return False

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete(node.left, key)

        elif key > node.key:
            node.right = self._delete(node.right, key)

        else:
            self.is_new = True

            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            # Find the smallest node in the right subtree
            successor = node.right

            while successor.left is not None:
                successor = successor.left

            node.key = successor.key
            node.value = successor.value

            # Remove the successor without changing tree.size again
            node.right = self._delete_successor(
                node.right,
                successor.key
            )

        return self._rebalance(node)

    def _delete_successor(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_successor(node.left, key)

        elif key > node.key:
            node.right = self._delete_successor(node.right, key)

        else:
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

        return self._rebalance(node)

    # Search
    def search(self, key):
        node = self.root

        while node:
            if key < node.key:
                node = node.left

            elif key > node.key:
                node = node.right

            else:
                return node.value

        return None

    def exists(self, key):
        node = self.root

        while node:
            if key < node.key:
                node = node.left

            elif key > node.key:
                node = node.right

            else:
                return True

        return False

    # Minimum and maximum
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

    # Floor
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

    # Ceil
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

    # RANK: number of keys strictly smaller than key
    def rank(self, key):
        result = 0
        current = self.root

        while current is not None:
            if key <= current.key:
                current = current.left

            else:
                result += self._size(current.left) + 1
                current = current.right

        return result

    # SELECT: return the k-th smallest key (1-based)
    def select(self, k):
        if not isinstance(k, int) or k < 1 or k > self.size:
            raise ValueError("k is out of range")

        current = self.root

        while current is not None:
            left_size = self._size(current.left)

            if k == left_size + 1:
                return current.key

            elif k <= left_size:
                current = current.left

            else:
                k -= left_size + 1
                current = current.right

        return None

    # Range
    def range(self, a, b):
        if self.root is None or a > b:
            return []

        result = []
        stack = Stack()
        current = self.root

        while current is not None or not stack.is_empty():
            while current is not None:
                if current.key < a:
                    current = current.right
                else:
                    stack.push(current)
                    current = current.left

            if stack.is_empty():
                break

            current = stack.pop()

            if current.key > b:
                break

            if a <= current.key <= b:
                result.append((current.key, current.value))

            current = current.right

        return result

    
    # Save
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

                f.write(
                    json.dumps(
                        [node.key, node.value],
                        ensure_ascii=False
                    ) + "\n"
                )

                count += 1
                node = node.right

        os.replace(temp_name, filename)
        return count

    # Load
    def load(self, filename):
        new_tree = AvlTree()

        with open(filename, "r", encoding="utf-8") as f:
            for number, line in enumerate(f, start=1):
                if not line.strip():
                    continue

                try:
                    key, value = json.loads(line)
                except (ValueError, TypeError):
                    raise ValueError(
                        f"invalid data on line {number}"
                    )

                new_tree.insert(key, value)

        self.root = new_tree.root
        self.size = new_tree.size

        return self.size

    # Validate AVL structure, ordering, heights and subtree sizes
    def validate(self):
        if self.root is None:
            return self.size == 0

        unbounded = object()

        stack = [
            (self.root, unbounded, unbounded, False)
        ]

        visited = set()
        calculated_heights = {}
        calculated_sizes = {}

        while stack:
            node, lower, upper, children_processed = stack.pop()

            try:
                key = node.key
                left = node.left
                right = node.right
            except AttributeError:
                return False

            node_id = id(node)

            if not children_processed:
                if node_id in visited:
                    return False

                visited.add(node_id)

                try:
                    if lower is not unbounded and not lower < key:
                        return False

                    if upper is not unbounded and not key < upper:
                        return False

                except (TypeError, ValueError):
                    return False

                stack.append(
                    (node, lower, upper, True)
                )

                if right is not None:
                    stack.append(
                        (right, key, upper, False)
                    )

                if left is not None:
                    stack.append(
                        (left, lower, key, False)
                    )

            else:
                left_height = calculated_heights.get(
                    id(left), 0
                )

                right_height = calculated_heights.get(
                    id(right), 0
                )

                left_size = calculated_sizes.get(
                    id(left), 0
                )

                right_size = calculated_sizes.get(
                    id(right), 0
                )

                expected_height = 1 + max(
                    left_height,
                    right_height
                )

                expected_size = (
                    1 + left_size + right_size
                )

                try:
                    if abs(left_height - right_height) > 1:
                        return False

                    if node.height != expected_height:
                        return False

                    if node.size != expected_size:
                        return False

                except (AttributeError, TypeError, ValueError):
                    return False

                calculated_heights[node_id] = expected_height
                calculated_sizes[node_id] = expected_size

        return calculated_sizes[id(self.root)] == self.size

    # Height
    def height(self):
        return self._height(self.root)

    # Print tree
    def print_tree(self):
        if self.root is None:
            print("(empty)")
            return

        lines, _ = self._draw(self.root)

        for line in lines:
            print(line.rstrip())

    def _draw(self, node):
        label = str(node.key)

        if node.left is None and node.right is None:
            return [label], len(label) // 2

        left, left_mid = (
            self._draw(node.left)
            if node.left else ([], 0)
        )

        right, right_mid = (
            self._draw(node.right)
            if node.right else ([], 0)
        )

        lw = len(left[0]) if left else 0
        rw = len(right[0]) if right else 0
        gap = " " * len(label)

        top = label
        branch = gap

        if left:
            top = (
                " " * (left_mid + 1)
                + "_" * (lw - left_mid - 1)
                + top
            )

            branch = (
                " " * left_mid
                + "/"
                + " " * (lw - left_mid - 1)
                + branch
            )

        if right:
            top += (
                "_" * right_mid
                + " " * (rw - right_mid)
            )

            branch += (
                " " * right_mid
                + "\\"
                + " " * (rw - right_mid - 1)
            )

        lines = [top, branch]

        for i in range(max(len(left), len(right))):
            l = left[i] if i < len(left) else " " * lw
            r = right[i] if i < len(right) else " " * rw

            lines.append(l + gap + r)

        return lines, lw + len(label) // 2

    
    # Graphviz
    def to_graphviz(self, show_height=False):
        lines = [
            "digraph AVL {",
            "    graph [ordering=out];",
            '    node [shape=circle, fontname="Helvetica"];',
        ]
        if self.root is not None:
            counter = [0]
            self._dot_node(self.root, lines, counter, show_height)
        lines.append("}")
        return "\n".join(lines)

    
    def _dot_node(self, node, lines, counter, show_height):
        my_id = counter[0]
        counter[0] += 1

        label = str(node.key).replace("\\", "\\\\").replace('"', '\\"')
        if show_height:
            label += f"\\nh={node.height}"
        lines.append(f'    n{my_id} [label="{label}"];')

        for side, child in (("l", node.left), ("r", node.right)):
            if child is None:
                ghost = f"g{my_id}{side}"
                lines.append(f"    {ghost} [shape=point, style=invis];")
                lines.append(f"    n{my_id} -> {ghost} [style=invis];")
            else:
                child_id = counter[0]
                lines.append(f"    n{my_id} -> n{child_id};")
                self._dot_node(child, lines, counter, show_height)


    def save_graphviz(self, filename, show_height=False):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.to_graphviz(show_height))




class KeyValueDB:
    def __init__(self):
        self.tree = AvlTree()

        self._commands = {
            "SET": self.cmd_set,
            "GET": self.cmd_get,
            "DEL": self.cmd_del,
            "EXISTS": self.cmd_exists,
            "MIN": self.cmd_min,
            "MAX": self.cmd_max,
            "FLOOR": self.cmd_floor,
            "CEIL": self.cmd_ceil,
            "RANGE": self.cmd_range,
            "RANK": self.cmd_rank,
            "SELECT": self.cmd_select,
            "SAVE": self.cmd_save,
            "LOAD": self.cmd_load,
            "VALIDATE": self.cmd_validate,
            "STATS": self.cmd_stats,
            "PRINT": self.cmd_print,
            "GRAPHVIZ": self.cmd_graphviz
        }

    def execute(self, line):
        parts = line.split(maxsplit=2)

        if not parts:
            return None

        cmd = parts[0].upper()
        args = parts[1:]

        call_method = self._commands.get(cmd)

        if call_method is None:
            return f"unknown command {parts[0]}"

        try:
            return call_method(args)

        except (OSError, ValueError) as err:
            return f"error: {err}"


    def parse_key(self, key):
        try:
            return int(key)
        except ValueError:
            return key

    # SET
    def cmd_set(self, args):
        if len(args) != 2:
            return "usage: SET key value"
        
        key = self.parse_key(args[0])
        self.tree.insert(key , args[1])
        return "OK"

    # GET
    def cmd_get(self, args):
        if len(args) != 1:
            return "usage: GET key"
        
        key = self.parse_key(args[0])
        value = self.tree.search(key)

        if value is not None:
            return value

        return "not found"

    # DELETE
    def cmd_del(self, args):
        if len(args) != 1:
            return "usage: DEL key"
        
        key = self.parse_key(args[0])

        if self.tree.delete(key):
            return "OK"

        return "not found"

    # EXISTS
    def cmd_exists(self, args):
        if len(args) != 1:
            return "usage: EXISTS key"
        
        key = self.parse_key(args[0])
        return self.tree.exists(key)

    # MIN
    def cmd_min(self, args):
        k = self.tree.min()
        return k if k is not None else "empty"

    # MAX
    def cmd_max(self, args):
        k = self.tree.max()
        return k if k is not None else "empty"

    # FLOOR
    def cmd_floor(self, args):
        if len(args) != 1:
            return "usage: FLOOR key"

        key = self.parse_key(args[0])
        k = self.tree.floor(key)
        return k if k is not None else "not found"

    # CEIL
    def cmd_ceil(self, args):
        if len(args) != 1:
            return "usage: CEIL key"
        
        key = self.parse_key(args[0])
        k = self.tree.ceil(key)
        return k if k is not None else "not found"

    # RANGE
    def cmd_range(self, args):
        if len(args) != 2:
            return "usage: RANGE start end"
        
        key1 = self.parse_key(args[0])
        key2 = self.parse_key(args[1])

        result = self.tree.range(key1, key2)
        return result

    # RANK
    def cmd_rank(self, args):
        if len(args) != 1:
            return "usage: RANK key"
        
        key = self.parse_key(args[0])
        return self.tree.rank(key)

    # SELECT
    def cmd_select(self, args):
        if len(args) != 1:
            return "usage: SELECT k"

        k = self.parse_key(args[0])
        return self.tree.select(k)

    # SAVE
    def cmd_save(self, args):
        if len(args) != 1:
            return "usage: SAVE filename"

        return f"{self.tree.save(args[0])} keys written"

    # LOAD
    def cmd_load(self, args):
        if len(args) != 1:
            return "usage: LOAD filename"

        return f"{self.tree.load(args[0])} keys loaded"

    # VALIDATE
    def cmd_validate(self, args):
        if self.tree.validate():
            return "OK (order, balance, heights)"

        return "invalid"

    # STATS
    def cmd_stats(self, args):
        return f"n ={self.tree.size} height ={self.tree.height()}"

    # PRINT
    def cmd_print(self, args):
        self.tree.print_tree()

    # Graphviz
    def cmd_graphviz(self, args):
        if len(args) != 1:
            return "usage: GRAPHVIZ filename.dot"
        self.tree.save_graphviz(args[0])
        return f"written to {args[0]}"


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
