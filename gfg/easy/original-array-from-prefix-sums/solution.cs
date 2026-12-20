using System;
using System.Collections.Generic;

class Solution {
    public List<int> decodeArray(int[] presum) {
        List<int> res = new List<int>(presum.Length);
        res.Add(presum[0]);
        for (int i = 1; i < presum.Length; i++) {
            res.Add(presum[i] - presum[i - 1]);
        }
        return res;
    }
}