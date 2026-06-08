# Hash Table with AVL Tree Chaining

## Overview

This project implements a Hash Table using AVL Trees for collision handling. Instead of storing collided elements in linked lists, each bucket maintains an AVL tree, ensuring balanced storage and efficient searching.

## Features

* Hash-based indexing for fast access.
* AVL tree insertion for collision resolution.
* Automatic balancing through AVL rotations.
* Efficient search, insertion, and deletion operations.

## Working

1. A hash function computes the bucket index:

   ```
   index = key % table_size
   ```
2. If the bucket is empty, the element is inserted directly.
3. If a collision occurs, the element is inserted into the AVL tree of that bucket.
4. AVL rotations maintain tree balance after insertions.

## Time Complexity

| Operation | Average Case | Worst Case |
| --------- | ------------ | ---------- |
| Search    | O(log α)     | O(log N)   |
| Insert    | O(log α)     | O(log N)   |
| Delete    | O(log α)     | O(log N)   |

Where:

* **N** = Total number of elements
* **α** = Load factor (N / table_size)

## Advantages

* Better worst-case performance than linked-list chaining.
* Balanced buckets prevent long collision chains.
* Efficient for datasets with frequent collisions.

## Technologies Used

* Python
* Hash Tables
* AVL Trees
* Tree Rotations (LL, LR, RL, RR)
