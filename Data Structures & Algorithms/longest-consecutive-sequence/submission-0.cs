public class Solution {
    public int LongestConsecutive(int[] nums) {
        if (nums.Length == 0) return nums.Length;
        var set = new HashSet<int>(nums);
        int maxLength = 1;

        foreach (int num in set){
            if (!set.Contains(num-1)){
                int current = num;
                int len = 1;

                while (set.Contains(current+1)){
                    current++;
                    len++;
                }
                maxLength = Math.Max(maxLength, len);

            }
        }

        return maxLength;
    }
}
