class Solution {
    public int countWays(int n, int sum) {
        // Return -1 if the sum is mathematically impossible
        if (sum < 1 || sum > 9 * n) {
            return -1;
        }

        // dp[i][j] stores the count of i-digit numbers with digit sum j
        int[][] dp = new int[n + 1][sum + 1];

        // Base case: For a 1-digit number, the first digit must be 1-9
        for (int d = 1; d <= 9; d++) {
            if (d <= sum) {
                dp[1][d] = 1;
            }
        }

        // Fill the DP table for lengths 2 up to n
        for (int i = 2; i <= n; i++) {
            for (int j = 1; j <= sum; j++) {
                // The current digit can be 0 to 9
                for (int d = 0; d <= 9; d++) {
                    if (j - d >= 1) {
                        dp[i][j] += dp[i - 1][j - d];
                    }
                }
            }
        }

        // If no numbers were found, return -1
        return dp[n][sum] > 0 ? dp[n][sum] : -1;
    }
}
