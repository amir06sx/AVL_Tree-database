from kelidban import AvlTree, Stack, KeyValueDB

t = AvlTree()
for k in [1,2,3,4,5]:
    t.insert(k,k*k)

print(t.root.key)
print(t.root.left.key , t.root.right.key)
print(t.height() , t.size)
print(t.search(4))

