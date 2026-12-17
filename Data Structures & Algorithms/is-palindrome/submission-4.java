class Solution {
    public boolean isPalindrome(String s) {
        String stripped = "";
        for (int i = 0; i < s.length(); i++) {
            if (Character.isLetterOrDigit(s.charAt(i))) {
                stripped += Character.toLowerCase(s.charAt(i));
                }
            }    
        return new StringBuilder(stripped).reverse().toString().equals(stripped);
    }
}
