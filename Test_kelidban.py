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
