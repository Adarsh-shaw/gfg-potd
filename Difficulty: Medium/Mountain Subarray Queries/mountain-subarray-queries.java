import java.util.ArrayList;

class Solution {
    public ArrayList<Boolean> processQueries(int[] arr, int[][] queries) {
        int n = arr.length;
        ArrayList<Boolean> result = new ArrayList<>();
        
        // left[i] stores the index of the last element 
        // that is smaller than or equal to arr[i] while going left
        int[] left = new int[n];
        left[0] = 0;
        for (int i = 1; i < n; i++) {
            if (arr[i] <= arr[i - 1]) {
                left[i] = left[i - 1];
            } else {
                left[i] = i;
            }
        }
        
        // right[i] stores the index of the last element 
        // that is smaller than or equal to arr[i] while going right
        int[] right = new int[n];
        right[n - 1] = n - 1;
        for (int i = n - 2; i >= 0; i--) {
            if (arr[i] <= arr[i + 1]) {
                right[i] = right[i + 1];
            } else {
                right[i] = i;
            }
        }
        
        // Process each query in O(1) time
        for (int[] query : queries) {
            int L = query[0];
            int R = query[1];
            
            // If the maximum increasing reach from L meets or overlaps 
            // with the maximum increasing reach from R going backwards,
            // they share a valid peak point 'k'.
            if (right[L] >= left[R]) {
                result.add(true);
            } else {
                result.add(false);
            }
        }
        
        return result;
    }
}
