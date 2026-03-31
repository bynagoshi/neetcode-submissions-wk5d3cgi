public class Solution {

    public string Encode(IList<string> strs) {
        if (strs.Count == 0) return "";
        List<int> sizes = new List<int>();
        string fullString = "";
        foreach (string s in strs) {
            sizes.Add(s.Length);
        }
        foreach (int sz in sizes){
            fullString += sz.ToString() +',';
        }

        fullString += '#';
        Console.WriteLine(fullString);
        foreach(string s in strs) {
            fullString += s;
        }
        Console.WriteLine(fullString);
        
        return fullString;
    }

    public List<string> Decode(string s) {
        if (s == ""){ return new List<string>();}
        var sizes = new List<string>();
        var res = new List<string>();
        var substring = "";
        int i = 0;
        while (s[i] != '#'){
            if (s[i] == ','){
                sizes.Add(substring);
                substring = "";
            }
            else{
                substring += s[i];
            }
            i++;
        }
        i++;
        int j;
        int number;
        string newSubstring;
        foreach (string sz in sizes){
            Console.WriteLine(sz);

            newSubstring = "";
            int.TryParse(sz, out number);
            for (j = i; j < number+i; j++){
                newSubstring += s[j];
            }
            Console.WriteLine(newSubstring);
            i = j;
            res.Add(newSubstring);
        }
        return res;
        
   }    
}
