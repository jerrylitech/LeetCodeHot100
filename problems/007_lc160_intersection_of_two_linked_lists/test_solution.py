from pathlib import Path
from typing import List, Optional

import pytest

from .solution import ListNode, Solution


def build_intersected_lists(listA_vals: List[int], listB_vals: List[int], common_vals: List[int]):
    common_nodes = [ListNode(v) for v in common_vals]
    for i in range(len(common_nodes) - 1):
        common_nodes[i].next = common_nodes[i + 1]
    intersection_head = common_nodes[0] if common_nodes else None

    nodesA = [ListNode(v) for v in listA_vals]
    for i in range(len(nodesA) - 1):
        nodesA[i].next = nodesA[i + 1]
    if nodesA:
        nodesA[-1].next = intersection_head
        headA = nodesA[0]
    else:
        headA = intersection_head

    nodesB = [ListNode(v) for v in listB_vals]
    for i in range(len(nodesB) - 1):
        nodesB[i].next = nodesB[i + 1]
    if nodesB:
        nodesB[-1].next = intersection_head
        headB = nodesB[0]
    else:
        headB = intersection_head

    return headA, headB, intersection_head


def test_intersection_found():
    headA, headB, expected = build_intersected_lists([4, 1], [5, 6, 1], [8, 4, 5])
    assert Solution().getIntersectionNode(headA, headB) is expected


def test_no_intersection():
    headA, headB, expected = build_intersected_lists([2, 6, 4], [1, 5], [])
    assert Solution().getIntersectionNode(headA, headB) is None
