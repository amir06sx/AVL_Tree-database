from kelidban import AvlTree, Stack, KeyValueDB

# Testing AVL_Tree
print("Testing AVL_Tree:")
t = AvlTree()
for k in [1,2,3,4,5]:
    t.insert(k,k*k)

print(t.root.key)
print(t.root.left.key , t.root.right.key)
print(t.height() , t.size)
print(t.search(4))

# Testing Stack
print("Testing Stack:")
s = Stack()
s.push(10)
s.push(20)
s.push(30)

print(s.peek())
print(s.pop())
print(s.pop())
print(len(s))

# Testing min
print("Testing min")
# Empty tree
empty_tree = AvlTree()
print(empty_tree.min())  # None

# Single-node tree
single_tree = AvlTree()
single_tree.insert(10, 100)
print(single_tree.min())  # 10

# Multiple nodes
tree = AvlTree()
for k in [50, 20, 70, 10, 30]:
    tree.insert(k, k*k)
    
# Testing save / load
print("Testing save/load")
t1 = AvlTree()
for k, v in [("banana", "7"), ("apple", "10"), ("cherry", "3")]:
    t1.insert(k, v)
print(t1.save("db.txt"))
t2 = AvlTree()
print(t2.load("db.txt"))
print(t2.search("apple"))
print(t2.validate())

print(tree.min())  # 10
