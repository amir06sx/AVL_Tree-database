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

# Testing min , max
print("Testing min: ")
empty_tree = AvlTree()
print(empty_tree.min())

single_tree = AvlTree()
single_tree.insert(5, 25)
print(single_tree.min())

tree = AvlTree()
for k in [50, 20, 70, 10, 30]:
    tree.insert(k, k*k)
print(tree.min())

print("Testing max: ")
t = AvlTree()
for k in [2, 3, 1, 4, 5]:
    t.insert(k , k*k)
print(t.max())


# Testing save / load
print("Testing save/load: ")
t1 = AvlTree()
for k, v in [("banana", "7"), ("apple", "10"), ("cherry", "3")]:
    t1.insert(k, v)
print(t1.save("db.txt"))
t2 = AvlTree()
print(t2.load("db.txt"))
print(t2.search("apple"))
print(t2.validate())
