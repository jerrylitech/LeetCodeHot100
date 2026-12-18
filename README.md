# LeetCode Hot 100 — Interview Prep

Daily coding interview preparation following the [LeetCode Hot 100 YouTube Playlist](https://www.youtube.com/playlist?list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4) in its original order.

## Daily Workflow

1. **Watch** the day's tutorial video from the playlist table below.
2. **Read** the problem doc (`problems/<NNN>_lc<ID>_<slug>/README.md`) and jot down key insights.
3. **Implement** your solution in `solution.py` (replacing the `NotImplementedError` stub).
4. **Test** your solution with the built-in runner (no venv activation needed):
   ```bash
   ./test 41         # Test problem 041
   ./test 1          # Test problem 001
   ./test 287        # Test by LeetCode # (LC 287)
   ./test            # Test all problems
   ```
5. **Commit & Push** your progress to GitHub and check off `[x]` in the table below:
   ```bash
   git add .
   git commit -m "solve: #041 LC 287 Find the Duplicate Number"
   git push
   ```

## Repository Structure

```text
.
├── README.md
├── pyproject.toml
├── .gitignore
└── problems/
    ├── 001_lc206_reverse_linked_list/
    │   ├── README.md          # Problem statement, examples, constraints & notes
    │   ├── solution.py        # Wait-to-fill solution stub
    │   └── test_solution.py   # Pytest test cases
    ├── ...
    └── 073_lc96_unique_binary_search_trees/
```

## Playlist Order (73 Videos)

| # | LC # | Problem | Video | Done |
|---:|---:|---|---|:---:|
| 01 | 206 | [206. Reverse Linked List](problems/001_lc206_reverse_linked_list/) | [Video](https://www.youtube.com/watch?v=uyTL80yvTrw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=1) | [ ] |
| 02 | 876 | [876. Middle of the Linked List](problems/002_lc876_middle_of_the_linked_list/) | [Video](https://www.youtube.com/watch?v=cNmoyOW3MH0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=2) | [ ] |
| 03 | 141 | [141. Linked List Cycle](problems/003_lc141_linked_list_cycle/) | [Video](https://www.youtube.com/watch?v=bdXonPHE4f4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=3) | [ ] |
| 04 | 142 | [142. Linked List Cycle II](problems/004_lc142_linked_list_cycle_ii/) | [Video](https://www.youtube.com/watch?v=qgXYgkeEXg8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=4) | [ ] |
| 05 | 19 | [19. Remove Nth Node From End of List](problems/005_lc19_remove_nth_node_from_end_of_list/) | [Video](https://www.youtube.com/watch?v=bkYk0yWi6zo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=5) | [ ] |
| 06 | 21 | [21. Merge Two Sorted Lists](problems/006_lc21_merge_two_sorted_lists/) | [Video](https://www.youtube.com/watch?v=B386RYrcHCI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=6) | [ ] |
| 07 | 160 | [160. Intersection of Two Linked Lists](problems/007_lc160_intersection_of_two_linked_lists/) | [Video](https://www.youtube.com/watch?v=WjK-_KN0_Ck&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=7) | [ ] |
| 08 | 148 | [148. Sort List](problems/008_lc148_sort_list/) | [Video](https://www.youtube.com/watch?v=USyuCNeCxKU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=8) | [ ] |
| 09 | 2 | [2. Add Two Numbers](problems/009_lc2_add_two_numbers/) | [Video](https://www.youtube.com/watch?v=5Vg8x9LAHMU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=9) | [ ] |
| 10 | 1 | [1. Two Sum](problems/010_lc1_two_sum/) | [Video](https://www.youtube.com/watch?v=IO_WOjr_xy8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=10) | [ ] |
| 11 | 121 | [121. Best Time to Buy and Sell Stock](problems/011_lc121_best_time_to_buy_and_sell_stock/) | [Video](https://www.youtube.com/watch?v=OZUlgbccn5A&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=11) | [ ] |
| 12 | 238 | [238. Product of Array Except Self](problems/012_lc238_product_of_array_except_self/) | [Video](https://www.youtube.com/watch?v=HpjJ_527c9U&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=12) | [ ] |
| 13 | 283 | [283. Move Zeroes](problems/013_lc283_move_zeroes/) | [Video](https://www.youtube.com/watch?v=jLBMVvJlYDQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=13) | [ ] |
| 14 | 189 | [189. Rotate Array](problems/014_lc189_rotate_array/) | [Video](https://www.youtube.com/watch?v=932PMJ0Fmv8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=14) | [ ] |
| 15 | 88 | [88. Merge Sorted Array](problems/015_lc88_merge_sorted_array/) | [Video](https://www.youtube.com/watch?v=czMCw3jH_00&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=15) | [ ] |
| 16 | 26 | [26. Remove Duplicates from Sorted Array](problems/016_lc26_remove_duplicates_from_sorted_array/) | [Video](https://www.youtube.com/watch?v=dr7uOESuMSo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=16) | [ ] |
| 17 | 14 | [14. Longest Common Prefix](problems/017_lc14_longest_common_prefix/) | [Video](https://www.youtube.com/watch?v=LlI04FmXpxo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=17) | [ ] |
| 18 | 347 | [347. Top K Frequent Elements](problems/018_lc347_top_k_frequent_elements/) | [Video](https://www.youtube.com/watch?v=W6unzLgrhLI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=18) | [ ] |
| 19 | 53 | [53. Maximum Subarray](problems/019_lc53_maximum_subarray/) | [Video](https://www.youtube.com/watch?v=SBUbMdRPrVk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=19) | [ ] |
| 20 | 242 | [242. Valid Anagram](problems/020_lc242_valid_anagram/) | [Video](https://www.youtube.com/watch?v=Qr3dlRR7dQQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=20) | [ ] |
| 21 | 49 | [49. Group Anagrams](problems/021_lc49_group_anagrams/) | [Video](https://www.youtube.com/watch?v=WfnduWD0t4o&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=21) | [ ] |
| 22 | 167 | [167. Two Sum II - Input Array Is Sorted](problems/022_lc167_two_sum_ii/) | [Video](https://www.youtube.com/watch?v=mK_6O0xPr50&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=22) | [ ] |
| 23 | 202 | [202. Happy Number](problems/023_lc202_happy_number/) | [Video](https://www.youtube.com/watch?v=FqqHq_iHLQ4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=23) | [ ] |
| 24 | 54 | [54. Spiral Matrix](problems/024_lc54_spiral_matrix/) | [Video](https://www.youtube.com/watch?v=YP3Ea7ZK4ug&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=24) | [ ] |
| 25 | 59 | [59. Spiral Matrix II](problems/025_lc59_spiral_matrix_ii/) | [Video](https://www.youtube.com/watch?v=5ai4LOYJbus&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=25) | [ ] |
| 26 | 560 | [560. Subarray Sum Equals K](problems/026_lc560_subarray_sum_equals_k/) | [Video](https://www.youtube.com/watch?v=WpHt8KW02jg&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=26) | [ ] |
| 27 | 128 | [128. Longest Consecutive Sequence](problems/027_lc128_longest_consecutive_sequence/) | [Video](https://www.youtube.com/watch?v=AMX0jh3sVLk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=27) | [ ] |
| 28 | 75 | [75. Sort Colors](problems/028_lc75_sort_colors/) | [Video](https://www.youtube.com/watch?v=ArrzN7ZJlWQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=28) | [ ] |
| 29 | 11 | [11. Container With Most Water](problems/029_lc11_container_with_most_water/) | [Video](https://www.youtube.com/watch?v=MHtXnP31u5I&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=29) | [ ] |
| 30 | 15 | [15. 3Sum](problems/030_lc15_3sum/) | [Video](https://www.youtube.com/watch?v=sg_rzLWP5dk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=30) | [ ] |
| 31 | 3 | [3. Longest Substring Without Repeating Characters](problems/031_lc3_longest_substring_without_repeating_characters/) | [Video](https://www.youtube.com/watch?v=VyUwgG40p-0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=31) | [ ] |
| 32 | 76 | [76. Minimum Window Substring](problems/032_lc76_minimum_window_substring/) | [Video](https://www.youtube.com/watch?v=yBcUf0jwpj8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=32) | [ ] |
| 33 | 424 | [424. Longest Repeating Character Replacement](problems/033_lc424_longest_repeating_character_replacement/) | [Video](https://www.youtube.com/watch?v=HLO6GSYoSdw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=33) | [ ] |
| 34 | 567 | [567. Permutation in String](problems/034_lc567_permutation_in_string/) | [Video](https://www.youtube.com/watch?v=tpUs8FnDyPo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=34) | [ ] |
| 35 | 438 | [438. Find All Anagrams in a String](problems/035_lc438_find_all_anagrams_in_a_string/) | [Video](https://www.youtube.com/watch?v=Q4TrcU6SBR0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=35) | [ ] |
| 36 | 42 | [42. Trapping Rain Water](problems/036_lc42_trapping_rain_water/) | [Video](https://www.youtube.com/watch?v=8oaveMUNlS8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=36) | [ ] |
| 37 | 239 | [239. Sliding Window Maximum](problems/037_lc239_sliding_window_maximum/) | [Video](https://www.youtube.com/watch?v=OYXdNh70sUE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=37) | [ ] |
| 38 | 34 | [34. Find First and Last Position of Element in Sorted Array](problems/038_lc34_first_and_last_position_of_element_in_sorted_array/) | [Video](https://www.youtube.com/watch?v=J7ySy5UGs1w&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=38) | [ ] |
| 39 | 33 | [33. Search in Rotated Sorted Array](problems/039_lc33_search_in_rotated_sorted_array/) | [Video](https://www.youtube.com/watch?v=CXh6_213tFs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=39) | [ ] |
| 40 | 74 | [74. Search a 2D Matrix](problems/040_lc74_search_a_2d_matrix/) | [Video](https://www.youtube.com/watch?v=Gw83rXNEgio&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=40) | [ ] |
| 41 | 287 | [287. Find the Duplicate Number](problems/041_lc287_find_the_duplicate_number/) | [Video](https://www.youtube.com/watch?v=THalFVJ_3Io&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=41) | [x] |
| 42 | 56 | [56. Merge Intervals](problems/042_lc56_merge_intervals/) | [Video](https://www.youtube.com/watch?v=yrGJLhg5fNo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=42) | [x] |
| 43 | 215 | [215. Kth Largest Element in an Array](problems/043_lc215_kth_largest_element_in_an_array/) | [Video](https://www.youtube.com/watch?v=WIdhYsfskX0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=43) | [ ] |
| 44 | 406 | [406. Queue Reconstruction by Height](problems/044_lc406_queue_reconstruction_by_height/) | [Video](https://www.youtube.com/watch?v=Xt8XCFpS00U&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=44) | [ ] |
| 45 | 4 | [4. Median of Two Sorted Arrays](problems/045_lc4_median_of_two_sorted_arrays/) | [Video](https://www.youtube.com/watch?v=eUvfNcHhi5o&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=45) | [ ] |
| 46 | 23 | [23. Merge k Sorted Lists](problems/046_lc23_merge_k_sorted_lists/) | [Video](https://www.youtube.com/watch?v=zEP5B4CM6ac&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=46) | [ ] |
| 47 | 146 | [146. LRU Cache](problems/047_lc146_lru_cache/) | [Video](https://www.youtube.com/watch?v=Eb9IUMuiwYc&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=47) | [ ] |
| 48 | 20 | [20. Valid Parentheses](problems/048_lc20_valid_parentheses/) | [Video](https://www.youtube.com/watch?v=ZWCA2nin6FU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=48) | [ ] |
| 49 | 155 | [155. Min Stack](problems/049_lc155_min_stack/) | [Video](https://www.youtube.com/watch?v=6Q0JCbUtJZk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=49) | [ ] |
| 50 | 70 | [70. Climbing Stairs](problems/050_lc70_climbing_stairs/) | [Video](https://www.youtube.com/watch?v=CYITOIo0LnQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=50) | [ ] |
| 51 | 198 | [198. House Robber](problems/051_lc198_house_robber/) | [Video](https://www.youtube.com/watch?v=r-ib63mhrNM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=51) | [ ] |
| 52 | 53 | [53. Maximum Subarray (Dynamic Programming)](problems/052_lc53_maximum_subarray_dp/) | [Video](https://www.youtube.com/watch?v=nW9RyaEVFyE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=52) | [ ] |
| 53 | 322 | [322. Coin Change](problems/053_lc322_coin_change/) | [Video](https://www.youtube.com/watch?v=Z6fauIHQiUk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=53) | [ ] |
| 54 | 1143 | [1143. Longest Common Subsequence](problems/054_lc1143_longest_common_subsequence/) | [Video](https://www.youtube.com/watch?v=7uQ1Lehw7_k&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=54) | [ ] |
| 55 | 72 | [72. Edit Distance](problems/055_lc72_edit_distance/) | [Video](https://www.youtube.com/watch?v=c3KYnQ-VEhs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=55) | [ ] |
| 56 | 394 | [394. Decode String](problems/056_lc394_decode_string/) | [Video](https://www.youtube.com/watch?v=8TUUX3xswf4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=56) | [ ] |
| 57 | 739 | [739. Daily Temperatures (Part 1 Algorithm)](problems/057_lc739_daily_temperatures_part1/) | [Video](https://www.youtube.com/watch?v=E1zpVHxcDNw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=57) | [ ] |
| 58 | 739 | [739. Daily Temperatures (Part 2 Demo)](problems/058_lc739_daily_temperatures_part2/) | [Video](https://www.youtube.com/watch?v=YLi5D20slDE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=58) | [ ] |
| 59 | 32 | [32. Longest Valid Parentheses](problems/059_lc32_longest_valid_parentheses/) | [Video](https://www.youtube.com/watch?v=gEAYZReQnmI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=59) | [ ] |
| 60 | 84 | [84. Largest Rectangle in Histogram (Part 1 Algorithm)](problems/060_lc84_largest_rectangle_in_histogram_part1/) | [Video](https://www.youtube.com/watch?v=NB8XexOz5rw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=60) | [ ] |
| 61 | 84 | [84. Largest Rectangle in Histogram (Part 2 Demo)](problems/061_lc84_largest_rectangle_in_histogram_part2/) | [Video](https://www.youtube.com/watch?v=71H1-VYMUwM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=61) | [ ] |
| 62 | 85 | [85. Maximal Rectangle](problems/062_lc85_maximal_rectangle/) | [Video](https://www.youtube.com/watch?v=UvABHdvtB9A&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=62) | [ ] |
| 63 | 94 | [94. Binary Tree Inorder Traversal](problems/063_lc94_binary_tree_inorder_traversal/) | [Video](https://www.youtube.com/watch?v=hWbFcP8t2eY&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=63) | [ ] |
| 64 | 104 | [104. Maximum Depth of Binary Tree](problems/064_lc104_maximum_depth_of_binary_tree/) | [Video](https://www.youtube.com/watch?v=MR4lWmHnEFM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=64) | [ ] |
| 65 | 226 | [226. Invert Binary Tree](problems/065_lc226_invert_binary_tree/) | [Video](https://www.youtube.com/watch?v=OHBwpBce3xc&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=65) | [ ] |
| 66 | 101 | [101. Symmetric Tree](problems/066_lc101_symmetric_tree/) | [Video](https://www.youtube.com/watch?v=wQgXO4xmwy0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=66) | [ ] |
| 67 | 543 | [543. Diameter of Binary Tree](problems/067_lc543_diameter_of_binary_tree/) | [Video](https://www.youtube.com/watch?v=xaNeMbtEmY4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=67) | [ ] |
| 68 | 617 | [617. Merge Two Binary Trees](problems/068_lc617_merge_two_binary_trees/) | [Video](https://www.youtube.com/watch?v=So4ZBzdyL3I&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=68) | [ ] |
| 69 | 102 | [102. Binary Tree Level Order Traversal](problems/069_lc102_binary_tree_level_order_traversal/) | [Video](https://www.youtube.com/watch?v=72lrZYE-CP8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=69) | [ ] |
| 70 | 236 | [236. Lowest Common Ancestor of a Binary Tree](problems/070_lc236_lowest_common_ancestor_of_a_binary_tree/) | [Video](https://www.youtube.com/watch?v=BTBdGf0WbN8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=70) | [ ] |
| 71 | 114 | [114. Flatten Binary Tree to Linked List](problems/071_lc114_flatten_binary_tree_to_linked_list/) | [Video](https://www.youtube.com/watch?v=tS0eD3awNIs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=71) | [ ] |
| 72 | 105 | [105. Construct Binary Tree from Preorder and Inorder Traversal](problems/072_lc105_construct_binary_tree_from_preorder_and_inorder_traversal/) | [Video](https://www.youtube.com/watch?v=bawqvMM7-qA&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=72) | [ ] |
| 73 | 96 | [96. Unique Binary Search Trees](problems/073_lc96_unique_binary_search_trees/) | [Video](https://www.youtube.com/watch?v=QJTbwVhNTHw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=73) | [ ] |
