class Solution {
    public int trap(int[] height) {
        if (height == null) {
            return 0;
        }

        int total = 0;
        int left = 0, right = height.length - 1;
        int lMax = height[left], rMax = height[right];

        while (left < right) {
            if (lMax < rMax) {
                left++;
                lMax = Math.max(lMax, height[left]);
                total += lMax - height[left];
            } else {
                right--;
                rMax = Math.max(rMax, height[right]);
                total += rMax - height[right];
            }
        }

        return total;
    }
}
