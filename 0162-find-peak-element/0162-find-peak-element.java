class Solution {
    public int findPeakElement(int[] nums) {
        int max = nums[0];
        int cnt = 0;
        for(int i=0;i<nums.length;i++){
            if(nums[i] > max){
                  max = nums[i];
                  cnt  = i;
            }
        }
        return cnt;
    }
}