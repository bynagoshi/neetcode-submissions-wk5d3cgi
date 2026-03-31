public class Solution {
    public bool hasDuplicate(int[] nums) {
        HashSet<int> appeared = new HashSet<int>();

        foreach (int x in nums)
        {
            if (appeared.Contains(x))
            {
                return true;    
            }
            appeared.Add(x);
        }
        return false;
    }
}