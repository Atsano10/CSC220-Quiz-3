<h1 align="center">QUIZ 4: DYNAMIC PROGRAMMING</h1>

<p align="center">
  <b>LeetCode Interview Prep</b><br>
  <b>CSC 22000-P: Algorithms</b> • Fall 2026 • December 8, 2026
</p>
<p align="center">
  <b>Contributors:</b> Apostolos Tsano, Junyu Chen, Haoyang Liang
</p>

---

## Instructions

1. Form groups of 3–4.
2. Choose **one** question from the list below and solve it together.
3. Your solution must pass all test cases on LeetCode.
4. At the end, one person from each team presents the solution: walk through the code and explain its time and space complexity directly from the code.
5. Be ready to state the DP recurrence (what each table entry means) and the base cases.
6. Create a **new GitHub repository**, push your code, and submit the repository link on Brightspace.

---

## Questions

### Problem 1: Unique Paths (LeetCode #62)

**Problem Statement:** A robot starts at the top-left corner of an `m x n` grid and can only move right or down. Return the number of unique paths to the bottom-right corner.

**Link:** https://leetcode.com/problems/unique-paths/

- **DP Entry:** `dp[i][j]` = number of unique paths to reach cell `(i, j)`
- **Recurrence:** `dp[i][j] = dp[i-1][j] + dp[i][j-1]`
- **Base Cases:** `dp[0][j] = 1` and `dp[i][0] = 1` (only one way along the first row/column)
- **Time Complexity:** O(m · n)
- **Space Complexity:** O(m · n) (can be reduced to O(n) with a 1D array)

---

## Presentation

- One person from the group presents the solution.
- **Walk through the code** line by line.
- **Explain time and space complexity** directly from the code.
- **State the DP recurrence** (what each table entry means) and the **base cases**.

---

## Submission

- Code passes all LeetCode test cases.
- Code pushed to a **new GitHub repository**.
- Repository link submitted on **Brightspace**.

* Used AI for formatting the readme using markdown and simple html code.
