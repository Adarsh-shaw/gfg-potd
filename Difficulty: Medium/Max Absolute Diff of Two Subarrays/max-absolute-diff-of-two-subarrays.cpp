#include <vector>
#include <cmath>
#include <algorithm>
#include <climits>

using namespace std;

class Solution { 
public: 
    int maxDiffSubArrays(vector<int>& arr) { 
        int n = arr.size();
        if (n < 2) return 0;

        vector<int> leftMax(n), leftMin(n);
        vector<int> rightMax(n), rightMin(n);

        // 1. Forward Kadane for Leftside Extremes
        int max_so_far = arr[0], current_max = arr[0];
        int min_so_far = arr[0], current_min = arr[0];
        leftMax[0] = arr[0];
        leftMin[0] = arr[0];

        for (int i = 1; i < n; i++) {
            current_max = max(arr[i], current_max + arr[i]);
            max_so_far = max(max_so_far, current_max);
            leftMax[i] = max_so_far;

            current_min = min(arr[i], current_min + arr[i]);
            min_so_far = min(min_so_far, current_min);
            leftMin[i] = min_so_far;
        }

        // 2. Backward Kadane for Rightside Extremes
        max_so_far = arr[n - 1]; current_max = arr[n - 1];
        min_so_far = arr[n - 1]; current_min = arr[n - 1];
        rightMax[n - 1] = arr[n - 1];
        rightMin[n - 1] = arr[n - 1];

        for (int i = n - 2; i >= 0; i--) {
            current_max = max(arr[i], current_max + arr[i]);
            max_so_far = max(max_so_far, current_max);
            rightMax[i] = max_so_far;

            current_min = min(arr[i], current_min + arr[i]);
            min_so_far = min(min_so_far, current_min);
            rightMin[i] = min_so_far;
        }

        // 3. Maximize difference across all possible non-overlapping splits
        int max_diff = INT_MIN;
        for (int i = 0; i < n - 1; i++) {
            int diff1 = abs(leftMax[i] - rightMin[i + 1]);
            int diff2 = abs(leftMin[i] - rightMax[i + 1]);
            max_diff = max({max_diff, diff1, diff2});
        }

        return max_diff;
    } 
};
