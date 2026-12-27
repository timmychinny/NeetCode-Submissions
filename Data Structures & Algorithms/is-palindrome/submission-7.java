class Solution {
    public boolean isPalindrome(String s) {
        int l = 0, r = s.length() - 1;

        while (l < r) {
            while (l < r && !Character.isLetterOrDigit(s.charAt(l))) {
                l++;
            }
            while (r > l && !Character.isLetterOrDigit(s.charAt(r))) {
                r--;
            }
            char charL = Character.toLowerCase(s.charAt(l));
            char charR = Character.toLowerCase(s.charAt(r));
            if (charL != charR) {
                return false;
            }
            l++;
            r--;
        }
        return true;
    }
}