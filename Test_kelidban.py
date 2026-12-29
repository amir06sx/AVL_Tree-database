from kelidban import AvlTree, Stack, KeyValueDB

# Testing AVL_Tree
"""print("Testing AVL_Tree:")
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
print(len(s))"""

# Testing min, max, floor, ceil
print("Testing min, max, floor, ceil: ")
empty_tree = AvlTree()
print(empty_tree.min(), empty_tree.max(), empty_tree.floor(0), empty_tree.ceil(0))

single_tree = AvlTree()
single_tree.insert(10, 100)
print(single_tree.min(), single_tree.max(), single_tree.floor(15), single_tree.ceil(5))

tree = AvlTree()
for k in [50, 20, 70, 10, 30]:
    tree.insert(k, k*k)
print(tree.min(), tree.max(), tree.floor(100), tree.ceil(25))


# Testing save / load
'''print("Testing save/load: ")
t1 = AvlTree()
for k, v in [("banana", "7"), ("apple", "10"), ("cherry", "3")]:
    t1.insert(k, v)
print(t1.save("db.txt"))
t2 = AvlTree()
print(t2.load("db.txt"))
print(t2.search("apple"))
print(t2.validate())'''

# Testing range

print("Testing range")
t = AvlTree()
for k in [50, 20, 70, 10, 30, 60, 80]:
    t.insert(k, k)

print(len(t.range(20, 70)))                 
print(len(t.range(90, 100)))                
print(sum(v for _, v in t.range(30, 30)))  
