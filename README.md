# Binary Tree Problems — The Complete Link List

A single, deduplicated index of **every binary-tree problem worth solving**, with direct links.

**181 LeetCode problems** (tagged `binary-tree`) · **161 GeeksforGeeks** · **16 HackerRank** · **28 InterviewBit** · **32 Codeforces** · **16 CSES** → **434 links**

| Platform | Count | Scope |
|---|---|---|
| LeetCode | 181 | Full `binary-tree` tag: 37 easy, 127 medium, 17 hard (50 premium) |
| GeeksforGeeks | 161 | Binary-tree practice problems from the Tree track |
| HackerRank | 16 | Data Structures → Trees domain |
| InterviewBit | 28 | Tree Data Structure track |
| Codeforces | 32 | Tree-tagged problems that teach binary-tree skills |
| CSES | 16 | Tree Algorithms section (advanced tree techniques) |

> ⭐ = appears in Blind 75 / NeetCode 150. `Premium` = LeetCode subscription needed to submit (the link still opens the statement).

---

## How to use this list

1. **Don't read it top to bottom.** Pick a pattern section, solve 3–5 problems in it, move on.
2. **Every section maps to one template.** Traversal, BFS-by-level, bottom-up height, top-down path state, in-order for BST, subtree summary. Learn the template once, reuse it 10 times.
3. **Re-solve, don't re-read.** A problem you solved two weeks ago and can't redo in 15 minutes is not learned.
4. **Start with the starred ones** if you're prepping for interviews on a deadline.

### The 20-problem shortlist (one weekend)

`94` `104` `226` `100` `101` `102` `543` `110` `112` `113` `257` `236` `105` `114` `98` `230` `235` `173` `297` `124`

If those are comfortable, add `199` `437` `987` `968` `337` `1372` `652` and you're at interview level.

---

## Pattern cheat sheet

| If the question says… | Reach for | Template |
|---|---|---|
| "level by level", "each level", "width", "right side" | BFS with a queue, loop `len(queue)` per level | `for _ in range(len(q)): node = q.popleft()` |
| "height", "depth", "diameter", "balanced", "subtree property" | Post-order DFS returning a value upward | `return 1 + max(l, r)` |
| "path from root", "sum along a path", "collect all paths" | Pre-order DFS carrying state down | `dfs(node, path + [node.val], cur + node.val)` |
| "max path sum", "path between any two nodes" | Post-order returning best *downward* gain, update global answer | `gain = node.val + max(0, l) + max(0, r)` |
| "sorted output", "kth smallest", "validate BST" | In-order traversal (iterative stack for O(1) amortised) | `stack + go left` |
| "lowest common ancestor" | Post-order: both sides non-null ⇒ current node is LCA | `if not node or node == p or node == q: return node` |
| "build from traversals" | Pre-order gives root, in-order splits left/right; hashmap for index lookup | `root = preorder[i]; mid = idx[root]` |
| "serialize / deserialize" | Pre-order with explicit null markers | `"1,2,#,#,3,#,#"` |
| "distance between nodes", "nodes at distance k" | Build parent map, BFS from target | `parent[node] = par` |
| "count / sum over every subtree" | Post-order returning a struct (sum, size, min, max, isBST…) | `return (sum, size, min, max)` |

### Complexity you should be able to state out loud

| Operation | Time | Space |
|---|---|---|
| Any full traversal (recursive or iterative) | O(n) | O(h) recursion/stack, O(n) worst case (skewed) |
| Level-order / BFS | O(n) | O(w) queue, w = max width (O(n/2) at the last level) |
| Morris traversal | O(n) | O(1) |
| BST search / insert / delete | O(h) — O(log n) balanced, O(n) skewed | O(h) |
| Building from pre+in order | O(n) with a hashmap, O(n log n) without | O(n) |

---

## LeetCode — by pattern

### 1. Traversal fundamentals

*Pre-, in-, post-order and level order — the three DFS orders plus BFS. Get these to muscle memory, both recursively and iteratively (and Morris for O(1) space).*

`6 problems` · 3 easy · 3 medium · 0 hard

| # | Problem | Difficulty |
|---|---|---|
| 94 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) ⭐ | Easy |
| 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | Easy |
| 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | Easy |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) ⭐ | Medium |
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium |
| 107 | [Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii/) | Medium |

### 2. BFS and level-order applications

*Anything that reasons a level at a time: views, widths, per-level aggregates, next pointers, infection spread.*

`26 problems` · 2 easy · 24 medium · 0 hard

