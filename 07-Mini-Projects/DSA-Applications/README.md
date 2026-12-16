# DSA Applications

[← Back to Mini Projects](../README.md)

These projects apply a data structure or algorithm to a task that feels real. The point is not the user interface; it is choosing the right structure and explaining the trade-off.

## 1. Contact book with a hash map

**Goal:** Store contacts and look them up by name or phone number in near-constant time.

**Features**

- Add, search, update and delete contacts.
- Support lookup by name and by phone.
- Save to JSON and reload on start.
- Report the number of contacts and detect duplicate phone numbers.

**Data structure:** dictionary for the primary index; a second dictionary for the phone index.

**Discuss:** what happens when two contacts share a name, and why a list would be slower.

---

## 2. Task scheduler with a heap

**Goal:** Run tasks in priority order, with the ability to add tasks while the scheduler runs.

**Features**

- Each task has a name, priority and optional due time.
- `run_next()` returns and removes the highest-priority task.
- `peek()` shows the next task without removing it.
- Adding a task is O(log n).
- Print the schedule for a list of tasks.

**Data structure:** min-heap with negated priorities or a max-heap wrapper.

**Discuss:** why sorting once is not enough when tasks arrive dynamically.

---

## 3. Maze solver with BFS

**Goal:** Find the shortest path through a grid maze.

**Features**

- Read a maze from a text file where `#` is a wall, `.` is open, `S` is start and `E` is end.
- Validate that start and end exist.
- Find the shortest path with BFS and print the path.
- Report when no path exists.
- Optionally visualise the explored cells.

**Data structure:** queue and a parent map for path reconstruction.

**Discuss:** why BFS gives the shortest path in an unweighted grid but Dijkstra is needed when steps have different costs.

---

## 4. Autocomplete with a trie

**Goal:** Suggest words that start with a typed prefix.

**Features**

- Load a word list from a file.
- Insert words into a trie.
- Return up to k suggestions for a prefix, sorted alphabetically or by frequency.
- Handle an empty prefix and a prefix with no matches.

**Data structure:** trie with a frequency count per word.

**Discuss:** memory cost versus a simple sorted list with binary search.

---

## 5. Route finder with Dijkstra

**Goal:** Find the cheapest route between two stations in a small network.

**Features**

- Read stations and weighted connections from a file.
- Validate that both stations exist.
- Compute the shortest distance with Dijkstra.
- Reconstruct and print the route.
- Handle unreachable stations.
- Compare with BFS on the same network and explain the difference.

**Data structure:** adjacency list and a min-heap.

**Discuss:** why Dijkstra fails with negative weights, and what you would use instead.

---

## 6. Spelling checker with a hash set

**Goal:** Flag words that are not in a dictionary.

**Features**

- Load a dictionary file into a set.
- Check a text file and report unknown words with line numbers.
- Ignore case and punctuation.
- Suggest close matches using edit distance (stretch).

**Data structure:** set for O(1) average lookup; edit-distance DP for suggestions.

**Discuss:** the memory cost of the set and the time cost of the suggestions.
