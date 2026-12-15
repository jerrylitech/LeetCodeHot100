# LeetCode Hot 100 — Interview Prep

Daily coding interview preparation following the [LeetCode Hot 100 YouTube Playlist](https://www.youtube.com/playlist?list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4) in its original order.

## Daily Workflow

1. **Watch** the day's tutorial video from the playlist table below.
2. **Read** the problem doc (`problems/<NNN>_lc<ID>_<slug>/README.md`) and jot down key insights.
3. **Implement** your solution in `solution.py` (replacing the `NotImplementedError` stub).
4. **Test** your solution locally with `pytest`:
   ```bash
   # One-time setup (if pytest is not installed yet)
   python3 -m pip install pytest

   # Run a single problem's tests
   pytest problems/001_lc206_reverse_linked_list/test_solution.py -v

   # Or run all tests
   pytest -v
   ```
5. **Commit & Push** your progress to GitHub and check off `[x]` in the table below.

## Repository Structure

```text
.
├── README.md
├── pyproject.toml
├── .gitignore
└── problems/
    └── 001_lc206_reverse_linked_list/
        ├── README.md          # Problem statement, examples, constraints & notes
        ├── solution.py        # Wait-to-fill solution stub
        └── test_solution.py   # Pytest test cases
```

## Playlist Order (73 Videos)

| # | LC # | Problem | Video | Done |
|---:|---:|---|---|:---:|
| 01 | 206 | [Reverse a Linked List - LeetCode 206](problems/001_lc206_reverse_linked_list/) | [Video](https://www.youtube.com/watch?v=uyTL80yvTrw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=1) | [ ] |
| 02 | 876 | Middle of the Linked List - LeetCode 876 | [Video](https://www.youtube.com/watch?v=cNmoyOW3MH0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=2) | [ ] |
| 03 | 141 | Linked List Cycle - LeetCode 141 | [Video](https://www.youtube.com/watch?v=bdXonPHE4f4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=3) | [ ] |
| 04 | 142 | Linked List Cycle II - LeetCode 142 | [Video](https://www.youtube.com/watch?v=qgXYgkeEXg8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=4) | [ ] |
| 05 | 19 | Remove Nth Node From End of List - LeetCode 19 | [Video](https://www.youtube.com/watch?v=bkYk0yWi6zo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=5) | [ ] |
| 06 | 21 | Merge Two Sorted Linked Lists - LeetCode 21 | [Video](https://www.youtube.com/watch?v=B386RYrcHCI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=6) | [ ] |
| 07 | 160 | Intersection of Two Linked Lists - LeetCode 160 | [Video](https://www.youtube.com/watch?v=WjK-_KN0_Ck&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=7) | [ ] |
| 08 | 148 | Sort a Linked List - LeetCode 148 | [Video](https://www.youtube.com/watch?v=USyuCNeCxKU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=8) | [ ] |
| 09 | 2 | Add Two Numbers in Linked Lists - LeetCode 2 | [Video](https://www.youtube.com/watch?v=5Vg8x9LAHMU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=9) | [ ] |
| 10 | 1 | Two Sum - LeetCode 1 | [Video](https://www.youtube.com/watch?v=IO_WOjr_xy8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=10) | [ ] |
| 11 | 121 | Best Time to Buy and Sell Stock - LeetCode 121 | [Video](https://www.youtube.com/watch?v=OZUlgbccn5A&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=11) | [ ] |
| 12 | 238 | Product of Array Except Self - LeetCode 238 | [Video](https://www.youtube.com/watch?v=HpjJ_527c9U&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=12) | [ ] |
| 13 | 283 | Move Zeros - LeetCode 283 | [Video](https://www.youtube.com/watch?v=jLBMVvJlYDQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=13) | [ ] |
| 14 | 189 | Rotate Array - LeetCode 189 | [Video](https://www.youtube.com/watch?v=932PMJ0Fmv8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=14) | [ ] |
| 15 | 88 | Merge Sorted Array - LeetCode 88 | [Video](https://www.youtube.com/watch?v=czMCw3jH_00&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=15) | [ ] |
| 16 | 26 | Remove Duplicates from Sorted Array - LeetCode 26 | [Video](https://www.youtube.com/watch?v=dr7uOESuMSo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=16) | [ ] |
| 17 | 14 | Longest Common Prefix - LeetCode 14 | [Video](https://www.youtube.com/watch?v=LlI04FmXpxo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=17) | [ ] |
| 18 | 347 | Top K Frequent Elements - LeetCode 347 | [Video](https://www.youtube.com/watch?v=W6unzLgrhLI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=18) | [ ] |
| 19 | 53 | Maximum Subarray - LeetCode 53 | [Video](https://www.youtube.com/watch?v=SBUbMdRPrVk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=19) | [ ] |
| 20 | 242 | Valid Anagram - LeetCode 242 | [Video](https://www.youtube.com/watch?v=Qr3dlRR7dQQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=20) | [ ] |
| 21 | 49 | Group Anagrams - LeetCode 49 | [Video](https://www.youtube.com/watch?v=WfnduWD0t4o&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=21) | [ ] |
| 22 | 167 | Two Sum II - LeetCode 167 | [Video](https://www.youtube.com/watch?v=mK_6O0xPr50&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=22) | [ ] |
| 23 | 202 | Happy Number - LeetCode 202 | [Video](https://www.youtube.com/watch?v=FqqHq_iHLQ4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=23) | [ ] |
| 24 | 54 | Spiral Matrix - LeetCode 54 | [Video](https://www.youtube.com/watch?v=YP3Ea7ZK4ug&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=24) | [ ] |
| 25 | 59 | Spiral Matrix II - LeetCode 59 | [Video](https://www.youtube.com/watch?v=5ai4LOYJbus&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=25) | [ ] |
| 26 | 560 | Subarray Sum Equals K - LeetCode 560 | [Video](https://www.youtube.com/watch?v=WpHt8KW02jg&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=26) | [ ] |
| 27 | 128 | Longest Consecutive Sequence - LeetCode 128 | [Video](https://www.youtube.com/watch?v=AMX0jh3sVLk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=27) | [ ] |
| 28 | 75 | Sort Colors - LeetCode 75 | [Video](https://www.youtube.com/watch?v=ArrzN7ZJlWQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=28) | [ ] |
| 29 | 11 | Container With Most Water - LeetCode 11 | [Video](https://www.youtube.com/watch?v=MHtXnP31u5I&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=29) | [ ] |
| 30 | 15 | Three Sum - LeetCode 15 | [Video](https://www.youtube.com/watch?v=sg_rzLWP5dk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=30) | [ ] |
| 31 | 3 | Longest Substring Without Repeating Characters - LeetCode 3 | [Video](https://www.youtube.com/watch?v=VyUwgG40p-0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=31) | [ ] |
| 32 | 76 | Minimum Window Substring - LeetCode 76 | [Video](https://www.youtube.com/watch?v=yBcUf0jwpj8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=32) | [ ] |
| 33 | 424 | Longest Repeating Character Replacement - LeetCode 424 | [Video](https://www.youtube.com/watch?v=HLO6GSYoSdw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=33) | [ ] |
| 34 | 567 | Permutation in String - LeetCode 567 | [Video](https://www.youtube.com/watch?v=tpUs8FnDyPo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=34) | [ ] |
| 35 | 438 | Find All Anagrams in a String - LeetCode 438 | [Video](https://www.youtube.com/watch?v=Q4TrcU6SBR0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=35) | [ ] |
| 36 | 42 | Trapping Rain Water - LeetCode 42 | [Video](https://www.youtube.com/watch?v=8oaveMUNlS8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=36) | [ ] |
| 37 | 239 | Sliding Window Maximum - LeetCode 239 | [Video](https://www.youtube.com/watch?v=OYXdNh70sUE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=37) | [ ] |
| 38 | 34 | First and Last Position of Element in Sorted Array - LeetCode 34 | [Video](https://www.youtube.com/watch?v=J7ySy5UGs1w&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=38) | [ ] |
| 39 | 33 | Search in Rotated Sorted Array - LeetCode 33 | [Video](https://www.youtube.com/watch?v=CXh6_213tFs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=39) | [ ] |
| 40 | 74 | Search a 2D Matrix - LeetCode 74 | [Video](https://www.youtube.com/watch?v=Gw83rXNEgio&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=40) | [ ] |
| 41 | 287 | Find the Duplicate Number - LeetCode 287 | [Video](https://www.youtube.com/watch?v=THalFVJ_3Io&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=41) | [ ] |
| 42 | 56 | Merge Intervals - LeetCode 56 | [Video](https://www.youtube.com/watch?v=yrGJLhg5fNo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=42) | [ ] |
| 43 | 215 | Kth Largest Element in an Array - LeetCode 215 | [Video](https://www.youtube.com/watch?v=WIdhYsfskX0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=43) | [ ] |
| 44 | 406 | Queue Reconstruction by Height - LeetCode 406 | [Video](https://www.youtube.com/watch?v=Xt8XCFpS00U&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=44) | [ ] |
| 45 | 4 | Median of Two Sorted Arrays - LeetCode 4 | [Video](https://www.youtube.com/watch?v=eUvfNcHhi5o&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=45) | [ ] |
| 46 | 23 | Merge K Sorted Lists - LeetCode 23 | [Video](https://www.youtube.com/watch?v=zEP5B4CM6ac&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=46) | [ ] |
| 47 | 146 | LRU Cache - LeetCode 146 | [Video](https://www.youtube.com/watch?v=Eb9IUMuiwYc&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=47) | [ ] |
| 48 | 20 | Valid Parentheses - LeetCode 20 | [Video](https://www.youtube.com/watch?v=ZWCA2nin6FU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=48) | [ ] |
| 49 | 155 | Min Stack - LeetCode 155 | [Video](https://www.youtube.com/watch?v=6Q0JCbUtJZk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=49) | [ ] |
| 50 | 70 | Climbing Stairs - LeetCode 70 | [Video](https://www.youtube.com/watch?v=CYITOIo0LnQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=50) | [ ] |
| 51 | 198 | House Robber - LeetCode 198 | [Video](https://www.youtube.com/watch?v=r-ib63mhrNM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=51) | [ ] |
| 52 | 53 | Maximum Subarray - LeetCode 53 | [Video](https://www.youtube.com/watch?v=nW9RyaEVFyE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=52) | [ ] |
| 53 | 322 | Coin Change - LeetCode 322 | [Video](https://www.youtube.com/watch?v=Z6fauIHQiUk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=53) | [ ] |
| 54 | 1143 | Longest Common Subsequence - LeetCode 1143 | [Video](https://www.youtube.com/watch?v=7uQ1Lehw7_k&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=54) | [ ] |
| 55 | 72 | Edit Distance - LeetCode 72 | [Video](https://www.youtube.com/watch?v=c3KYnQ-VEhs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=55) | [ ] |
| 56 | 394 | Decode String - LeetCode 394 | [Video](https://www.youtube.com/watch?v=8TUUX3xswf4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=56) | [ ] |
| 57 | 739 | Daily Temperatures (Part 1 Algorithm) - LeetCode 739 | [Video](https://www.youtube.com/watch?v=E1zpVHxcDNw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=57) | [ ] |
| 58 | 739 | Daily Temperatures (Part 2 Demo) - LeetCode 739 | [Video](https://www.youtube.com/watch?v=YLi5D20slDE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=58) | [ ] |
| 59 | 32 | Longest Valid Parentheses - LeetCode 32 | [Video](https://www.youtube.com/watch?v=gEAYZReQnmI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=59) | [ ] |
| 60 | 84 | Largest Rectangle in Histogram(Part 1 Algorithm) - LeetCode 84 | [Video](https://www.youtube.com/watch?v=NB8XexOz5rw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=60) | [ ] |
| 61 | 84 | Largest Rectangle in Histogram (Part 2 Demo) - LeetCode 84 | [Video](https://www.youtube.com/watch?v=71H1-VYMUwM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=61) | [ ] |
| 62 | 85 | Maximal Rectangle - LeetCode 85 | [Video](https://www.youtube.com/watch?v=UvABHdvtB9A&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=62) | [ ] |
| 63 | 94 | Binary Tree Inorder Traversal - LeetCode 94 | [Video](https://www.youtube.com/watch?v=hWbFcP8t2eY&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=63) | [ ] |
| 64 | 104 | Maximum Depth of Binary Tree | LeetCode 104 | [Video](https://www.youtube.com/watch?v=MR4lWmHnEFM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=64) | [ ] |
| 65 | 226 | Invert Binary Tree | LeetCode 226 | [Video](https://www.youtube.com/watch?v=OHBwpBce3xc&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=65) | [ ] |
| 66 | 101 | LeetCode 101 - Symmetric Tree | [Video](https://www.youtube.com/watch?v=wQgXO4xmwy0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=66) | [ ] |
| 67 | 543 | LeetCode 543 - Diameter of Binary Tree | [Video](https://www.youtube.com/watch?v=xaNeMbtEmY4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=67) | [ ] |
| 68 | 617 | LeetCode 617 - Merge Two Binary Trees | [Video](https://www.youtube.com/watch?v=So4ZBzdyL3I&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=68) | [ ] |
| 69 | 102 | LeetCode 102 - Binary Tree Level Order Traversal | [Video](https://www.youtube.com/watch?v=72lrZYE-CP8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=69) | [ ] |
| 70 | 236 | LeetCode 236 - Lowest Common Ancestor of a Binary Tree | [Video](https://www.youtube.com/watch?v=BTBdGf0WbN8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=70) | [ ] |
| 71 | 114 | LeetCode 114 - Flatten Binary Tree to Linked List | [Video](https://www.youtube.com/watch?v=tS0eD3awNIs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=71) | [ ] |
| 72 | 105 | LeetCode 105 - Build Binary Tree from Preorder & Inorder | [Video](https://www.youtube.com/watch?v=bawqvMM7-qA&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=72) | [ ] |
| 73 | 96 | LeetCode 96 - Unique Binary Search Trees | [Video](https://www.youtube.com/watch?v=QJTbwVhNTHw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=73) | [ ] |
