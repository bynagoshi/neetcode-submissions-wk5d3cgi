public class Solution {
    public int[] ProductExceptSelf(int[] nums) {
        if (nums.Length == 0){return new int[]{};}

        int[] products = new int[nums.Length];

        for (int x = 0; x < products.Length; x++){
            products[x] = 1;
        }

        for (int i = 0; i < nums.Length; i++){
            for (int j = 0; j < nums.Length; j++){
                if (j == i){
                    continue;
                }
                products[j] = products[j] * nums[i];
            }
        }
        return products;
    }
}
