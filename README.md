![GitHub Repo Banner](https://ghrb.waren.build/render/banner?header=%21%5Bpython%5D+KelidBan+%F0%9F%94%91&subheader=AVL+tree-based+key-value+database&bg=3A8A58-000000&color=FFFFFF&headerfont=Open+Sans&subheaderfont=Kinewave&support=false)

# 🔑 Kelidban — AVL Tree-Based Key-Value Database

**Kelidban** is a lightweight key-value database implemented in Python using a self-balancing **AVL Tree**. It was developed as Project 4 for the Data Structures and Algorithms course under the supervision of **Hamed Tabrizchi**.

The project demonstrates how a self-balancing Binary Search Tree can be used to build an efficient database, maintain sorted data, and support dynamic operations with logarithmic time complexity.

---

## 📌 Overview

Kelidban is a small command-line database that accepts commands from the terminal and stores key-value pairs in an AVL Tree.

The project focuses on implementing fundamental data structures and algorithms from scratch, without relying on ready-made tree implementations.

One of its main objectives is to demonstrate the performance difference between a standard Binary Search Tree (BST) and an AVL Tree.

A regular BST can become highly unbalanced when elements are inserted in sorted order, potentially degrading its operations to linear time. An AVL Tree solves this problem by automatically maintaining its balance through rotations after insertion and deletion.

### Key Highlights

- Self-balancing AVL Tree implementation.
- Key-value storage with insertion, retrieval, and deletion.
- Efficient minimum, maximum, floor, and ceiling queries.
- Iterative range queries using an explicit stack.
- Tree integrity validation.
- File-based data persistence.
- Performance comparison between a regular BST and an AVL Tree.

---

## ✨ Features and Commands

Kelidban provides a command-line interface for interacting with the database.

| Command         | Description                                                                |
| --------------- | -------------------------------------------------------------------------- |
| `SET key value` | Insert a new key-value pair or update an existing key.                     |
| `GET key`       | Retrieve the value associated with a key.                                  |
| `DEL key`       | Remove a key-value pair from the database.                                 |
| `EXISTS key`    | Check whether a key exists.                                                |
| `MIN`           | Retrieve the smallest key in the tree.                                     |
| `MAX`           | Retrieve the largest key in the tree.                                      |
| `FLOOR x`       | Find the largest key less than or equal to `x`.                            |
| `CEIL x`        | Find the smallest key greater than or equal to `x`.                        |
| `RANGE a b`     | Retrieve all keys within the inclusive interval `[a, b]`, in sorted order. |
| `SAVE file`     | Save the database contents to a file.                                      |
| `LOAD file`     | Load database contents from a file.                                        |
| `VALIDATE`      | Verify BST ordering, AVL balance, and stored node heights.                 |
| `STATS`         | Display the number of stored keys and the tree height.                     |
| `exit` / `quit` | Exit the application.                                                      |

### Command-Line Example

The following example demonstrates a typical database session:

```text
kv> SET apple 10
OK

kv> SET banana 7
OK

kv> SET cherry 3
OK

kv> SET date 12
OK

kv> GET banana
7

kv> EXISTS apple
True

kv> FLOOR blueberry
banana

kv> CEIL blueberry
cherry

kv> RANGE b d
banana=7, cherry=3

kv> DEL banana
OK

kv> STATS
n=3 height=2

kv> VALIDATE
OK (order, balance, heights)

kv> SAVE db.txt
3 keys written
```

*Note: The output shown above is an illustrative example. Actual output formatting depends on the command-line implementation.*

---

## 🏗️ Data Structure Design

The database is built around three main components.

### 1. Node

Each node represents one key-value pair in the AVL Tree.

A node contains:

- `key`: The key used to identify and organize the data.
- `value`: The value associated with the key.
- `left`: Reference to the left child.
- `right`: Reference to the right child.
- `height`: The stored height of the node.

The tree follows the Binary Search Tree property:

- Every key in the left subtree is smaller than its parent key.
- Every key in the right subtree is greater than its parent key.

### 2. AvlTree

The `AvlTree` class manages the main database structure.

It implements the core tree operations, including:

- Insertion
- Deletion
- Search
- Minimum and maximum lookup
- Floor and ceiling queries
- Tree balancing
- Structural validation

#### AVL Balancing

An AVL Tree maintains the following balance condition for every node:

[
BF(node) = height(left) - height(right)
]

The balance factor must always be one of:

[
BF(node) \in {-1,0,1}
]

When an insertion or deletion violates this condition, the tree performs rotations to restore its balance.

The four rotation cases are:

| Case             | Required Rotation                  |
| ---------------- | ---------------------------------- |
| LL (Left-Left)   | Right Rotation                     |
| RR (Right-Right) | Left Rotation                      |
| LR (Left-Right)  | Left Rotation, then Right Rotation |
| RL (Right-Left)  | Right Rotation, then Left Rotation |

\<details> \<summary>Why are rotations necessary?\</summary>

Consider inserting sorted keys into a regular Binary Search Tree:

```text
10
  \
   20
     \
      30
        \
         40
```

The tree becomes unbalanced and behaves similarly to a linked list.

An AVL Tree detects this imbalance and performs rotations to produce a more balanced structure.

For example:

```text
       20
      /  \
    10    30
            \
             40
```

This keeps the tree height logarithmic and prevents operations from degrading to linear time.

\</details>

### 3. Stack

The project implements a custom `Stack` data structure.

It is used by the range-query functionality to perform iterative tree traversal without relying on recursive calls.

This demonstrates how a stack can be used to manage traversal state explicitly.

---

## 🔍 Range Queries

The `RANGE a b` command retrieves all keys satisfying:

[
a \leq key \leq b
]

The results are returned in sorted order.

Unlike a simple full-tree traversal, the implementation uses an explicit stack and prunes subtrees that cannot contain valid results.

This avoids visiting unnecessary nodes and makes range queries more efficient.

For example:

```text
kv> RANGE banana date
banana=7, cherry=3, date=12
```

The implementation is iterative and does not require recursive traversal.

---

## ✅ Tree Validation

The `VALIDATE` command checks the structural correctness of the AVL Tree.

It verifies three important properties:

**1. BST Ordering**

Ensures that every node satisfies the global Binary Search Tree ordering constraints.

**2. AVL Balance**

Checks that the height difference between the left and right subtrees of every node does not exceed one.

**3. Height Consistency**

Verifies that every node stores the correct height based on its children.

The command should report:

```text
kv> VALIDATE
OK (order, balance, heights)
```

If any of these conditions is violated, the tree should be reported as invalid.

Validation takes linear time because every node must be examined.

---

## ⚡ Time and Space Complexity

One of the main advantages of AVL Trees is their guaranteed logarithmic height.

For a tree containing `n` nodes:

| Operation          | Time Complexity |
| ------------------ | --------------: |
| INSERT             |        O(log n) |
| DELETE             |        O(log n) |
| SEARCH             |        O(log n) |
| MIN                |        O(log n) |
| MAX                |        O(log n) |
| FLOOR              |        O(log n) |
| CEIL               |        O(log n) |
| RANGE              |    O(log n + k) |
| VALIDATE           |            O(n) |
| Total Tree Storage |            O(n) |

Where:

- `n` represents the total number of stored nodes.
- `k` represents the number of keys returned by a range query.

### Additional Notes

- `MIN`, `MAX`, `FLOOR`, and `CEIL` follow at most one root-to-leaf path.
- `RANGE` uses an explicit stack and avoids visiting irrelevant subtrees.
- `VALIDATE` examines the entire tree, so its time complexity is O(n).
- The AVL Tree requires O(n) memory to store its nodes.
- The lookup operations are implemented iteratively and require O(1) auxiliary space.

---

## 📊 Performance Benchmarking

An important objective of this project is to compare a regular Binary Search Tree with an AVL Tree.

The benchmark considers two insertion patterns:

**1. Sorted Input**

Keys are inserted in ascending order. This is a worst-case scenario for a regular, unbalanced BST.

**2. Random Input**

Keys are inserted in a randomized order to examine the behavior of both tree implementations under less structured input.

The experiment uses `10^5` keys and compares tree height and execution time.

### Benchmark Results

| Input Pattern | Data Structure | Tree Height | Execution Time |
| ------------- | -------------- | ----------: | -------------: |
| Sorted        | Regular BST    |           — |              — |
| Sorted        | AVL Tree       |           — |              — |
| Random        | Regular BST    |           — |              — |
| Random        | AVL Tree       |           — |              — |

*Benchmark measurements should be populated after running the experiment.*

### Expected Behavior

- A regular BST can reach a height of O(n) with sorted insertion.
- An AVL Tree maintains a height of O(log n), regardless of insertion order.
- AVL rotations introduce some additional insertion and deletion overhead.
- AVL Trees provide more predictable search performance.

### Benchmarking Tips

For meaningful results:

1. Use the same input keys for both implementations.
2. Run the benchmarks under the same machine and Python environment.
3. Repeat each experiment several times.
4. Report average or median execution times.
5. Record the Python version and hardware specifications.
6. Avoid measuring unrelated operations as part of the insertion benchmark.

Do not fill the benchmark table with estimated values; use actual measurements.

---

## 🚀 Installation and Execution

### Requirements

- Python 3
- Git

No additional package installation instructions are provided here because dependencies should be confirmed against the actual project files.

### Clone the Repository

```bash
git clone https://github.com/amir06sx/AVL_Tree-database.git
```

### Navigate to the Project Directory

```bash
cd AVL_Tree-database
```

### Run the Application

```bash
python3 kelidban.py
```

This assumes the command-line entry point is configured in `kelidban.py`.

### Run the Tests

```bash
python3 Test_kelidban.py
```

---

## 🧪 Testing and Edge Cases

Testing is essential for ensuring that the tree remains correct after multiple operations.

The following scenarios should be covered by the test suite:

| Test Scenario            | Expected Behavior                                                    |
| ------------------------ | -------------------------------------------------------------------- |
| Empty tree               | Operations handle the absence of nodes correctly.                    |
| Single-node tree         | Insertion, search, deletion, MIN, and MAX work correctly.            |
| Sorted insertion         | AVL rotations maintain balance.                                      |
| Reverse-sorted insertion | AVL rotations maintain balance.                                      |
| Random insertion         | The tree remains valid after insertions.                             |
| Duplicate key            | The existing value is updated rather than creating a duplicate node. |
| Missing key              | Search and deletion handle nonexistent keys correctly.               |
| Boundary queries         | FLOOR and CEIL handle keys outside the stored range.                 |
| Range queries            | Only keys within the requested interval are returned.                |
| Save and load            | Data is preserved according to the persistence format.               |
| Validation               | Incorrect ordering, balance, or heights are detected.                |

### Important Implementation Considerations

- Keep node heights updated after every insertion, deletion, and rotation.
- Ensure all four AVL rotation cases are handled correctly.
- Test deletion carefully because removing a node can cause imbalance at multiple ancestors.
- Ensure that `FLOOR` and `CEIL` return the correct boundary key when an exact match exists.
- Handle empty trees without attempting to access node attributes.
- Make sure range-query results are sorted and respect both interval boundaries.

---

## ⚠️ Notes and Limitations

- **Key ordering:** The AVL Tree requires keys to be consistently comparable. The examples in this README use string keys.
- **Duplicate keys:** `SET` updates an existing key rather than creating a second node with the same key.
- **Missing results:** `MIN`, `MAX`, `FLOOR`, and `CEIL` should handle empty trees or missing candidates appropriately.
- **Persistence:** The supported value types and file format depend on the actual `SAVE` and `LOAD` implementation. Do not assume every Python object can be serialized.
- **Range boundaries:** The documented range is inclusive, meaning both `a` and `b` may appear in the results.
- **Performance:** Actual execution times depend on the hardware, Python version, and test data.

---

## 🎯 Learning Objectives

This project provides practical experience with fundamental Data Structures and Algorithms concepts:

- Understanding Binary Search Trees and self-balancing trees.
- Implementing AVL Tree rotations from scratch.
- Maintaining node heights and balance factors.
- Designing efficient searching and insertion algorithms.
- Handling deletion and tree rebalancing.
- Implementing iterative tree traversal using a stack.
- Understanding range-query optimization.
- Validating complex data structures.
- Analyzing time and space complexity.
- Comparing theoretical complexity with practical performance.

---

## 📁 Project Structure

```text
AVL_Tree-database/
│
├── kelidban.py          # Main project implementation
├── Test_kelidban.py     # Test suite
└── README.md            # Project documentation
```

---

## 📋 Implementation Checklist

The following checklist can be used to track project progress. Update each item after implementing and testing the corresponding functionality.

- [ ] AVL Tree insertion and rotations
- [ ] Balanced deletion
- [ ] Search and key-value operations
- [ ] MIN and MAX commands
- [ ] FLOOR and CEIL commands
- [ ] Custom Stack implementation
- [ ] Iterative RANGE query
- [ ] SAVE and LOAD functionality
- [ ] VALIDATE functionality
- [ ] Tree visualization
- [ ] Performance benchmarking
- [ ] Comprehensive test suite and report

---

## 👨‍💻 Author

[**amir06sx**](https://github.com/amir06sx)

Developed as Project 4 for the Data Structures and Algorithms course.

**Instructor:** Hamed Tabrizchi

---

*Built with Python and a passion for Data Structures and Algorithms.*
