class Solution:
    def trap(self, height: List[int]) -> int:
        # Early return if height is empty
        if not height:
            return 0
        
        left, right = 0, len(height) - 1  # Initialize pointers
        left_max, right_max = height[left], height[right]  # Track max heights from both ends
        total_water = 0  # Initialize total trapped water
        
        while left < right:
            if left_max < right_max:
                left += 1  # Move left pointer to the right
                left_max = max(left_max, height[left])  # Update left_max
                total_water += left_max - height[left]  # Calculate and add trapped water at left
            else:
                right -= 1  # Move right pointer to the left
                right_max = max(right_max, height[right])  # Update right_max
                total_water += right_max - height[right]  # Calculate and add trapped water at right
        
        return total_water  # Return the total trapped water