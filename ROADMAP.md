# Learning Roadmap

[← Back to README](README.md) · [Progress tracker](PROGRESS.md)

This roadmap is a guide, not a race. Each stage lists what to learn, what it depends on, and how I will know the stage is finished. Dates are deliberately left out; consistency matters more than speed.

## How to use this roadmap

1. Work through the stages in order, but revisit earlier stages whenever a gap appears.
2. Read the section README before starting its topics.
3. Finish a stage's milestone before moving on. The milestone is proof of understanding, not a certificate.
4. Update [PROGRESS.md](PROGRESS.md) after each topic.
5. Solve related problems in the [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here.

---

## Stage 0 — Setup and habits

**Goal:** A working environment and a repeatable study routine.

**Topics**

- Install Python 3 and verify it with `python3 --version`.
- Install an editor (VS Code or PyCharm) and learn basic shortcuts.
- Learn enough Git to commit and push notes.
- Create and activate a virtual environment.
- Agree on a weekly study rhythm.

**Milestone**

- [ ] Run a Python script from the terminal without help.
- [ ] Create a virtual environment, install one package and freeze it to `requirements.txt`.
- [ ] Make one meaningful commit with a clear message.

---

## Stage 1 — Python foundations

**Goal:** Read and write beginner Python confidently.

**Prerequisites:** Stage 0.

**Topics** — see [00-Python-Fundamentals](00-Python-Fundamentals/README.md)

- Introduction, variables and data types
- Operators and expressions
- Conditionals and loops
- Strings and collections
- Functions and modules
- Object-oriented programming
- File and exception handling

**Milestone**

- [ ] Build a small command-line program that reads input, validates it, stores data in a collection and writes a file.
- [ ] Explain the difference between a list, tuple, set and dictionary.
- [ ] Read a traceback and fix the error without searching for the exact message.

---

## Stage 2 — Advanced Python

**Goal:** Use Python features that make code cleaner and more efficient.

**Prerequisites:** Stage 1.

**Topics** — see [01-Python-Advanced](01-Python-Advanced/README.md)

- Iterators and generators
- Decorators and closures
- Lambda, `map`, `filter`
- Comprehensions
- Virtual environments and packaging basics
- Async programming

**Milestone**

- [ ] Write a generator that processes a file line by line without loading it fully.
- [ ] Write a decorator that logs how long a function takes.
- [ ] Explain when `async` helps and when it does not.

---

## Stage 3 — DSA fundamentals

**Goal:** Understand and implement the core data structures and analyse their costs.

**Prerequisites:** Stage 1. Stage 2 helps with cleaner implementations.

**Topics** — see [02-DSA-Fundamentals](02-DSA-Fundamentals/README.md)

- Complexity analysis
- Arrays and strings
- Linked lists
- Stacks and queues
- Hash tables
- Recursion
- Trees and binary search trees
- Heaps
- Graphs
- Advanced data structures (trie, union-find, segment tree)

**Milestone**

- [ ] Implement a linked list, stack, queue, hash map, BST, min-heap and graph from scratch.
- [ ] State the average and worst-case complexity of each operation.
- [ ] Choose the right structure for a new problem and justify the choice.

---

## Stage 4 — Problem-solving patterns

**Goal:** Recognise and apply reusable patterns instead of memorising solutions.

**Prerequisites:** Stage 3.

**Topics** — see [03-DSA-Problem-Solving-Patterns](03-DSA-Problem-Solving-Patterns/README.md)

- Two Pointers, Sliding Window, Fast and Slow Pointers
- Prefix Sum, Hashing, Binary Search
- Stack Patterns, Monotonic Stack, Intervals
- Recursion and Backtracking, Tree Traversal
- BFS and DFS, Heap and Top K
- Greedy, Dynamic Programming, Graph Algorithms

**Milestone**

- [ ] For each pattern, explain its recognition signals and complexity in my own words.
- [ ] Solve at least 3 problems per pattern in the LeetCode repository.
- [ ] Write a short note for every problem describing why the pattern applies.

---

## Stage 5 — Algorithms

**Goal:** Implement classical algorithms and compare their trade-offs.

**Prerequisites:** Stages 3 and 4.

**Topics** — see [04-Algorithms](04-Algorithms/README.md)

- Searching
- Sorting
- Divide and conquer
- Greedy algorithms
- Dynamic programming
- Graph algorithms

**Milestone**

- [ ] Implement merge sort, quicksort, binary search, Dijkstra and a DP solution from memory.
- [ ] Compare two solutions to the same problem using time and space complexity.
- [ ] Explain when a greedy choice is safe and when it is not.

---

## Stage 6 — Python for data science

**Goal:** Load, inspect, transform and visualise data with the standard Python stack.

**Prerequisites:** Stage 1. Can run in parallel with later stages.

**Topics** — see [05-Python-Libraries](05-Python-Libraries/README.md)

- NumPy
- Pandas
- Matplotlib
- Jupyter Notebook

**Milestone**

- [ ] Load a CSV file into Pandas, clean it, answer three questions with `groupby`, and plot the results.
- [ ] Explain the difference between a NumPy array and a Python list.

---

## Stage 7 — Practice and projects (ongoing)

**Goal:** Turn knowledge into working software.

**Prerequisites:** Stages 1–3; later projects need Stage 4.

**Topics** — see [06-Practice-Exercises](06-Practice-Exercises/README.md) and [07-Mini-Projects](07-Mini-Projects/README.md)

- Python exercises
- DSA exercises
- Two Python mini-projects
- Two DSA applications

**Milestone**

- [ ] Complete one project from each project category.
- [ ] Write a README for each project explaining the design and trade-offs.
- [ ] Review the repository and remove notes that are no longer accurate.

---

## Suggested weekly rhythm

| Activity | Suggested time |
|----------|----------------|
| Read a concept and take notes | 30–45 minutes |
| Implement the example without copying | 45–60 minutes |
| Solve 1–2 related problems | 60 minutes |
| Review previous notes | 20 minutes |

Adjust the rhythm to real life. A missed week is normal; a missed month means the plan needs to be smaller.
