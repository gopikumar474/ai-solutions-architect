import java.util.HashMap;
import java.util.Map;
import java.util.Arrays;
import java.util.List;
import java.util.ArrayList;
// |Given:

// nums = [2,7,11,15]
// target = 9

// Return the indices of the two numbers whose sum equals the target.

// Example:

// Input:
// nums = [2,7,11,15]
// target = 9

// Output:
// [0,1]
public class Main {
    public static void main(String[] args) {
        // int[] nums = {2, 7, 11, 15, 2, 9, 12, 4, 6, 8, 10, 14, 16, 18, 20};
        // int target = 14;
        // int[][] allPairs = new int[nums.length][2];
        // HashMap<Integer, Integer> map = new HashMap<>();
        // for (int i=0;i<nums.length;i++) {
        //     int complement = target - nums[i];
        //     if (map.containsKey(complement)) {
        //         allPairs[i] = new int[]{map.get(complement), i};
        //     }
        //     map.put(nums[i], i);
        // }
        // System.out.println("All pairs of indices whose sum equals the target:");
        // for (int i=0;i<allPairs.length;i++) {
        //     if (allPairs[i][0] != 0 || allPairs[i][1] != 0) {
        //         System.out.println("[" + allPairs[i][0] + "," + allPairs[i][1] + "]");
        //     }       
        // }
        // Longest substring withiut repeating characters
        String s = "abcabcbb";
        int left = 0;
        int ans = 0;
        HashMap<Character, Integer> map = new HashMap<>();
        for (int right = 0; right<s.length(); right++) {
            char ch = s.charAt(right);
            if (map.containsKey(ch)) {
                left = Math.max(left, map.get(ch) + 1);
            }
            map.put(ch, right);
            ans = Math.max(ans, right - left + 1);
            
        }
    }
}
