public class Solution {
    public bool IsAnagram(string s, string t) {
        if (s.Length != t.Length)
        {
            return false;
        }

        
        Dictionary<char, int> shash = new Dictionary<char, int>();

        
        for (int i = 0; i < s.Length; i++){
            shash[s[i]] = shash.GetValueOrDefault(s[i], 0) + 1;
            shash[t[i]] = shash.GetValueOrDefault(t[i], 0) - 1;

        }
        foreach(var x in shash.Keys){
            if (shash[x] != 0){
                return false;
            }
        }
        return true;
    }
}
