class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        vector<int> ans;
        int counter = 0;
        
        if(nums.size() >= 1 && nums.size() <= 1000){
            for(int i = 0; i < 2; i++){
                for(int ele : nums){
                    ans.push_back(ele);
                }
            }
        }
        return ans;
    }
};