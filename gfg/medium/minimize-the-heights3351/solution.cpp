class Solution {
  public:
    int getMinDiff(vector<int> &arr, int k) {
        int n = arr.size();
        if (n == 1) return 0;

        sort(arr.begin(), arr.end());

        int ans = arr[n - 1] - arr[0];

        for (int i = 1; i < n; i++) {
            // Height cannot be negative after decreasing by k
            if (arr[i] - k < 0) continue;

            int minH = min(arr[0] + k, arr[i] - k);
            int maxH = max(arr[i - 1] + k, arr[n - 1] - k);

            ans = min(ans, maxH - minH);
        }

        return ans;
    }
};
