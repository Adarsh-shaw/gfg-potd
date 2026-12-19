class Solution {
    public int longCommSubstr(string s1, string s2) {
        int n = s1.Length;
        int m = s2.Length;
        if (n == 0 || m == 0) return 0;

        // Keep s2 as the shorter string to minimize memory usage
        if (m > n) return longCommSubstr(s2, s1);

        int[] prev = new int[m + 1];
        int[] curr = new int[m + 1];
        int maxLen = 0;

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) {
                    curr[j] = prev[j - 1] + 1;
                    if (curr[j] > maxLen) {
                        maxLen = curr[j];
                    }
                } else {
                    curr[j] = 0;
                }
            }
            int[] temp = prev;
            prev = curr;
            curr = temp;
        }

        return maxLen;
    }
}
