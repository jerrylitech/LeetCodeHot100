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

| # | Problem | Video | Done |
|:---:|---|:---:|:---:|
| [01](problems/001_lc206_reverse_linked_list/) | [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | [Video](https://www.youtube.com/watch?v=uyTL80yvTrw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=1) | [ ] |
| [02](problems/002_lc876_middle_of_the_linked_list/) | [876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | [Video](https://www.youtube.com/watch?v=cNmoyOW3MH0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=2) | [ ] |
| [03](problems/003_lc141_linked_list_cycle/) | [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | [Video](https://www.youtube.com/watch?v=bdXonPHE4f4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=3) | [ ] |
| [04](problems/004_lc142_linked_list_cycle_ii/) | [142. Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | [Video](https://www.youtube.com/watch?v=qgXYgkeEXg8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=4) | [ ] |
| [05](problems/005_lc19_remove_nth_node_from_end_of_list/) | [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | [Video](https://www.youtube.com/watch?v=bkYk0yWi6zo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=5) | [ ] |
| [06](problems/006_lc21_merge_two_sorted_lists/) | [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | [Video](https://www.youtube.com/watch?v=B386RYrcHCI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=6) | [ ] |
| [07](problems/007_lc160_intersection_of_two_linked_lists/) | [160. Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | [Video](https://www.youtube.com/watch?v=WjK-_KN0_Ck&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=7) | [ ] |
| [08](problems/008_lc148_sort_list/) | [148. Sort List](https://leetcode.com/problems/sort-list/) | [Video](https://www.youtube.com/watch?v=USyuCNeCxKU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=8) | [ ] |
| [09](problems/009_lc2_add_two_numbers/) | [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | [Video](https://www.youtube.com/watch?v=5Vg8x9LAHMU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=9) | [ ] |
| [10](problems/010_lc1_two_sum/) | [1. Two Sum](https://leetcode.com/problems/two-sum/) | [Video](https://www.youtube.com/watch?v=IO_WOjr_xy8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=10) | [ ] |
| [11](problems/011_lc121_best_time_to_buy_and_sell_stock/) | [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | [Video](https://www.youtube.com/watch?v=OZUlgbccn5A&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=11) | [ ] |
| [12](problems/012_lc238_product_of_array_except_self/) | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | [Video](https://www.youtube.com/watch?v=HpjJ_527c9U&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=12) | [ ] |
| [13](problems/013_lc283_move_zeroes/) | [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | [Video](https://www.youtube.com/watch?v=jLBMVvJlYDQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=13) | [ ] |
| [14](problems/014_lc189_rotate_array/) | [189. Rotate Array](https://leetcode.com/problems/rotate-array/) | [Video](https://www.youtube.com/watch?v=932PMJ0Fmv8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=14) | [ ] |
| [15](problems/015_lc88_merge_sorted_array/) | [88. Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | [Video](https://www.youtube.com/watch?v=czMCw3jH_00&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=15) | [ ] |
| [16](problems/016_lc26_remove_duplicates_from_sorted_array/) | [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | [Video](https://www.youtube.com/watch?v=dr7uOESuMSo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=16) | [ ] |
| [17](problems/017_lc14_longest_common_prefix/) | [14. Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | [Video](https://www.youtube.com/watch?v=LlI04FmXpxo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=17) | [ ] |
| [18](problems/018_lc347_top_k_frequent_elements/) | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | [Video](https://www.youtube.com/watch?v=W6unzLgrhLI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=18) | [ ] |
| [19](problems/019_lc53_maximum_subarray/) | [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | [Video](https://www.youtube.com/watch?v=SBUbMdRPrVk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=19) | [ ] |
| [20](problems/020_lc242_valid_anagram/) | [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) | [Video](https://www.youtube.com/watch?v=Qr3dlRR7dQQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=20) | [ ] |
| [21](problems/021_lc49_group_anagrams/) | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | [Video](https://www.youtube.com/watch?v=WfnduWD0t4o&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=21) | [ ] |
| [22](problems/022_lc167_two_sum_ii/) | [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | [Video](https://www.youtube.com/watch?v=mK_6O0xPr50&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=22) | [ ] |
| [23](problems/023_lc202_happy_number/) | [202. Happy Number](https://leetcode.com/problems/happy-number/) | [Video](https://www.youtube.com/watch?v=FqqHq_iHLQ4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=23) | [ ] |
| [24](problems/024_lc54_spiral_matrix/) | [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | [Video](https://www.youtube.com/watch?v=YP3Ea7ZK4ug&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=24) | [ ] |
| [25](problems/025_lc59_spiral_matrix_ii/) | [59. Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | [Video](https://www.youtube.com/watch?v=5ai4LOYJbus&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=25) | [ ] |
| [26](problems/026_lc560_subarray_sum_equals_k/) | [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | [Video](https://www.youtube.com/watch?v=WpHt8KW02jg&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=26) | [ ] |
| [27](problems/027_lc128_longest_consecutive_sequence/) | [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | [Video](https://www.youtube.com/watch?v=AMX0jh3sVLk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=27) | [ ] |
| [28](problems/028_lc75_sort_colors/) | [75. Sort Colors](https://leetcode.com/problems/sort-colors/) | [Video](https://www.youtube.com/watch?v=ArrzN7ZJlWQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=28) | [ ] |
| [29](problems/029_lc11_container_with_most_water/) | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | [Video](https://www.youtube.com/watch?v=MHtXnP31u5I&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=29) | [ ] |
| [30](problems/030_lc15_3sum/) | [15. 3Sum](https://leetcode.com/problems/3sum/) | [Video](https://www.youtube.com/watch?v=sg_rzLWP5dk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=30) | [ ] |
| [31](problems/031_lc3_longest_substring_without_repeating_characters/) | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | [Video](https://www.youtube.com/watch?v=VyUwgG40p-0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=31) | [ ] |
| [32](problems/032_lc76_minimum_window_substring/) | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | [Video](https://www.youtube.com/watch?v=yBcUf0jwpj8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=32) | [ ] |
| [33](problems/033_lc424_longest_repeating_character_replacement/) | [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | [Video](https://www.youtube.com/watch?v=HLO6GSYoSdw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=33) | [ ] |
| [34](problems/034_lc567_permutation_in_string/) | [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) | [Video](https://www.youtube.com/watch?v=tpUs8FnDyPo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=34) | [ ] |
| [35](problems/035_lc438_find_all_anagrams_in_a_string/) | [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | [Video](https://www.youtube.com/watch?v=Q4TrcU6SBR0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=35) | [ ] |
| [36](problems/036_lc42_trapping_rain_water/) | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | [Video](https://www.youtube.com/watch?v=8oaveMUNlS8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=36) | [ ] |
| [37](problems/037_lc239_sliding_window_maximum/) | [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | [Video](https://www.youtube.com/watch?v=OYXdNh70sUE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=37) | [ ] |
| [38](problems/038_lc34_first_and_last_position_of_element_in_sorted_array/) | [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | [Video](https://www.youtube.com/watch?v=J7ySy5UGs1w&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=38) | [ ] |
| [39](problems/039_lc33_search_in_rotated_sorted_array/) | [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | [Video](https://www.youtube.com/watch?v=CXh6_213tFs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=39) | [ ] |
| [40](problems/040_lc74_search_a_2d_matrix/) | [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | [Video](https://www.youtube.com/watch?v=Gw83rXNEgio&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=40) | [x] |
| [41](problems/041_lc287_find_the_duplicate_number/) | [287. Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | [Video](https://www.youtube.com/watch?v=THalFVJ_3Io&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=41) | [x] |
| [42](problems/042_lc56_merge_intervals/) | [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) | [Video](https://www.youtube.com/watch?v=yrGJLhg5fNo&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=42) | [x] |
| [43](problems/043_lc215_kth_largest_element_in_an_array/) | [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | [Video](https://www.youtube.com/watch?v=WIdhYsfskX0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=43) | [x] |
| [44](problems/044_lc406_queue_reconstruction_by_height/) | [406. Queue Reconstruction by Height](https://leetcode.com/problems/queue-reconstruction-by-height/) | [Video](https://www.youtube.com/watch?v=Xt8XCFpS00U&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=44) | [x] |
| [45](problems/045_lc4_median_of_two_sorted_arrays/) | [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | [Video](https://www.youtube.com/watch?v=eUvfNcHhi5o&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=45) | [x] |
| [46](problems/046_lc23_merge_k_sorted_lists/) | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | [Video](https://www.youtube.com/watch?v=zEP5B4CM6ac&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=46) | [x] |
| [47](problems/047_lc146_lru_cache/) | [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | [Video](https://www.youtube.com/watch?v=Eb9IUMuiwYc&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=47) | [x] |
| [48](problems/048_lc20_valid_parentheses/) | [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | [Video](https://www.youtube.com/watch?v=ZWCA2nin6FU&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=48) | [x] |
| [49](problems/049_lc155_min_stack/) | [155. Min Stack](https://leetcode.com/problems/min-stack/) | [Video](https://www.youtube.com/watch?v=6Q0JCbUtJZk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=49) | [x] |
| [50](problems/050_lc70_climbing_stairs/) | [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | [Video](https://www.youtube.com/watch?v=CYITOIo0LnQ&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=50) | [x] |
| [51](problems/051_lc198_house_robber/) | [198. House Robber](https://leetcode.com/problems/house-robber/) | [Video](https://www.youtube.com/watch?v=r-ib63mhrNM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=51) | [ ] |
| [52](problems/052_lc53_maximum_subarray_dp/) | [53. Maximum Subarray (Dynamic Programming)](https://leetcode.com/problems/maximum-subarray/) | [Video](https://www.youtube.com/watch?v=nW9RyaEVFyE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=52) | [ ] |
| [53](problems/053_lc322_coin_change/) | [322. Coin Change](https://leetcode.com/problems/coin-change/) | [Video](https://www.youtube.com/watch?v=Z6fauIHQiUk&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=53) | [ ] |
| [54](problems/054_lc1143_longest_common_subsequence/) | [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | [Video](https://www.youtube.com/watch?v=7uQ1Lehw7_k&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=54) | [ ] |
| [55](problems/055_lc72_edit_distance/) | [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | [Video](https://www.youtube.com/watch?v=c3KYnQ-VEhs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=55) | [ ] |
| [56](problems/056_lc394_decode_string/) | [394. Decode String](https://leetcode.com/problems/decode-string/) | [Video](https://www.youtube.com/watch?v=8TUUX3xswf4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=56) | [ ] |
| [57](problems/057_lc739_daily_temperatures_part1/) | [739. Daily Temperatures (Part 1 Algorithm)](https://leetcode.com/problems/daily-temperatures/) | [Video](https://www.youtube.com/watch?v=E1zpVHxcDNw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=57) | [ ] |
| [58](problems/058_lc739_daily_temperatures_part2/) | [739. Daily Temperatures (Part 2 Demo)](https://leetcode.com/problems/daily-temperatures/) | [Video](https://www.youtube.com/watch?v=YLi5D20slDE&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=58) | [ ] |
| [59](problems/059_lc32_longest_valid_parentheses/) | [32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | [Video](https://www.youtube.com/watch?v=gEAYZReQnmI&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=59) | [ ] |
| [60](problems/060_lc84_largest_rectangle_in_histogram_part1/) | [84. Largest Rectangle in Histogram (Part 1 Algorithm)](https://leetcode.com/problems/largest-rectangle-in-histogram/) | [Video](https://www.youtube.com/watch?v=NB8XexOz5rw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=60) | [ ] |
| [61](problems/061_lc84_largest_rectangle_in_histogram_part2/) | [84. Largest Rectangle in Histogram (Part 2 Demo)](https://leetcode.com/problems/largest-rectangle-in-histogram/) | [Video](https://www.youtube.com/watch?v=71H1-VYMUwM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=61) | [ ] |
| [62](problems/062_lc85_maximal_rectangle/) | [85. Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | [Video](https://www.youtube.com/watch?v=UvABHdvtB9A&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=62) | [ ] |
| [63](problems/063_lc94_binary_tree_inorder_traversal/) | [94. Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | [Video](https://www.youtube.com/watch?v=hWbFcP8t2eY&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=63) | [ ] |
| [64](problems/064_lc104_maximum_depth_of_binary_tree/) | [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | [Video](https://www.youtube.com/watch?v=MR4lWmHnEFM&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=64) | [ ] |
| [65](problems/065_lc226_invert_binary_tree/) | [226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | [Video](https://www.youtube.com/watch?v=OHBwpBce3xc&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=65) | [ ] |
| [66](problems/066_lc101_symmetric_tree/) | [101. Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | [Video](https://www.youtube.com/watch?v=wQgXO4xmwy0&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=66) | [ ] |
| [67](problems/067_lc543_diameter_of_binary_tree/) | [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | [Video](https://www.youtube.com/watch?v=xaNeMbtEmY4&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=67) | [ ] |
| [68](problems/068_lc617_merge_two_binary_trees/) | [617. Merge Two Binary Trees](https://leetcode.com/problems/merge-two-binary-trees/) | [Video](https://www.youtube.com/watch?v=So4ZBzdyL3I&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=68) | [ ] |
| [69](problems/069_lc102_binary_tree_level_order_traversal/) | [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | [Video](https://www.youtube.com/watch?v=72lrZYE-CP8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=69) | [ ] |
| [70](problems/070_lc236_lowest_common_ancestor_of_a_binary_tree/) | [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | [Video](https://www.youtube.com/watch?v=BTBdGf0WbN8&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=70) | [ ] |
| [71](problems/071_lc114_flatten_binary_tree_to_linked_list/) | [114. Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | [Video](https://www.youtube.com/watch?v=tS0eD3awNIs&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=71) | [ ] |
| [72](problems/072_lc105_construct_binary_tree_from_preorder_and_inorder_traversal/) | [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | [Video](https://www.youtube.com/watch?v=bawqvMM7-qA&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=72) | [ ] |
| [73](problems/073_lc96_unique_binary_search_trees/) | [96. Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | [Video](https://www.youtube.com/watch?v=QJTbwVhNTHw&list=PLZ1XikRjVdB7s17J1qLwi1e-CZcs9OLO4&index=73) | [ ] |