| # | Problem | Difficulty |
|---|---|---|
| 637 | [Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | Easy |
| 993 | [Cousins in Binary Tree](https://leetcode.com/problems/cousins-in-binary-tree/) | Easy |
| 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | Medium |
| 117 | [Populating Next Right Pointers in Each Node II](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/) | Medium |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) ⭐ | Medium |
| 222 | [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) | Medium |
| 366 | [Find Leaves of Binary Tree](https://leetcode.com/problems/find-leaves-of-binary-tree/) | Medium · Premium |
| 513 | [Find Bottom Left Tree Value](https://leetcode.com/problems/find-bottom-left-tree-value/) | Medium |
| 515 | [Find Largest Value in Each Tree Row](https://leetcode.com/problems/find-largest-value-in-each-tree-row/) | Medium |
| 623 | [Add One Row to Tree](https://leetcode.com/problems/add-one-row-to-tree/) | Medium |
| 655 | [Print Binary Tree](https://leetcode.com/problems/print-binary-tree/) | Medium |
| 662 | [Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/) | Medium |
| 742 | [Closest Leaf in a Binary Tree](https://leetcode.com/problems/closest-leaf-in-a-binary-tree/) | Medium · Premium |
| 919 | [Complete Binary Tree Inserter](https://leetcode.com/problems/complete-binary-tree-inserter/) | Medium |
| 958 | [Check Completeness of a Binary Tree](https://leetcode.com/problems/check-completeness-of-a-binary-tree/) | Medium |
| 1161 | [Maximum Level Sum of a Binary Tree](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/) | Medium |
| 1302 | [Deepest Leaves Sum](https://leetcode.com/problems/deepest-leaves-sum/) | Medium |
| 1602 | [Find Nearest Right Node in Binary Tree](https://leetcode.com/problems/find-nearest-right-node-in-binary-tree/) | Medium · Premium |
| 1609 | [Even Odd Tree](https://leetcode.com/problems/even-odd-tree/) | Medium |
| 2385 | [Amount of Time for Binary Tree to Be Infected](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/) | Medium |
| 2415 | [Reverse Odd Levels of Binary Tree](https://leetcode.com/problems/reverse-odd-levels-of-binary-tree/) | Medium |
| 2471 | [Minimum Number of Operations to Sort a Binary Tree by Level](https://leetcode.com/problems/minimum-number-of-operations-to-sort-a-binary-tree-by-level/) | Medium |
| 2583 | [Kth Largest Sum in a Binary Tree](https://leetcode.com/problems/kth-largest-sum-in-a-binary-tree/) | Medium |
| 2641 | [Cousins in Binary Tree II](https://leetcode.com/problems/cousins-in-binary-tree-ii/) | Medium |
| 3157 | [Find the Level of Tree with Minimum Sum](https://leetcode.com/problems/find-the-level-of-tree-with-minimum-sum/) | Medium · Premium |
| 3902 | [Zigzag Level Sum of Binary Tree](https://leetcode.com/problems/zigzag-level-sum-of-binary-tree/) | Medium · Premium |

### 3. Views, boundary and vertical order

*Column/row bookkeeping with (row, col) offsets. Same BFS skeleton, different sorting of the result.*

`3 problems` · 0 easy · 2 medium · 1 hard

| # | Problem | Difficulty |
|---|---|---|
| 314 | [Binary Tree Vertical Order Traversal](https://leetcode.com/problems/binary-tree-vertical-order-traversal/) | Medium · Premium |
| 545 | [Boundary of Binary Tree](https://leetcode.com/problems/boundary-of-binary-tree/) | Medium · Premium |
| 987 | [Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/) | Hard |

### 4. Depth, height, diameter and balance

*Bottom-up height returns. The classic 'return height, update global answer' template covers diameter, tilt, zig-zag paths and post-removal heights.*

`9 problems` · 5 easy · 3 medium · 1 hard

| # | Problem | Difficulty |
|---|---|---|
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) ⭐ | Easy |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) ⭐ | Easy |
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) ⭐ | Easy |
| 563 | [Binary Tree Tilt](https://leetcode.com/problems/binary-tree-tilt/) | Easy |
| 865 | [Smallest Subtree with all the Deepest Nodes](https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/) | Medium |
| 1372 | [Longest ZigZag Path in a Binary Tree](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/) | Medium |
| 2773 | [Height of Special Binary Tree](https://leetcode.com/problems/height-of-special-binary-tree/) | Medium · Premium |
| 2458 | [Height of Binary Tree After Subtree Removal Queries](https://leetcode.com/problems/height-of-binary-tree-after-subtree-removal-queries/) | Hard |

### 5. Structure: compare, mirror, subtree and validation

*Structural recursion that returns booleans or pairs up subtrees. Includes the 'is this really a tree' checks.*

`21 problems` · 11 easy · 10 medium · 0 hard

| # | Problem | Difficulty |
|---|---|---|
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) ⭐ | Easy |
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) ⭐ | Easy |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) ⭐ | Easy |
| 617 | [Merge Two Binary Trees](https://leetcode.com/problems/merge-two-binary-trees/) | Easy |
| 671 | [Second Minimum Node In a Binary Tree](https://leetcode.com/problems/second-minimum-node-in-a-binary-tree/) | Easy |
| 872 | [Leaf-Similar Trees](https://leetcode.com/problems/leaf-similar-trees/) | Easy |
| 965 | [Univalued Binary Tree](https://leetcode.com/problems/univalued-binary-tree/) | Easy |
| 1379 | [Find a Corresponding Node of a Binary Tree in a Clone of That Tree](https://leetcode.com/problems/find-a-corresponding-node-of-a-binary-tree-in-a-clone-of-that-tree/) | Easy |
| 1469 | [Find All The Lonely Nodes](https://leetcode.com/problems/find-all-the-lonely-nodes/) | Easy · Premium |
| 2236 | [Root Equals Sum of Children](https://leetcode.com/problems/root-equals-sum-of-children/) | Easy |
| 250 | [Count Univalue Subtrees](https://leetcode.com/problems/count-univalue-subtrees/) | Medium · Premium |
| 814 | [Binary Tree Pruning](https://leetcode.com/problems/binary-tree-pruning/) | Medium |
| 951 | [Flip Equivalent Binary Trees](https://leetcode.com/problems/flip-equivalent-binary-trees/) | Medium |
| 971 | [Flip Binary Tree To Match Preorder Traversal](https://leetcode.com/problems/flip-binary-tree-to-match-preorder-traversal/) | Medium |
| 1110 | [Delete Nodes And Return Forest](https://leetcode.com/problems/delete-nodes-and-return-forest/) | Medium |
| 1261 | [Find Elements in a Contaminated Binary Tree](https://leetcode.com/problems/find-elements-in-a-contaminated-binary-tree/) | Medium |
| 1325 | [Delete Leaves With a Given Value](https://leetcode.com/problems/delete-leaves-with-a-given-value/) | Medium |
| 1361 | [Validate Binary Tree Nodes](https://leetcode.com/problems/validate-binary-tree-nodes/) | Medium |
| 1367 | [Linked List in Binary Tree](https://leetcode.com/problems/linked-list-in-binary-tree/) | Medium |
| 1660 | [Correct a Binary Tree](https://leetcode.com/problems/correct-a-binary-tree/) | Medium · Premium |

### 6. Paths, root-to-leaf sums and distances

*Top-down carrying state (prefix sums, strings, paths) versus bottom-up returning the best downward path. The 124 / 437 / 129 trio is the core.*

`25 problems` · 4 easy · 20 medium · 1 hard

| # | Problem | Difficulty |
|---|---|---|
| 112 | [Path Sum](https://leetcode.com/problems/path-sum/) ⭐ | Easy |
| 257 | [Binary Tree Paths](https://leetcode.com/problems/binary-tree-paths/) | Easy |
| 404 | [Sum of Left Leaves](https://leetcode.com/problems/sum-of-left-leaves/) | Easy |
| 1022 | [Sum of Root To Leaf Binary Numbers](https://leetcode.com/problems/sum-of-root-to-leaf-binary-numbers/) | Easy |
| 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) ⭐ | Medium |
| 129 | [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) ⭐ | Medium |
| 298 | [Binary Tree Longest Consecutive Sequence](https://leetcode.com/problems/binary-tree-longest-consecutive-sequence/) | Medium · Premium |
| 437 | [Path Sum III](https://leetcode.com/problems/path-sum-iii/) ⭐ | Medium |
| 549 | [Binary Tree Longest Consecutive Sequence II](https://leetcode.com/problems/binary-tree-longest-consecutive-sequence-ii/) | Medium · Premium |
| 666 | [Path Sum IV](https://leetcode.com/problems/path-sum-iv/) | Medium · Premium |
| 687 | [Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path/) | Medium |
| 863 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Medium |
| 988 | [Smallest String Starting From Leaf](https://leetcode.com/problems/smallest-string-starting-from-leaf/) | Medium |
| 1026 | [Maximum Difference Between Node and Ancestor](https://leetcode.com/problems/maximum-difference-between-node-and-ancestor/) | Medium |
| 1080 | [Insufficient Nodes in Root to Leaf Paths](https://leetcode.com/problems/insufficient-nodes-in-root-to-leaf-paths/) | Medium |
| 1315 | [Sum of Nodes with Even-Valued Grandparent](https://leetcode.com/problems/sum-of-nodes-with-even-valued-grandparent/) | Medium |
| 1430 | [Check If a String Is a Valid Sequence from Root to Leaves Path in a Binary Tree](https://leetcode.com/problems/check-if-a-string-is-a-valid-sequence-from-root-to-leaves-path-in-a-binary-tree/) | Medium · Premium |
| 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium |
| 1457 | [Pseudo-Palindromic Paths in a Binary Tree](https://leetcode.com/problems/pseudo-palindromic-paths-in-a-binary-tree/) | Medium |
| 1530 | [Number of Good Leaf Nodes Pairs](https://leetcode.com/problems/number-of-good-leaf-nodes-pairs/) | Medium |
| 1740 | [Find Distance in a Binary Tree](https://leetcode.com/problems/find-distance-in-a-binary-tree/) | Medium · Premium |
| 2096 | [Step-By-Step Directions From a Binary Tree Node to Another](https://leetcode.com/problems/step-by-step-directions-from-a-binary-tree-node-to-another/) | Medium |
| 2673 | [Make Costs of Paths Equal in a Binary Tree](https://leetcode.com/problems/make-costs-of-paths-equal-in-a-binary-tree/) | Medium |
| 3879 | [Maximum Distinct Path Sum in a Binary Tree](https://leetcode.com/problems/maximum-distinct-path-sum-in-a-binary-tree/) | Medium · Premium |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) ⭐ | Hard |

### 7. Binary search trees

*In-order = sorted is the whole trick. Then insert/delete/validate/search/kth, and the BST-to-sorted-structure conversions.*

`37 problems` · 9 easy · 24 medium · 4 hard

| # | Problem | Difficulty |
|---|---|---|
| 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy |
| 270 | [Closest Binary Search Tree Value](https://leetcode.com/problems/closest-binary-search-tree-value/) | Easy · Premium |
| 501 | [Find Mode in Binary Search Tree](https://leetcode.com/problems/find-mode-in-binary-search-tree/) | Easy |
| 530 | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/) | Easy |
| 653 | [Two Sum IV - Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/) | Easy |
| 700 | [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy |
| 783 | [Minimum Distance Between BST Nodes](https://leetcode.com/problems/minimum-distance-between-bst-nodes/) | Easy |
| 897 | [Increasing Order Search Tree](https://leetcode.com/problems/increasing-order-search-tree/) | Easy |
| 938 | [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) | Easy |
| 95 | [Unique Binary Search Trees II](https://leetcode.com/problems/unique-binary-search-trees-ii/) | Medium |
| 96 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | Medium |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) ⭐ | Medium |
| 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Medium |
| 109 | [Convert Sorted List to Binary Search Tree](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/) | Medium |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) ⭐ | Medium |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) ⭐ | Medium |
| 255 | [Verify Preorder Sequence in Binary Search Tree](https://leetcode.com/problems/verify-preorder-sequence-in-binary-search-tree/) | Medium · Premium |
| 285 | [Inorder Successor in BST](https://leetcode.com/problems/inorder-successor-in-bst/) | Medium · Premium |
| 333 | [Largest BST Subtree](https://leetcode.com/problems/largest-bst-subtree/) | Medium · Premium |
| 450 | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium |
| 510 | [Inorder Successor in BST II](https://leetcode.com/problems/inorder-successor-in-bst-ii/) | Medium · Premium |
| 538 | [Convert BST to Greater Tree](https://leetcode.com/problems/convert-bst-to-greater-tree/) | Medium |
| 669 | [Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/) | Medium |
| 701 | [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) ⭐ | Medium |
| 776 | [Split BST](https://leetcode.com/problems/split-bst/) | Medium · Premium |
| 1008 | [Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/) | Medium |
| 1038 | [Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | Medium |
| 1214 | [Two Sum BSTs](https://leetcode.com/problems/two-sum-bsts/) | Medium · Premium |
| 1305 | [All Elements in Two Binary Search Trees](https://leetcode.com/problems/all-elements-in-two-binary-search-trees/) | Medium |
| 1382 | [Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree/) | Medium |
| 1902 | [Depth of BST Given Insertion Order](https://leetcode.com/problems/depth-of-bst-given-insertion-order/) | Medium · Premium |
| 2476 | [Closest Nodes Queries in a Binary Search Tree](https://leetcode.com/problems/closest-nodes-queries-in-a-binary-search-tree/) | Medium |
| 3831 | [Median of a Binary Search Tree Level](https://leetcode.com/problems/median-of-a-binary-search-tree-level/) | Medium · Premium |
| 272 | [Closest Binary Search Tree Value II](https://leetcode.com/problems/closest-binary-search-tree-value-ii/) | Hard · Premium |
| 1373 | [Maximum Sum BST in Binary Tree](https://leetcode.com/problems/maximum-sum-bst-in-binary-tree/) | Hard |
| 1569 | [Number of Ways to Reorder Array to Get Same BST](https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/) | Hard |
| 1932 | [Merge BSTs to Create Single BST](https://leetcode.com/problems/merge-bsts-to-create-single-bst/) | Hard |

### 8. Lowest common ancestor and ancestors

*The post-order LCA template, plus parent-pointer variants and ancestor-difference questions.*

`7 problems` · 0 easy · 6 medium · 1 hard

| # | Problem | Difficulty |
|---|---|---|
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) ⭐ | Medium |
| 1123 | [Lowest Common Ancestor of Deepest Leaves](https://leetcode.com/problems/lowest-common-ancestor-of-deepest-leaves/) | Medium |
| 1145 | [Binary Tree Coloring Game](https://leetcode.com/problems/binary-tree-coloring-game/) | Medium |
| 1644 | [Lowest Common Ancestor of a Binary Tree II](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-ii/) | Medium · Premium |
| 1650 | [Lowest Common Ancestor of a Binary Tree III](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-iii/) | Medium · Premium |
| 1676 | [Lowest Common Ancestor of a Binary Tree IV](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-iv/) | Medium · Premium |
| 2509 | [Cycle Length Queries in a Tree](https://leetcode.com/problems/cycle-length-queries-in-a-tree/) | Hard |

### 9. Construction, conversion and serialization

*Rebuild from traversals, flatten, convert to linked lists, and the encode/decode pair (297 / 449). Preorder + null markers is the canonical answer.*

`22 problems` · 0 easy · 18 medium · 4 hard

| # | Problem | Difficulty |
|---|---|---|
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) ⭐ | Medium |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | Medium |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) ⭐ | Medium |
| 156 | [Binary Tree Upside Down](https://leetcode.com/problems/binary-tree-upside-down/) | Medium · Premium |
| 331 | [Verify Preorder Serialization of a Binary Tree](https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree/) | Medium |
| 426 | [Convert Binary Search Tree to Sorted Doubly Linked List](https://leetcode.com/problems/convert-binary-search-tree-to-sorted-doubly-linked-list/) | Medium · Premium |
| 449 | [Serialize and Deserialize BST](https://leetcode.com/problems/serialize-and-deserialize-bst/) | Medium |
| 536 | [Construct Binary Tree from String](https://leetcode.com/problems/construct-binary-tree-from-string/) | Medium · Premium |
| 606 | [Construct String from Binary Tree](https://leetcode.com/problems/construct-string-from-binary-tree/) | Medium |
| 654 | [Maximum Binary Tree](https://leetcode.com/problems/maximum-binary-tree/) | Medium |
| 889 | [Construct Binary Tree from Preorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/) | Medium |
| 998 | [Maximum Binary Tree II](https://leetcode.com/problems/maximum-binary-tree-ii/) | Medium |
| 1485 | [Clone Binary Tree With Random Pointer](https://leetcode.com/problems/clone-binary-tree-with-random-pointer/) | Medium · Premium |
| 1612 | [Check If Two Expression Trees are Equivalent](https://leetcode.com/problems/check-if-two-expression-trees-are-equivalent/) | Medium · Premium |
| 1628 | [Design an Expression Tree With Evaluate Function](https://leetcode.com/problems/design-an-expression-tree-with-evaluate-function/) | Medium · Premium |
| 1666 | [Change the Root of a Binary Tree](https://leetcode.com/problems/change-the-root-of-a-binary-tree/) | Medium · Premium |
| 2196 | [Create Binary Tree From Descriptions](https://leetcode.com/problems/create-binary-tree-from-descriptions/) | Medium |
| 2764 | [Is Array a Preorder of Some ‌Binary Tree](https://leetcode.com/problems/is-array-a-preorder-of-some-binary-tree/) | Medium · Premium |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) ⭐ | Hard |
| 431 | [Encode N-ary Tree to Binary Tree](https://leetcode.com/problems/encode-n-ary-tree-to-binary-tree/) | Hard · Premium |
| 1028 | [Recover a Tree From Preorder Traversal](https://leetcode.com/problems/recover-a-tree-from-preorder-traversal/) | Hard |
| 1597 | [Build Binary Expression Tree From Infix Expression](https://leetcode.com/problems/build-binary-expression-tree-from-infix-expression/) | Hard · Premium |

### 10. Tree DP, subtree aggregation and counting

*Each node returns a summary of its subtree (sum, size, min/max, count). Where 'return a struct' replaces 'return an int'.*

`19 problems` · 2 easy · 14 medium · 3 hard

| # | Problem | Difficulty |
|---|---|---|
| 2331 | [Evaluate Boolean Binary Tree](https://leetcode.com/problems/evaluate-boolean-binary-tree/) | Easy |
| 2689 | [Extract Kth Character From The Rope Tree](https://leetcode.com/problems/extract-kth-character-from-the-rope-tree/) | Easy · Premium |
| 337 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium |
| 508 | [Most Frequent Subtree Sum](https://leetcode.com/problems/most-frequent-subtree-sum/) | Medium |
| 652 | [Find Duplicate Subtrees](https://leetcode.com/problems/find-duplicate-subtrees/) | Medium |
| 663 | [Equal Tree Partition](https://leetcode.com/problems/equal-tree-partition/) | Medium · Premium |
| 894 | [All Possible Full Binary Trees](https://leetcode.com/problems/all-possible-full-binary-trees/) | Medium |
| 979 | [Distribute Coins in Binary Tree](https://leetcode.com/problems/distribute-coins-in-binary-tree/) | Medium |
| 1120 | [Maximum Average Subtree](https://leetcode.com/problems/maximum-average-subtree/) | Medium · Premium |
| 1339 | [Maximum Product of Splitted Binary Tree](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree/) | Medium |
| 1973 | [Count Nodes Equal to Sum of Descendants](https://leetcode.com/problems/count-nodes-equal-to-sum-of-descendants/) | Medium · Premium |
| 2049 | [Count Nodes With the Highest Score](https://leetcode.com/problems/count-nodes-with-the-highest-score/) | Medium |
| 2265 | [Count Nodes Equal to Average of Subtree](https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/) | Medium |
| 2445 | [Number of Nodes With Value One](https://leetcode.com/problems/number-of-nodes-with-value-one/) | Medium · Premium |
| 3319 | [K-th Largest Perfect Subtree Size in Binary Tree](https://leetcode.com/problems/k-th-largest-perfect-subtree-size-in-binary-tree/) | Medium |
| 3997 | [Count Dominant Nodes in a Binary Tree](https://leetcode.com/problems/count-dominant-nodes-in-a-binary-tree/) | Medium |
| 968 | [Binary Tree Cameras](https://leetcode.com/problems/binary-tree-cameras/) | Hard |
| 2313 | [Minimum Flips in Binary Tree to Get Result](https://leetcode.com/problems/minimum-flips-in-binary-tree-to-get-result/) | Hard · Premium |
| 2792 | [Count Nodes That Are Great Enough](https://leetcode.com/problems/count-nodes-that-are-great-enough/) | Hard · Premium |

### 11. Design: iterators, inserters and streams

*Stateful tree objects. Usually a stack holding the in-order frontier.*

`3 problems` · 1 easy · 2 medium · 0 hard

| # | Problem | Difficulty |
|---|---|---|
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) ⭐ | Medium |
| 1586 | [Binary Search Tree Iterator II](https://leetcode.com/problems/binary-search-tree-iterator-ii/) | Medium · Premium |

### 12. Assorted / advanced

*Odds and ends that carry the binary-tree tag but lean on math, numbering or segment trees.*

`3 problems` · 0 easy · 1 medium · 2 hard

| # | Problem | Difficulty |
|---|---|---|
| 1104 | [Path In Zigzag Labelled Binary Tree](https://leetcode.com/problems/path-in-zigzag-labelled-binary-tree/) | Medium |
| 2005 | [Subtree Removal Game with Fibonacci Tree](https://leetcode.com/problems/subtree-removal-game-with-fibonacci-tree/) | Hard · Premium |
| 3526 | [Range XOR Queries with Subarray Reversals](https://leetcode.com/problems/range-xor-queries-with-subarray-reversals/) | Hard · Premium |

---

## LeetCode — full index (A→Z)

All 181 problems carrying the `binary-tree` tag, alphabetical. Use this as the checklist.

| # | Problem | Difficulty | Tags |
|---|---|---|---|
| 623 | [Add One Row to Tree](https://leetcode.com/problems/add-one-row-to-tree/) | Medium |  |
| 1305 | [All Elements in Two Binary Search Trees](https://leetcode.com/problems/all-elements-in-two-binary-search-trees/) | Medium | BST |
| 863 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Medium |  |
| 894 | [All Possible Full Binary Trees](https://leetcode.com/problems/all-possible-full-binary-trees/) | Medium |  |
| 2385 | [Amount of Time for Binary Tree to Be Infected](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/) | Medium |  |
| 637 | [Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | Easy |  |
| 1382 | [Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree/) | Medium | BST |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy |  |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium | BST |
| 1586 | [Binary Search Tree Iterator II](https://leetcode.com/problems/binary-search-tree-iterator-ii/) | Medium | BST, Premium |
| 1038 | [Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | Medium | BST |
| 968 | [Binary Tree Cameras](https://leetcode.com/problems/binary-tree-cameras/) | Hard |  |
| 1145 | [Binary Tree Coloring Game](https://leetcode.com/problems/binary-tree-coloring-game/) | Medium |  |
| 94 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | Easy |  |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium |  |
| 107 | [Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii/) | Medium |  |
| 298 | [Binary Tree Longest Consecutive Sequence](https://leetcode.com/problems/binary-tree-longest-consecutive-sequence/) | Medium | Premium |
| 549 | [Binary Tree Longest Consecutive Sequence II](https://leetcode.com/problems/binary-tree-longest-consecutive-sequence-ii/) | Medium | Premium |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard |  |
| 257 | [Binary Tree Paths](https://leetcode.com/problems/binary-tree-paths/) | Easy |  |
| 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | Easy |  |
| 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | Easy |  |
| 814 | [Binary Tree Pruning](https://leetcode.com/problems/binary-tree-pruning/) | Medium |  |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium |  |
| 563 | [Binary Tree Tilt](https://leetcode.com/problems/binary-tree-tilt/) | Easy |  |
| 156 | [Binary Tree Upside Down](https://leetcode.com/problems/binary-tree-upside-down/) | Medium | Premium |
| 314 | [Binary Tree Vertical Order Traversal](https://leetcode.com/problems/binary-tree-vertical-order-traversal/) | Medium | Premium |
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium |  |
| 545 | [Boundary of Binary Tree](https://leetcode.com/problems/boundary-of-binary-tree/) | Medium | Premium |
| 1597 | [Build Binary Expression Tree From Infix Expression](https://leetcode.com/problems/build-binary-expression-tree-from-infix-expression/) | Hard | Premium |
| 1666 | [Change the Root of a Binary Tree](https://leetcode.com/problems/change-the-root-of-a-binary-tree/) | Medium | Premium |
| 958 | [Check Completeness of a Binary Tree](https://leetcode.com/problems/check-completeness-of-a-binary-tree/) | Medium |  |
| 1430 | [Check If a String Is a Valid Sequence from Root to Leaves Path in a Binary Tree](https://leetcode.com/problems/check-if-a-string-is-a-valid-sequence-from-root-to-leaves-path-in-a-binary-tree/) | Medium | Premium |
| 1612 | [Check If Two Expression Trees are Equivalent](https://leetcode.com/problems/check-if-two-expression-trees-are-equivalent/) | Medium | Premium |
| 1485 | [Clone Binary Tree With Random Pointer](https://leetcode.com/problems/clone-binary-tree-with-random-pointer/) | Medium | Premium |
| 270 | [Closest Binary Search Tree Value](https://leetcode.com/problems/closest-binary-search-tree-value/) | Easy | BST, Premium |
| 272 | [Closest Binary Search Tree Value II](https://leetcode.com/problems/closest-binary-search-tree-value-ii/) | Hard | BST, Premium |
| 742 | [Closest Leaf in a Binary Tree](https://leetcode.com/problems/closest-leaf-in-a-binary-tree/) | Medium | Premium |
| 2476 | [Closest Nodes Queries in a Binary Search Tree](https://leetcode.com/problems/closest-nodes-queries-in-a-binary-search-tree/) | Medium | BST |
| 919 | [Complete Binary Tree Inserter](https://leetcode.com/problems/complete-binary-tree-inserter/) | Medium |  |
| 1008 | [Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/) | Medium | BST |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | Medium |  |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium |  |
| 889 | [Construct Binary Tree from Preorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/) | Medium |  |
| 536 | [Construct Binary Tree from String](https://leetcode.com/problems/construct-binary-tree-from-string/) | Medium | Premium |
| 606 | [Construct String from Binary Tree](https://leetcode.com/problems/construct-string-from-binary-tree/) | Medium |  |
| 426 | [Convert Binary Search Tree to Sorted Doubly Linked List](https://leetcode.com/problems/convert-binary-search-tree-to-sorted-doubly-linked-list/) | Medium | BST, Premium |
| 538 | [Convert BST to Greater Tree](https://leetcode.com/problems/convert-bst-to-greater-tree/) | Medium | BST |
| 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy | BST |
| 109 | [Convert Sorted List to Binary Search Tree](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/) | Medium | BST |
| 1660 | [Correct a Binary Tree](https://leetcode.com/problems/correct-a-binary-tree/) | Medium | Premium |
| 222 | [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) | Medium |  |
| 3997 | [Count Dominant Nodes in a Binary Tree](https://leetcode.com/problems/count-dominant-nodes-in-a-binary-tree/) | Medium |  |
| 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium |  |
| 2265 | [Count Nodes Equal to Average of Subtree](https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/) | Medium |  |
| 1973 | [Count Nodes Equal to Sum of Descendants](https://leetcode.com/problems/count-nodes-equal-to-sum-of-descendants/) | Medium | Premium |
| 2792 | [Count Nodes That Are Great Enough](https://leetcode.com/problems/count-nodes-that-are-great-enough/) | Hard | Premium |
| 2049 | [Count Nodes With the Highest Score](https://leetcode.com/problems/count-nodes-with-the-highest-score/) | Medium |  |
| 250 | [Count Univalue Subtrees](https://leetcode.com/problems/count-univalue-subtrees/) | Medium | Premium |
| 993 | [Cousins in Binary Tree](https://leetcode.com/problems/cousins-in-binary-tree/) | Easy |  |
| 2641 | [Cousins in Binary Tree II](https://leetcode.com/problems/cousins-in-binary-tree-ii/) | Medium |  |
| 2196 | [Create Binary Tree From Descriptions](https://leetcode.com/problems/create-binary-tree-from-descriptions/) | Medium |  |
| 2509 | [Cycle Length Queries in a Tree](https://leetcode.com/problems/cycle-length-queries-in-a-tree/) | Hard |  |
| 1302 | [Deepest Leaves Sum](https://leetcode.com/problems/deepest-leaves-sum/) | Medium |  |
| 1325 | [Delete Leaves With a Given Value](https://leetcode.com/problems/delete-leaves-with-a-given-value/) | Medium |  |
| 450 | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium | BST |
| 1110 | [Delete Nodes And Return Forest](https://leetcode.com/problems/delete-nodes-and-return-forest/) | Medium |  |
| 1902 | [Depth of BST Given Insertion Order](https://leetcode.com/problems/depth-of-bst-given-insertion-order/) | Medium | BST, Premium |
| 1628 | [Design an Expression Tree With Evaluate Function](https://leetcode.com/problems/design-an-expression-tree-with-evaluate-function/) | Medium | Premium |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy |  |
| 979 | [Distribute Coins in Binary Tree](https://leetcode.com/problems/distribute-coins-in-binary-tree/) | Medium |  |
| 431 | [Encode N-ary Tree to Binary Tree](https://leetcode.com/problems/encode-n-ary-tree-to-binary-tree/) | Hard | Premium |
| 663 | [Equal Tree Partition](https://leetcode.com/problems/equal-tree-partition/) | Medium | Premium |
| 2331 | [Evaluate Boolean Binary Tree](https://leetcode.com/problems/evaluate-boolean-binary-tree/) | Easy |  |
| 1609 | [Even Odd Tree](https://leetcode.com/problems/even-odd-tree/) | Medium |  |
| 2689 | [Extract Kth Character From The Rope Tree](https://leetcode.com/problems/extract-kth-character-from-the-rope-tree/) | Easy | Premium |
| 1379 | [Find a Corresponding Node of a Binary Tree in a Clone of That Tree](https://leetcode.com/problems/find-a-corresponding-node-of-a-binary-tree-in-a-clone-of-that-tree/) | Easy |  |
| 1469 | [Find All The Lonely Nodes](https://leetcode.com/problems/find-all-the-lonely-nodes/) | Easy | Premium |
| 513 | [Find Bottom Left Tree Value](https://leetcode.com/problems/find-bottom-left-tree-value/) | Medium |  |
| 1740 | [Find Distance in a Binary Tree](https://leetcode.com/problems/find-distance-in-a-binary-tree/) | Medium | Premium |
| 652 | [Find Duplicate Subtrees](https://leetcode.com/problems/find-duplicate-subtrees/) | Medium |  |
| 1261 | [Find Elements in a Contaminated Binary Tree](https://leetcode.com/problems/find-elements-in-a-contaminated-binary-tree/) | Medium |  |
| 515 | [Find Largest Value in Each Tree Row](https://leetcode.com/problems/find-largest-value-in-each-tree-row/) | Medium |  |
| 366 | [Find Leaves of Binary Tree](https://leetcode.com/problems/find-leaves-of-binary-tree/) | Medium | Premium |
| 501 | [Find Mode in Binary Search Tree](https://leetcode.com/problems/find-mode-in-binary-search-tree/) | Easy | BST |
| 1602 | [Find Nearest Right Node in Binary Tree](https://leetcode.com/problems/find-nearest-right-node-in-binary-tree/) | Medium | Premium |
| 3157 | [Find the Level of Tree with Minimum Sum](https://leetcode.com/problems/find-the-level-of-tree-with-minimum-sum/) | Medium | Premium |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | Medium |  |
| 971 | [Flip Binary Tree To Match Preorder Traversal](https://leetcode.com/problems/flip-binary-tree-to-match-preorder-traversal/) | Medium |  |
| 951 | [Flip Equivalent Binary Trees](https://leetcode.com/problems/flip-equivalent-binary-trees/) | Medium |  |
| 2458 | [Height of Binary Tree After Subtree Removal Queries](https://leetcode.com/problems/height-of-binary-tree-after-subtree-removal-queries/) | Hard |  |
| 2773 | [Height of Special Binary Tree](https://leetcode.com/problems/height-of-special-binary-tree/) | Medium | Premium |
| 337 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium |  |
| 897 | [Increasing Order Search Tree](https://leetcode.com/problems/increasing-order-search-tree/) | Easy | BST |
| 285 | [Inorder Successor in BST](https://leetcode.com/problems/inorder-successor-in-bst/) | Medium | BST, Premium |
| 510 | [Inorder Successor in BST II](https://leetcode.com/problems/inorder-successor-in-bst-ii/) | Medium | BST, Premium |
| 701 | [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | Medium | BST |
| 1080 | [Insufficient Nodes in Root to Leaf Paths](https://leetcode.com/problems/insufficient-nodes-in-root-to-leaf-paths/) | Medium |  |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy |  |
| 2764 | [Is Array a Preorder of Some ‌Binary Tree](https://leetcode.com/problems/is-array-a-preorder-of-some-binary-tree/) | Medium | Premium |
| 3319 | [K-th Largest Perfect Subtree Size in Binary Tree](https://leetcode.com/problems/k-th-largest-perfect-subtree-size-in-binary-tree/) | Medium |  |
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy | BST |
| 2583 | [Kth Largest Sum in a Binary Tree](https://leetcode.com/problems/kth-largest-sum-in-a-binary-tree/) | Medium |  |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | BST |
| 333 | [Largest BST Subtree](https://leetcode.com/problems/largest-bst-subtree/) | Medium | BST, Premium |
| 872 | [Leaf-Similar Trees](https://leetcode.com/problems/leaf-similar-trees/) | Easy |  |
| 1367 | [Linked List in Binary Tree](https://leetcode.com/problems/linked-list-in-binary-tree/) | Medium |  |
| 687 | [Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path/) | Medium |  |
| 1372 | [Longest ZigZag Path in a Binary Tree](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/) | Medium |  |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | BST |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium |  |
| 1644 | [Lowest Common Ancestor of a Binary Tree II](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-ii/) | Medium | Premium |
| 1650 | [Lowest Common Ancestor of a Binary Tree III](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-iii/) | Medium | Premium |
| 1676 | [Lowest Common Ancestor of a Binary Tree IV](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-iv/) | Medium | Premium |
| 1123 | [Lowest Common Ancestor of Deepest Leaves](https://leetcode.com/problems/lowest-common-ancestor-of-deepest-leaves/) | Medium |  |
| 2673 | [Make Costs of Paths Equal in a Binary Tree](https://leetcode.com/problems/make-costs-of-paths-equal-in-a-binary-tree/) | Medium |  |
| 1120 | [Maximum Average Subtree](https://leetcode.com/problems/maximum-average-subtree/) | Medium | Premium |
| 654 | [Maximum Binary Tree](https://leetcode.com/problems/maximum-binary-tree/) | Medium |  |
| 998 | [Maximum Binary Tree II](https://leetcode.com/problems/maximum-binary-tree-ii/) | Medium |  |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy |  |
| 1026 | [Maximum Difference Between Node and Ancestor](https://leetcode.com/problems/maximum-difference-between-node-and-ancestor/) | Medium |  |
| 3879 | [Maximum Distinct Path Sum in a Binary Tree](https://leetcode.com/problems/maximum-distinct-path-sum-in-a-binary-tree/) | Medium | Premium |
| 1161 | [Maximum Level Sum of a Binary Tree](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/) | Medium |  |
| 1339 | [Maximum Product of Splitted Binary Tree](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree/) | Medium |  |
| 1373 | [Maximum Sum BST in Binary Tree](https://leetcode.com/problems/maximum-sum-bst-in-binary-tree/) | Hard | BST |
| 662 | [Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/) | Medium |  |
| 3831 | [Median of a Binary Search Tree Level](https://leetcode.com/problems/median-of-a-binary-search-tree-level/) | Medium | BST, Premium |
| 1932 | [Merge BSTs to Create Single BST](https://leetcode.com/problems/merge-bsts-to-create-single-bst/) | Hard | BST |
| 617 | [Merge Two Binary Trees](https://leetcode.com/problems/merge-two-binary-trees/) | Easy |  |
| 530 | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/) | Easy | BST |
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy |  |
| 783 | [Minimum Distance Between BST Nodes](https://leetcode.com/problems/minimum-distance-between-bst-nodes/) | Easy | BST |
| 2313 | [Minimum Flips in Binary Tree to Get Result](https://leetcode.com/problems/minimum-flips-in-binary-tree-to-get-result/) | Hard | Premium |
| 2471 | [Minimum Number of Operations to Sort a Binary Tree by Level](https://leetcode.com/problems/minimum-number-of-operations-to-sort-a-binary-tree-by-level/) | Medium |  |
| 508 | [Most Frequent Subtree Sum](https://leetcode.com/problems/most-frequent-subtree-sum/) | Medium |  |
| 1530 | [Number of Good Leaf Nodes Pairs](https://leetcode.com/problems/number-of-good-leaf-nodes-pairs/) | Medium |  |
| 2445 | [Number of Nodes With Value One](https://leetcode.com/problems/number-of-nodes-with-value-one/) | Medium | Premium |
| 1569 | [Number of Ways to Reorder Array to Get Same BST](https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/) | Hard | BST |
| 1104 | [Path In Zigzag Labelled Binary Tree](https://leetcode.com/problems/path-in-zigzag-labelled-binary-tree/) | Medium |  |
| 112 | [Path Sum](https://leetcode.com/problems/path-sum/) | Easy |  |
| 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) | Medium |  |
| 437 | [Path Sum III](https://leetcode.com/problems/path-sum-iii/) | Medium |  |
| 666 | [Path Sum IV](https://leetcode.com/problems/path-sum-iv/) | Medium | Premium |
| 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | Medium |  |
| 117 | [Populating Next Right Pointers in Each Node II](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/) | Medium |  |
| 655 | [Print Binary Tree](https://leetcode.com/problems/print-binary-tree/) | Medium |  |
| 1457 | [Pseudo-Palindromic Paths in a Binary Tree](https://leetcode.com/problems/pseudo-palindromic-paths-in-a-binary-tree/) | Medium |  |
| 938 | [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) | Easy | BST |
| 3526 | [Range XOR Queries with Subarray Reversals](https://leetcode.com/problems/range-xor-queries-with-subarray-reversals/) | Hard | BST, Premium |
| 1028 | [Recover a Tree From Preorder Traversal](https://leetcode.com/problems/recover-a-tree-from-preorder-traversal/) | Hard |  |
| 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Medium | BST |
| 2415 | [Reverse Odd Levels of Binary Tree](https://leetcode.com/problems/reverse-odd-levels-of-binary-tree/) | Medium |  |
| 2236 | [Root Equals Sum of Children](https://leetcode.com/problems/root-equals-sum-of-children/) | Easy |  |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy |  |
| 700 | [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy | BST |
| 671 | [Second Minimum Node In a Binary Tree](https://leetcode.com/problems/second-minimum-node-in-a-binary-tree/) | Easy |  |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard |  |
| 449 | [Serialize and Deserialize BST](https://leetcode.com/problems/serialize-and-deserialize-bst/) | Medium | BST |
| 988 | [Smallest String Starting From Leaf](https://leetcode.com/problems/smallest-string-starting-from-leaf/) | Medium |  |
| 865 | [Smallest Subtree with all the Deepest Nodes](https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/) | Medium |  |
| 776 | [Split BST](https://leetcode.com/problems/split-bst/) | Medium | BST, Premium |
| 2096 | [Step-By-Step Directions From a Binary Tree Node to Another](https://leetcode.com/problems/step-by-step-directions-from-a-binary-tree-node-to-another/) | Medium |  |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Easy |  |
| 2005 | [Subtree Removal Game with Fibonacci Tree](https://leetcode.com/problems/subtree-removal-game-with-fibonacci-tree/) | Hard | Premium |
| 404 | [Sum of Left Leaves](https://leetcode.com/problems/sum-of-left-leaves/) | Easy |  |
| 1315 | [Sum of Nodes with Even-Valued Grandparent](https://leetcode.com/problems/sum-of-nodes-with-even-valued-grandparent/) | Medium |  |
| 1022 | [Sum of Root To Leaf Binary Numbers](https://leetcode.com/problems/sum-of-root-to-leaf-binary-numbers/) | Easy |  |
| 129 | [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) | Medium |  |
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy |  |
| 669 | [Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/) | Medium | BST |
| 1214 | [Two Sum BSTs](https://leetcode.com/problems/two-sum-bsts/) | Medium | BST, Premium |
| 653 | [Two Sum IV - Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/) | Easy | BST |
| 96 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | Medium | BST |
| 95 | [Unique Binary Search Trees II](https://leetcode.com/problems/unique-binary-search-trees-ii/) | Medium | BST |
| 965 | [Univalued Binary Tree](https://leetcode.com/problems/univalued-binary-tree/) | Easy |  |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | BST |
| 1361 | [Validate Binary Tree Nodes](https://leetcode.com/problems/validate-binary-tree-nodes/) | Medium |  |
| 255 | [Verify Preorder Sequence in Binary Search Tree](https://leetcode.com/problems/verify-preorder-sequence-in-binary-search-tree/) | Medium | BST, Premium |
| 331 | [Verify Preorder Serialization of a Binary Tree](https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree/) | Medium |  |
| 987 | [Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/) | Hard |  |
| 3902 | [Zigzag Level Sum of Binary Tree](https://leetcode.com/problems/zigzag-level-sum-of-binary-tree/) | Medium | Premium |

---

## GeeksforGeeks

161 binary-tree practice problems from GFG's Tree track. GFG's judge is more forgiving on input format than LeetCode, which makes it a good second pass on a pattern.

### Traversals (16)

| Problem | Difficulty |
|---|---|
| [Inorder Traversal](https://www.geeksforgeeks.org/problems/inorder-traversal/1) | Basic |
| [Postorder Traversal](https://www.geeksforgeeks.org/problems/postorder-traversal/1) | Basic |
| [Preorder Traversal](https://www.geeksforgeeks.org/problems/preorder-traversal/1) | Basic |
| [Level Order Line by Line](https://www.geeksforgeeks.org/problems/level-order-traversal-line-by-line/1) | Easy |
| [Level Order Traversal](https://www.geeksforgeeks.org/problems/level-order-traversal/1) | Easy |
| [Complete Binary Tree Traversal with Array Input](https://www.geeksforgeeks.org/problems/print-binary-tree-levels-in-sorted-order3241/1) | Medium |
| [Diagonal Tree Traversal](https://www.geeksforgeeks.org/problems/diagonal-traversal-of-binary-tree/1) | Medium |
| [Iterative Inorder](https://www.geeksforgeeks.org/problems/inorder-traversal-iterative/1) | Medium |
| [Iterative Postorder](https://www.geeksforgeeks.org/problems/postorder-traversal-iterative/1) | Medium |
| [Iterative Preorder Traversal](https://www.geeksforgeeks.org/problems/preorder-traversal-iterative/1) | Medium |
| [Populate Inorder Successors](https://www.geeksforgeeks.org/problems/populate-inorder-successor-for-all-nodes/1) | Medium |
| [Reverse Level Order Traversal](https://www.geeksforgeeks.org/problems/reverse-level-order-traversal/1) | Medium |
| [Tree Boundary Traversal](https://www.geeksforgeeks.org/problems/boundary-traversal-of-binary-tree/1) | Medium |
| [Vertical Tree Traversal](https://www.geeksforgeeks.org/problems/print-a-binary-tree-in-vertical-order/1) | Medium |
| [Zig-Zag Tree Traversal](https://www.geeksforgeeks.org/problems/zigzag-tree-traversal/1) | Medium |
| [Check Tree Traversal](https://www.geeksforgeeks.org/problems/check-tree-traversal--141628/1) | Hard |

### Views, vertical and boundary (8)

| Problem | Difficulty |
|---|---|
| [Left View of Binary Tree](https://www.geeksforgeeks.org/problems/left-view-of-binary-tree/1) | Easy |
| [Right View of Binary Tree](https://www.geeksforgeeks.org/problems/right-view-of-binary-tree/1) | Easy |
| [Bottom View of Binary Tree](https://www.geeksforgeeks.org/problems/bottom-view-of-binary-tree/1) | Medium |
| [Corner Nodes in Binary Tree](https://www.geeksforgeeks.org/problems/leftmost-and-rightmost-nodes-of-binary-tree/1) | Medium |
| [Diagonal Sum in Binary Tree](https://www.geeksforgeeks.org/problems/diagonal-sum-in-binary-tree/1) | Medium |
| [Top View of Binary Tree](https://www.geeksforgeeks.org/problems/top-view-of-binary-tree/1) | Medium |
| [Vertical Sum](https://www.geeksforgeeks.org/problems/vertical-sum/1) | Medium |
| [Vertical Width of Binary Tree](https://www.geeksforgeeks.org/problems/vertical-width-of-a-binary-tree/1) | Medium |

### BST (22)

| Problem | Difficulty |
|---|---|
| [BST Keys in Range](https://www.geeksforgeeks.org/problems/print-bst-elements-in-given-range/1) | Easy |
| [Check Inorder of BST](https://www.geeksforgeeks.org/problems/inorder-traversal-and-bst5855/1) | Easy |
| [Floor in BST](https://www.geeksforgeeks.org/problems/closest-neighbor-in-bst/1) | Easy |
| [Kth Largest in BST](https://www.geeksforgeeks.org/problems/kth-largest-element-in-bst/1) | Easy |
| [Minimum in BST](https://www.geeksforgeeks.org/problems/minimum-element-in-bst/1) | Easy |
| [Add all Greater in BST](https://www.geeksforgeeks.org/problems/add-all-greater-values-to-every-node-in-a-bst/1) | Medium |
| [BST to Greater Sum Tree](https://www.geeksforgeeks.org/problems/bst-to-greater-sum-tree/1) | Medium |
| [BST with Dead End](https://www.geeksforgeeks.org/problems/check-whether-bst-contains-dead-end/1) | Medium |
| [Check Preorder of BST](https://www.geeksforgeeks.org/problems/preorder-traversal-and-bst4006/1) | Medium |
| [Check for BST](https://www.geeksforgeeks.org/problems/check-for-bst/1) | Medium |
| [Closest in BST](https://www.geeksforgeeks.org/problems/find-the-closest-element-in-bst/1) | Medium |
| [Count BST Nodes in Range](https://www.geeksforgeeks.org/problems/count-bst-nodes-that-lie-in-a-given-range/1) | Medium |
| [Delete Nodes Greater than K](https://www.geeksforgeeks.org/problems/delete-nodes-greater-than-k/1) | Medium |
| [Kth Common Ancestor in BST](https://www.geeksforgeeks.org/problems/kth-common-ancestor-in-bst/1) | Medium |
| [Lowest Common Ancestor in a BST](https://www.geeksforgeeks.org/problems/lowest-common-ancestor-in-a-bst/1) | Medium |
| [Max Sum Leaf to Root Path](https://www.geeksforgeeks.org/problems/maximum-sum-leaf-to-root-path/1) | Medium |
| [Merge Two BSTs](https://www.geeksforgeeks.org/problems/merge-two-bst-s/1) | Medium |
| [Predecessor and Successor in BST](https://www.geeksforgeeks.org/problems/predecessor-and-successor/1) | Medium |
| [AVL Tree Insertion](https://www.geeksforgeeks.org/problems/avl-tree-insertion/1) | Hard |
| [Largest BST Subtree](https://www.geeksforgeeks.org/problems/largest-bst/1) | Hard |
| [Minimum BST Sum Subtree](https://www.geeksforgeeks.org/problems/minimum-bst-sum-subtree--170647/1) | Hard |
| [Range Covering All Levels In BST](https://www.geeksforgeeks.org/problems/shortest-range-in-bst--141631/1) | Hard |

### Paths, sums and ancestors (35)

| Problem | Difficulty |
|---|---|
| [Sum of Binary Tree](https://www.geeksforgeeks.org/problems/sum-of-binary-tree/1) | Basic |
| [Binary Tree K Level Sum](https://www.geeksforgeeks.org/problems/binary-tree-k-level-sum3857/1) | Easy |
| [Max Level Sum in Binary Tree](https://www.geeksforgeeks.org/problems/max-level-sum-in-binary-tree/1) | Easy |
| [Nodes at K Distance from Root](https://www.geeksforgeeks.org/problems/k-distance-from-root/1) | Easy |
| [Odd Even Level Sum Difference](https://www.geeksforgeeks.org/problems/odd-even-level-difference/1) | Easy |
| [Root to Leaf Path Sum](https://www.geeksforgeeks.org/problems/root-to-leaf-path-sum/1) | Easy |
| [Sum of Leaf Nodes](https://www.geeksforgeeks.org/problems/sum-of-leaf-nodes/1) | Easy |
| [Sum of Leaf Nodes at Min Level](https://www.geeksforgeeks.org/problems/sum-of-leaf-nodes-at-min-level/1) | Easy |
| [Sum of Left Leaf Nodes](https://www.geeksforgeeks.org/problems/sum-of-left-leaf-nodes/1) | Easy |
| [Sum of Right Leaf Nodes](https://www.geeksforgeeks.org/problems/sum-of-right-leaf-nodes/1) | Easy |
| [Transform to Sum Tree](https://www.geeksforgeeks.org/problems/transform-to-sum-tree/1) | Easy |
| [Ancestors in Binary Tree](https://www.geeksforgeeks.org/problems/ancestors-in-binary-tree/1) | Medium |
| [Check for Cousins in Binary Tree](https://www.geeksforgeeks.org/problems/check-if-two-nodes-are-cousins/1) | Medium |
| [Children Sum in a Binary Tree](https://www.geeksforgeeks.org/problems/children-sum-parent/1) | Medium |
| [Count  SubTrees with Sum](https://www.geeksforgeeks.org/problems/count-number-of-subtrees-having-given-sum/1) | Medium |
| [Count Nodes at Distance K From Leaf](https://www.geeksforgeeks.org/problems/node-at-distance/1) | Medium |
| [Cousins of a Node](https://www.geeksforgeeks.org/problems/cousins-of-a-given-node/1) | Medium |
| [K Sum Paths](https://www.geeksforgeeks.org/problems/k-sum-paths/1) | Medium |
| [Kth Ancestor in a Tree](https://www.geeksforgeeks.org/problems/kth-ancestor-in-a-tree/1) | Medium |
| [LCA in  Binary Tree](https://www.geeksforgeeks.org/problems/lowest-common-ancestor-in-a-binary-tree/1) | Medium |
| [Largest Subtree Sum](https://www.geeksforgeeks.org/problems/largest-subtree-sum-in-a-tree/1) | Medium |
| [Max Alternating Sum Path to a Leaf](https://www.geeksforgeeks.org/problems/best-node--170647/1) | Medium |
| [Maximum Non-Adjacent Nodes Sum](https://www.geeksforgeeks.org/problems/maximum-sum-of-non-adjacent-nodes/1) | Medium |
| [Maximum Path Sum](https://www.geeksforgeeks.org/problems/maximum-path-sum-from-any-node/1) | Medium |
| [Node and Ancestor Max Diff](https://www.geeksforgeeks.org/problems/maximum-difference-between-node-and-its-ancestor/1) | Medium |
| [Paths from Root with Sum](https://www.geeksforgeeks.org/problems/paths-from-root-with-a-specified-sum/1) | Medium |
| [Root to Leaf Paths](https://www.geeksforgeeks.org/problems/root-to-leaf-paths/1) | Medium |
| [Root to Leaf Paths Sum](https://www.geeksforgeeks.org/problems/root-to-leaf-paths-sum/1) | Medium |
| [Root to Leaf Paths and Lenghts](https://www.geeksforgeeks.org/problems/number-of-root-to-leaf-paths/1) | Medium |
| [Sum Nodes on Longest Path](https://www.geeksforgeeks.org/problems/sum-of-the-longest-bloodline-of-a-tree/1) | Medium |
| [Sum Tree](https://www.geeksforgeeks.org/problems/sum-tree/1) | Medium |
| [Sum of Nodes Within k Distance From Target](https://www.geeksforgeeks.org/problems/sum-of-nodes-within-k-distance-from-target--170637/1) | Medium |
| [Max Path Sum Between Two Leaves](https://www.geeksforgeeks.org/problems/maximum-path-sum/1) | Hard |
| [Min Distance Between Two in Binary Tree](https://www.geeksforgeeks.org/problems/min-distance-between-two-given-nodes-of-a-binary-tree/1) | Hard |
| [Nodes at Distance in Binary Tree](https://www.geeksforgeeks.org/problems/nodes-at-given-distance-in-binary-tree/1) | Hard |

### Construct, convert and clone (24)

| Problem | Difficulty |
|---|---|
| [Array to BST](https://www.geeksforgeeks.org/problems/array-to-bst4443/1) | Easy |
| [Binary Tree to BST](https://www.geeksforgeeks.org/problems/binary-tree-to-bst/1) | Easy |
| [Convert to Mirror Tree](https://www.geeksforgeeks.org/problems/mirror-tree/1) | Easy |
| [Postorder from Inorder and Preorder](https://www.geeksforgeeks.org/problems/postorder-traversal-from-given-inorder-and-preorder-traversals/1) | Easy |
| [Two Mirror Trees](https://www.geeksforgeeks.org/problems/two-mirror-trees/1) | Easy |
| [Binary Tree from Bracket String](https://www.geeksforgeeks.org/problems/construct-binary-tree-from-string-with-bracket-representation/1) | Medium |
| [Binary Tree from Inorder and Postorder](https://www.geeksforgeeks.org/problems/tree-from-postorder-and-inorder/1) | Medium |
| [Check Mirror in N-ary tree](https://www.geeksforgeeks.org/problems/check-mirror-in-n-ary-tree1528/1) | Medium |
| [Clone a Binary Tree](https://www.geeksforgeeks.org/problems/clone-a-binary-tree/1) | Medium |
| [Construct Binary Tree from Parent Array](https://www.geeksforgeeks.org/problems/construct-binary-tree-from-parent-array/1) | Medium |
| [Construct Expression Tree](https://www.geeksforgeeks.org/problems/construct-an-expression-tree/1) | Medium |
| [Construct Tree from Inorder & Preorder](https://www.geeksforgeeks.org/problems/construct-tree-1/1) | Medium |
| [Construct Tree from Preorder & Postorder](https://www.geeksforgeeks.org/problems/construct-tree-from-preorder-postorder/1) | Medium |
| [Construct Tree from Preorder Traversal](https://www.geeksforgeeks.org/problems/construct-tree-from-preorder-traversal/1) | Medium |
| [Construct a Full Binary Tree](https://www.geeksforgeeks.org/problems/construct-a-full-binary-tree--170648/1) | Medium |
| [Flatten Binary Tree to Linked List](https://www.geeksforgeeks.org/problems/flatten-binary-tree-to-linked-list/1) | Medium |
| [Leaves to DLL](https://www.geeksforgeeks.org/problems/leaves-to-dll/1) | Medium |
| [Linked List to Binary Tree](https://www.geeksforgeeks.org/problems/make-binary-tree/1) | Medium |
| [Mirror of Node](https://www.geeksforgeeks.org/problems/mirror-of-a-given-node/1) | Medium |
| [Preorder to BST](https://www.geeksforgeeks.org/problems/preorder-to-postorder4423/1) | Medium |
| [Tree from Inorder and Level Order](https://www.geeksforgeeks.org/problems/construct-tree-from-inorder-and-levelorder/1) | Medium |
| [Binary Tree  to DLL](https://www.geeksforgeeks.org/problems/binary-tree-to-dll/1) | Hard |
| [Serialize and Deserialize a Binary Tree](https://www.geeksforgeeks.org/problems/serialize-and-deserialize-a-binary-tree/1) | Hard |
| [Sorted Linked List to BST](https://www.geeksforgeeks.org/problems/sorted-list-to-bst/1) | Hard |

### Structure, properties and misc (56)

| Problem | Difficulty |
|---|---|
| [Count Internal Nodes in Tree](https://www.geeksforgeeks.org/problems/count-non-leaf-nodes-in-tree/1) | Basic |
| [Count Leaves in Binary Tree](https://www.geeksforgeeks.org/problems/count-leaves-in-binary-tree/1) | Basic |
| [Size of Binary Tree](https://www.geeksforgeeks.org/problems/size-of-binary-tree/1) | Basic |
| [Balanced Tree Check](https://www.geeksforgeeks.org/problems/check-for-balanced-tree/1) | Easy |
| [Binary Tree Representation](https://www.geeksforgeeks.org/problems/binary-tree-representation/1) | Easy |
| [Count Leaves in a Perfect n-ary Tree](https://www.geeksforgeeks.org/problems/k-ary-tree1235/1) | Easy |
| [Deletion in a Binary Tree](https://www.geeksforgeeks.org/problems/deletion-in-a-binary-tree/1) | Easy |
| [Depth of Deepest Odd Level Node](https://www.geeksforgeeks.org/problems/depth-of-node/1) | Easy |
| [Height of Binary Tree](https://www.geeksforgeeks.org/problems/height-of-binary-tree/1) | Easy |
| [Height of Spiral Tree](https://www.geeksforgeeks.org/problems/height-of-spiral-tree/1) | Easy |
| [Identical Trees](https://www.geeksforgeeks.org/problems/determine-if-two-trees-are-identical/1) | Easy |
| [Largest Value of Every Level](https://www.geeksforgeeks.org/problems/largest-value-in-each-level/1) | Easy |
| [Leaves at Same Level or Not](https://www.geeksforgeeks.org/problems/leaf-at-same-level/1) | Easy |
| [Level of Node in Binary Tree](https://www.geeksforgeeks.org/problems/level-of-a-node-in-binary-tree/1) | Easy |
| [Max and Min in Binary Tree](https://www.geeksforgeeks.org/problems/max-and-min-element-in-binary-tree/1) | Easy |
| [Maximum Level in Binary Tree](https://www.geeksforgeeks.org/problems/maximum-depth-of-binary-tree/1) | Easy |
| [Maximum Node Level](https://www.geeksforgeeks.org/problems/maximum-node-level/1) | Easy |
| [Maximum Width of Tree](https://www.geeksforgeeks.org/problems/maximum-width-of-tree/1) | Easy |
| [Minimum Depth of a Binary Tree](https://www.geeksforgeeks.org/problems/minimum-depth-of-a-binary-tree/1) | Easy |
| [Next Right Node](https://www.geeksforgeeks.org/problems/next-right-node/1) | Easy |
| [Nodes Without Sibling](https://www.geeksforgeeks.org/problems/print-all-nodes-that-dont-have-sibling/1) | Easy |
| [Nodes at Odd Levels](https://www.geeksforgeeks.org/problems/nodes-at-odd-levels/1) | Easy |
| [Pairwise Swap Leaf Nodes](https://www.geeksforgeeks.org/problems/exchange-the-leaf-nodes/1) | Easy |
| [Parent of Siblings with Maximum GCD](https://www.geeksforgeeks.org/problems/find-the-node-with-maximum-gcd-of-the-siblings-of-a-binary-tree/1) | Easy |
| [Perfect Binary Tree](https://www.geeksforgeeks.org/problems/perfect-binary-tree/1) | Easy |
| [Remove Half Nodes](https://www.geeksforgeeks.org/problems/remove-half-nodes/1) | Easy |
| [Symmetric Tree](https://www.geeksforgeeks.org/problems/symmetric-tree/1) | Easy |
| [Tilt of Binary Tree](https://www.geeksforgeeks.org/problems/tilt-of-binary-tree/1) | Easy |
| [Visit Leaves with Budget](https://www.geeksforgeeks.org/problems/leaf-under-budget/1) | Easy |
| [All Duplicate Subtrees](https://www.geeksforgeeks.org/problems/duplicate-subtrees/1) | Medium |
| [Balanced Binary Tree Counter](https://www.geeksforgeeks.org/problems/bbt-counter4914/1) | Medium |
| [Binary Tree to Circular DLL](https://www.geeksforgeeks.org/problems/binary-tree-to-cdll/1) | Medium |
| [Check Complete Binary Tree](https://www.geeksforgeeks.org/problems/complete-binary-tree/1) | Medium |
| [Check Level Anagrams in Binary Trees](https://www.geeksforgeeks.org/problems/check-if-all-levels-of-two-trees-are-anagrams-or-not/1) | Medium |
| [Check Subtree](https://www.geeksforgeeks.org/problems/check-if-subtree/1) | Medium |
| [Connect Nodes of Same Levels](https://www.geeksforgeeks.org/problems/connect-nodes-at-same-level/1) | Medium |
| [Count Full Binary Trees](https://www.geeksforgeeks.org/problems/count-the-number-of-full-binary-trees2525/1) | Medium |
| [Diameter of Binary Tree](https://www.geeksforgeeks.org/problems/diameter-of-binary-tree/1) | Medium |
| [Duplicate Subtree Check](https://www.geeksforgeeks.org/problems/duplicate-subtree-in-binary-tree/1) | Medium |
| [Duplicate Subtrees in an N-ary Tree](https://www.geeksforgeeks.org/problems/subtree-in-n-ary-tree--170647/1) | Medium |
| [Extreme Nodes in Alternate Order](https://www.geeksforgeeks.org/problems/extreme-nodes-in-alternate-order/1) | Medium |
| [Foldable Binary Tree](https://www.geeksforgeeks.org/problems/foldable-binary-tree/1) | Medium |
| [Graph is Tree or Not](https://www.geeksforgeeks.org/problems/is-it-a-tree/1) | Medium |
| [Is Binary Tree Heap](https://www.geeksforgeeks.org/problems/is-binary-tree-heap/1) | Medium |
| [Isomorphic Trees](https://www.geeksforgeeks.org/problems/check-if-tree-is-isomorphic/1) | Medium |
| [Max GCD of Siblings](https://www.geeksforgeeks.org/problems/maximum-gcd-of-siblings-of-a-binary-tree/1) | Medium |
| [Print Nodes having K leaves](https://www.geeksforgeeks.org/problems/print-nodes-having-k-leaves/1) | Medium |
| [Reverse Alternate Levels of Binary Tree](https://www.geeksforgeeks.org/problems/reverse-alternate-levels-of-a-perfect-binary-tree/1) | Medium |
| [Single Valued Subtrees Count](https://www.geeksforgeeks.org/problems/single-valued-subtree/1) | Medium |
| [Size of a Complete  Binary Tree](https://www.geeksforgeeks.org/problems/count-number-of-nodes-in-a-binary-tree/1) | Medium |
| [Burning Tree](https://www.geeksforgeeks.org/problems/burning-tree/1) | Hard |
| [Corona Vaccine](https://www.geeksforgeeks.org/problems/corona-vaccine--141631/1) | Hard |
| [Distribute Candies](https://www.geeksforgeeks.org/problems/distribute-candies-in-a-binary-tree/1) | Hard |
| [Huffman Decoding](https://www.geeksforgeeks.org/problems/huffman-decoding/1) | Hard |
| [Number of Turns in Binary Tree](https://www.geeksforgeeks.org/problems/number-of-turns-in-binary-tree/1) | Hard |
| [Scrambled String](https://www.geeksforgeeks.org/problems/scrambled-string/1) | Hard |

---

## HackerRank — Trees domain

Short, function-only problems (`Node*` in, value out). Good for drilling the mechanics without LeetCode's wrapper code.

| Problem | Difficulty | Link |
|---|---|---|
| Tree: Preorder Traversal | Easy | [solve ↗](https://www.hackerrank.com/challenges/tree-preorder-traversal/problem) |
| Tree: Postorder Traversal | Easy | [solve ↗](https://www.hackerrank.com/challenges/tree-postorder-traversal/problem) |
| Tree: Inorder Traversal | Easy | [solve ↗](https://www.hackerrank.com/challenges/tree-inorder-traversal/problem) |
| Tree: Level Order Traversal | Easy | [solve ↗](https://www.hackerrank.com/challenges/tree-level-order-traversal/problem) |
| Tree: Height of a Binary Tree | Easy | [solve ↗](https://www.hackerrank.com/challenges/tree-height-of-a-binary-tree/problem) |
| Tree: Top View | Easy | [solve ↗](https://www.hackerrank.com/challenges/tree-top-view/problem) |
| Binary Search Tree: Insertion | Easy | [solve ↗](https://www.hackerrank.com/challenges/binary-search-tree-insertion/problem) |
| Binary Search Tree: Lowest Common Ancestor | Easy | [solve ↗](https://www.hackerrank.com/challenges/binary-search-tree-lowest-common-ancestor/problem) |
| Is This a Binary Search Tree? | Medium | [solve ↗](https://www.hackerrank.com/challenges/is-binary-search-tree/problem) |
| Tree: Huffman Decoding | Medium | [solve ↗](https://www.hackerrank.com/challenges/tree-huffman-decoding/problem) |
| Swap Nodes [Algo] | Medium | [solve ↗](https://www.hackerrank.com/challenges/swap-nodes-algo/problem) |
| Self Balancing Tree (AVL) | Medium | [solve ↗](https://www.hackerrank.com/challenges/self-balancing-tree/problem) |
| Square-Ten Tree | Hard | [solve ↗](https://www.hackerrank.com/challenges/square-ten-tree/problem) |
| Balanced Forest | Hard | [solve ↗](https://www.hackerrank.com/challenges/balanced-forest/problem) |
| Jenny's Subtrees | Hard | [solve ↗](https://www.hackerrank.com/challenges/jenny-subtrees/problem) |
| Kitty's Calculations on a Tree | Advanced | [solve ↗](https://www.hackerrank.com/challenges/kittys-calculations-on-a-tree/problem) |

---

## InterviewBit — Tree Data Structure

| Problem | Difficulty | Link |
|---|---|---|
| Inorder Traversal | Easy | [solve ↗](https://www.interviewbit.com/problems/inorder-traversal/) |
| Preorder Traversal | Easy | [solve ↗](https://www.interviewbit.com/problems/preorder-traversal/) |
| Postorder Traversal | Easy | [solve ↗](https://www.interviewbit.com/problems/postorder-traversal/) |
| Level Order | Easy | [solve ↗](https://www.interviewbit.com/problems/level-order/) |
| Max Depth of Binary Tree | Easy | [solve ↗](https://www.interviewbit.com/problems/max-depth-of-binary-tree/) |
| Min Depth of Binary Tree | Easy | [solve ↗](https://www.interviewbit.com/problems/min-depth-of-binary-tree/) |
| Balanced Binary Tree | Easy | [solve ↗](https://www.interviewbit.com/problems/balanced-binary-tree/) |
| Symmetric Binary Tree | Easy | [solve ↗](https://www.interviewbit.com/problems/symmetric-binary-tree/) |
| Invert the Binary Tree | Easy | [solve ↗](https://www.interviewbit.com/problems/invert-the-binary-tree/) |
| Identical Binary Trees | Easy | [solve ↗](https://www.interviewbit.com/problems/identical-binary-trees/) |
| Path Sum | Easy | [solve ↗](https://www.interviewbit.com/problems/path-sum/) |
| Root to Leaf Paths With Sum | Medium | [solve ↗](https://www.interviewbit.com/problems/root-to-leaf-paths-with-sum/) |
| Sum Root to Leaf Numbers | Medium | [solve ↗](https://www.interviewbit.com/problems/sum-root-to-leaf-numbers/) |
| Max Sum Path in Binary Tree | Hard | [solve ↗](https://www.interviewbit.com/problems/max-sum-path-in-binary-tree/) |
| Binary Tree From Inorder And Postorder | Medium | [solve ↗](https://www.interviewbit.com/problems/binary-tree-from-inorder-and-postorder/) |
| Zigzag Level Order Traversal BT | Medium | [solve ↗](https://www.interviewbit.com/problems/zigzag-level-order-traversal-bt/) |
| Right View of Binary Tree | Medium | [solve ↗](https://www.interviewbit.com/problems/right-view-of-binary-tree/) |
| Vertical Order Traversal of Binary Tree | Medium | [solve ↗](https://www.interviewbit.com/problems/vertical-order-traversal-of-binary-tree/) |
| Diagonal Traversal | Medium | [solve ↗](https://www.interviewbit.com/problems/diagonal-traversal/) |
| Cousins in Binary Tree | Medium | [solve ↗](https://www.interviewbit.com/problems/cousins-in-binary-tree/) |
| Flatten Binary Tree to Linked List | Medium | [solve ↗](https://www.interviewbit.com/problems/flatten-binary-tree-to-linked-list/) |
| Valid Binary Search Tree | Medium | [solve ↗](https://www.interviewbit.com/problems/valid-binary-search-tree/) |
| BST Iterator | Medium | [solve ↗](https://www.interviewbit.com/problems/bst-iterator/) |
| Kth Smallest Element in Tree | Medium | [solve ↗](https://www.interviewbit.com/problems/kth-smallest-element-in-tree/) |
| Least Common Ancestor | Medium | [solve ↗](https://www.interviewbit.com/problems/least-common-ancestor/) |
| Recover Binary Search Tree | Hard | [solve ↗](https://www.interviewbit.com/problems/recover-binary-search-tree/) |
| Sorted Array to Balanced BST | Easy | [solve ↗](https://www.interviewbit.com/problems/sorted-array-to-balanced-bst/) |
| Convert Sorted List to Binary Search Tree | Medium | [solve ↗](https://www.interviewbit.com/problems/convert-sorted-list-to-binary-search-tree/) |

---

## Codeforces — tree problems that transfer

Codeforces tags trees broadly (they're mostly *general* trees, not binary). These are the ones that actually build binary-tree intuition or the tree skills that follow it. Rating is shown instead of difficulty.

| Problem | Rating | Link |
|---|---|---|
| Sum in Binary Tree | 800 | [cf 1843C](https://codeforces.com/problemset/problem/1843/C) |
| Bmail Computer Network | 900 | [cf 1057A](https://codeforces.com/problemset/problem/1057/A) |
| Party | 900 | [cf 115A](https://codeforces.com/problemset/problem/115/A) |
| Reposts | 1200 | [cf 522A](https://codeforces.com/problemset/problem/522/A) |
| Apple Tree | 1200 | [cf 1843D](https://codeforces.com/problemset/problem/1843/D) |
| Christmas Spruce | 1200 | [cf 913B](https://codeforces.com/problemset/problem/913/B) |
| Anji's Binary Tree | 1300 | [cf 1900C](https://codeforces.com/problemset/problem/1900/C) |
| Masha and a Beautiful Tree | 1300 | [cf 1741D](https://codeforces.com/problemset/problem/1741/D) |
| White-Black Balanced Subtrees | 1300 | [cf 1676G](https://codeforces.com/problemset/problem/1676/G) |
| Vertical Paths | 1300 | [cf 1675D](https://codeforces.com/problemset/problem/1675/D) |
| Xor-tree | 1300 | [cf 429A](https://codeforces.com/problemset/problem/429/A) |
| PolandBall and Forest | 1300 | [cf 755C](https://codeforces.com/problemset/problem/755/C) |
| Useful Decomposition | 1400 | [cf 981C](https://codeforces.com/problemset/problem/981/C) |
| Cut 'em all! | 1500 | [cf 982C](https://codeforces.com/problemset/problem/982/C) |
| Sum in the tree | 1600 | [cf 1098A](https://codeforces.com/problemset/problem/1098/A) |
| Linova and Kingdom | 1600 | [cf 1336A](https://codeforces.com/problemset/problem/1336/A) |
| Gardener and Tree | 1600 | [cf 1593E](https://codeforces.com/problemset/problem/1593/E) |
| Infected Tree | 1600 | [cf 1689C](https://codeforces.com/problemset/problem/1689/C) |
| Andryusha and Colored Balloons | 1600 | [cf 780C](https://codeforces.com/problemset/problem/780/C) |
| Timofey and a tree | 1600 | [cf 763A](https://codeforces.com/problemset/problem/763/A) |
| Parsa's Humongous Tree | 1600 | [cf 1528A](https://codeforces.com/problemset/problem/1528/A) |
| Military Problem | 1600 | [cf 1006E](https://codeforces.com/problemset/problem/1006/E) |
| Add on a Tree | 1600 | [cf 1188A1](https://codeforces.com/problemset/problem/1188/A1) |
| k-Tree | 1600 | [cf 431C](https://codeforces.com/problemset/problem/431/C) |
| Valid BFS? | 1700 | [cf 1037D](https://codeforces.com/problemset/problem/1037/D) |
| Minimum Diameter Tree | 1700 | [cf 1085D](https://codeforces.com/problemset/problem/1085/D) |
| Choosing Capital for Treeland | 1700 | [cf 219D](https://codeforces.com/problemset/problem/219/D) |
| Link Cut Centroids | 1700 | [cf 1406C](https://codeforces.com/problemset/problem/1406/C) |
| 0, 1, 2, Tree! | 1700 | [cf 1950F](https://codeforces.com/problemset/problem/1950/F) |
| Minimum Maximum Distance | 1700 | [cf 1881F](https://codeforces.com/problemset/problem/1881/F) |
| Bakry and Partitioning | 1700 | [cf 1592C](https://codeforces.com/problemset/problem/1592/C) |
| Escape The Maze (easy) | 1700 | [cf 1611E1](https://codeforces.com/problemset/problem/1611/E1) |

---

## CSES — Tree Algorithms

The best free ladder for *advanced* tree technique (rerooting, binary lifting, HLD, centroid decomposition). Do these after LeetCode medium/hard feels routine.

| # | Problem | Technique | Link |
|---|---|---|---|
| 1674 | Subordinates | Basic subtree size via Euler tour | [cses.fi/problemset/task/1674](https://cses.fi/problemset/task/1674) |
| 1130 | Tree Matching | Tree DP, max matching | [cses.fi/problemset/task/1130](https://cses.fi/problemset/task/1130) |
| 1131 | Tree Diameter | Two BFS/DFS passes | [cses.fi/problemset/task/1131](https://cses.fi/problemset/task/1131) |
| 1132 | Tree Distances I | Eccentricity from two diameter ends | [cses.fi/problemset/task/1132](https://cses.fi/problemset/task/1132) |
| 1133 | Tree Distances II | Rerooting DP | [cses.fi/problemset/task/1133](https://cses.fi/problemset/task/1133) |
| 1687 | Company Queries I | Binary lifting (k-th ancestor) | [cses.fi/problemset/task/1687](https://cses.fi/problemset/task/1687) |
| 1688 | Company Queries II | LCA with binary lifting | [cses.fi/problemset/task/1688](https://cses.fi/problemset/task/1688) |
| 1135 | Distance Queries | LCA + depths | [cses.fi/problemset/task/1135](https://cses.fi/problemset/task/1135) |
| 1136 | Counting Paths | Difference arrays on trees | [cses.fi/problemset/task/1136](https://cses.fi/problemset/task/1136) |
| 1137 | Subtree Queries | Euler tour + BIT | [cses.fi/problemset/task/1137](https://cses.fi/problemset/task/1137) |
| 1138 | Path Queries | Euler tour + BIT | [cses.fi/problemset/task/1138](https://cses.fi/problemset/task/1138) |
| 2134 | Path Queries II | HLD | [cses.fi/problemset/task/2134](https://cses.fi/problemset/task/2134) |
| 1139 | Distinct Colors | Small-to-large merging | [cses.fi/problemset/task/1139](https://cses.fi/problemset/task/1139) |
| 2079 | Finding a Centroid | Subtree sizes | [cses.fi/problemset/task/2079](https://cses.fi/problemset/task/2079) |
| 2080 | Fixed-Length Paths I | Centroid decomposition | [cses.fi/problemset/task/2080](https://cses.fi/problemset/task/2080) |
| 2081 | Fixed-Length Paths II | Centroid decomposition + BIT | [cses.fi/problemset/task/2081](https://cses.fi/problemset/task/2081) |

---

## A 6-week plan

| Week | Focus | Problems |
|---|---|---|
| 1 | Traversals + BFS | Section 1 and 2 (skip premium) |
| 2 | Height / structure / mirror | Sections 4 and 5 |
| 3 | Paths and sums | Section 6, then re-do `124` and `437` from scratch |
| 4 | BST | Section 7, then re-do `98`, `230`, `173` blind |
| 5 | Construction + serialization + LCA | Sections 9 and 8 |
| 6 | Tree DP + hard set | Section 10, then `968`, `1373`, `2458` |

---

## Notes on this list

- LeetCode data pulled from LeetCode's own GraphQL problemset API (tag `binary-tree`, `binary-search-tree`), so links, numbers, difficulty and premium flags are exact, not hand-typed.
- GeeksforGeeks data pulled from GFG's practice explore API (`category=Tree`), filtered to binary-tree problems.
- HackerRank / InterviewBit / Codeforces / CSES links were checked to resolve (HTTP 200).
- LeetCode adds problems regularly. Run `python3 scripts/fetch_leetcode.py` to see which problems were added or removed since this snapshot.
- Snapshot date: **8 December 2026**.

Pull requests and additions welcome — open an issue with a problem link and its pattern.
