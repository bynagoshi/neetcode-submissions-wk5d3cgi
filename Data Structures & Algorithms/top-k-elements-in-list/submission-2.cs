public class Solution {
    public int[] TopKFrequent(int[] nums, int k) {
        var res = new Dictionary<int, int>();
        //var sorted = nums.Sort();
        var maximum = new List<int>[nums.Length + 1];

        for (int x = 0; x < maximum.Length; x++){
            maximum[x] = new List<int>();
        }

        for (int i = 0; i < nums.Length; i++){
            if (!res.ContainsKey(nums[i])){
                res[nums[i]] = 1;
            } else {
                res[nums[i]] += 1;
            }
        }
        foreach (var key in res.Keys){
            maximum[res[key]].Add(key);
        }

        int[] output = new int[k];
        int index = 0;
        for (int j = maximum.Length - 1; j > 0; j--){
            foreach(int n in maximum[j]){
                output[index++] = n;
                
                if (index == k){
                    return output;
                }
            }
        }
        return output;

    }
}
