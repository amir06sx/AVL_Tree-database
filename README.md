
![GitHub Repo Banner](https://ghrb.waren.build/render/banner?header=%21%5Bpython%5D+KelidBan+%F0%9F%94%91&subheader=AVL+tree-based+key-value+database&bg=3A8A58-000000&color=FFFFFF&headerfont=Open+Sans&subheaderfont=Kinewave&support=false)


# 🔑 Kelidban — AVL Tree-Based Key-Value Database

**Kelidban** is a lightweight key-value database implemented in Python using a self-balancing **AVL Tree**. Developed as Project 4 for the Data Structures and Algorithms course under the supervision of **Hamed Tabrizchi**.

## 📌 Overview

Kelidban is a command-line database that stores and manages key-value pairs using an AVL Tree.

The project demonstrates the practical use of self-balancing Binary Search Trees, providing efficient data operations while maintaining logarithmic tree height.

Unlike a regular Binary Search Tree, an AVL Tree automatically restores its balance through rotations after insertions and deletions.

## ✨ Features and Commands

| Command | Description |
|---|---|
| `SET key value` | Insert or update a key-value pair. |
| `GET key` | Retrieve a value. |
| `DEL key` | Delete a key. |
| `EXISTS key` | Check whether a key exists. |
| `MIN` / `MAX` | Find the smallest or largest key. |
| `FLOOR x` | Find the largest key less than or equal to `x`. |
| `CEIL x` | Find the smallest key greater than or equal to `x`. |
| `RANGE a b` | Retrieve keys in the inclusive interval `[a, b]`. |
| `SAVE file` / `LOAD file` | Save or load database contents. |
| `VALIDATE` | Check ordering, balance, and node heights. |
| `STATS` | Display the number of keys and tree height. |
| `exit` / `quit` | Exit the application. |

### Example

```text
kv> SET apple 10
OK
kv> SET banana 7
OK
kv> GET banana
7
kv> FLOOR blueberry
banana
kv> RANGE b d
banana=7, cherry=3
kv> VALIDATE
OK (order, balance, heights)
kv> STATS
n=3 height=2
```

*Example output; actual formatting depends on the CLI implementation.*

## 🏗️ Implementation

The project consists of three main components:

- **Node:** Stores a key, value, references to left and right children, and node height.
- **AvlTree:** Implements insertion, deletion, searching, balancing, and ordered lookup operations.
- **Stack:** A custom stack used for iterative tree traversal.

### AVL Rotations

The tree maintains the balance factor:

\[
BF(node)=height(left)-height(right)
\]

Every node must satisfy:

\[
-1 \leq BF(node) \leq 1
\]

Four rotation cases restore the AVL property:

| Case | Rotation |
|---|---|
| LL | Right Rotation |
| RR | Left Rotation |
| LR | Left Rotation + Right Rotation |
| RL | Right Rotation + Left Rotation |

### Range Queries and Validation

`RANGE` uses an explicit stack to perform iterative in-order traversal. It skips subtrees that cannot contain keys within the requested interval, returning results in sorted order.

`VALIDATE` checks three properties:

1. **BST Ordering:** All keys satisfy the Binary Search Tree ordering rules.
2. **AVL Balance:** Every node has a balance factor between -1 and 1.
3. **Height Consistency:** Stored node heights match their actual subtree heights.

## ⚡ Complexity Analysis

For a tree containing `n` nodes:

| Operation | Time Complexity |
|---|---:|
| INSERT | O(log n) |
| DELETE | O(log n) |
| SEARCH | O(log n) |
| MIN / MAX | O(log n) |
| FLOOR / CEIL | O(log n) |
| RANGE | O(log n + k) |
| VALIDATE | O(n) |
| Tree Storage | O(n) |

`k` represents the number of results returned by a range query.

The AVL Tree guarantees logarithmic height, while validation requires linear time because it examines every node.

## 📊 Performance Benchmarking

The project compares a regular Binary Search Tree with an AVL Tree using `10^5` sorted and randomly ordered keys.

| Input | Data Structure | Height | Execution Time |
|---|---|---:|---:|
| Sorted | Regular BST | 100000 | 506.6155991999549 |
| Sorted | AVL Tree | 17 | 1.9940646999748424 |
| Random | Regular BST | 43 | 0.3879779999842867 |
| Random | AVL Tree | 20 | 2.1254372999537736 |

The benchmark evaluates tree height and execution time to demonstrate the effect of AVL balancing on performance.

## 🚀 Installation and Usage

**Requirements:** Python 3 and Git.

Clone the repository:

```bash
git clone https://github.com/amir06sx/AVL_Tree-database.git
cd AVL_Tree-database
```

Run the application:

```bash
python3 kelidban.py
```

Run the test suite:

```bash
python3 Test_kelidban.py
```

## ⚠️ Notes

- Keys must be consistently comparable to maintain BST ordering.
- Duplicate keys should update existing values rather than create duplicate nodes.
- `FLOOR` and `CEIL` return `None` when no valid result exists.
- Range boundaries are inclusive.
- Supported file formats and serializable values depend on the `SAVE` and `LOAD` implementation.
- Benchmark results depend on the execution environment.

## 📁 Project Structure

```text
AVL_Tree-database/
│
├── kelidban.py          # Main implementation
├── Test_kelidban.py     # Test suite
└── README.md            # Project documentation
```

**Course:** Data Structures and Algorithms  
**Project:** 4  
**Instructor:** Hamed Tabrizchi

---

*Built with Python and a passion for Data Structures and Algorithms.*
