========================================================================
## Regex
========================================================================
0. Introduced in C++11
1. Test Program
    ```cpp
    #include <iostream>
    #include <regex>
    #include <vector>
    #include <string>
    using namespace std;

    int main()
    {
      regex r("abc");         //exact match
      vector<string> vec {"abv", "abc", "ABC"}; 
      for(const string& str: vec){
          bool match = regex_match(str, r); 
          cout << (match ? "matched" : "not matched") << endl;  
      }
      return 0;
    }
    ```
2. match anything but newline: ```.*```
1. exact matches
    ```cpp
    regex r("abc");         //exact match
    vector<string> vec {"abv", "abc", "ABC"}; // not match, match, not match
    ```
2. Case Insensitive, regex_constants::icase
    ```cpp
    regex r("abc", regex_constants::icase);         //icase = insenstive casing
    vector<string> vec {"abv", "abc", "ABC", "aBC"};    //not match, match, match, match  
    ```
3. Any char but '\n', . (exactly one char)
    ```cpp
    regex r("abc.");         
    vector<string> vec {"abc\n", "abc", "abcd", "abccc"};    //not match, not match (there's gotta be a char), match, not matched
    ```
4. or | 
    ```cpp
    regex r("ab|cd");         // ab or cd
    vector<string> vec { "ab", "cd", "abc"};    //match, match, not match
    ```
5. **Be careful with spaces, they count!**
    ```cpp
    regex r("ab ");         // space must be counted insenstive
    vector<string> vec {"ab"};    // not match, cuz YOU NEED THAT SPACE!
    ```
6. Escape using ```\\``` 
    ```cpp
    regex r("ab\\[");         // 3 chars that are not in [cd]
    vector<string> vec { "ab", "ab["};    //not match, match
    ```
3. operators dependent on number of preceeding chars
4. 0 or 1 preceeding char, ?
    ```cpp
    regex r("abc?");         // ? is [0,1] preceeding char of ?. equivalent to "ab", "abc"
    vector<string> vec {"ab", "abc", "abd", "abcd"};    // match, match, not match, not match (just one char only)
    ```
5. any number of the preceeding char, \*, could be zero
    ```cpp
    regex r("abc*");         // * is [0, inf] of the preceeding char. equivalent to "ab", "abc"
    vector<string> vec {"ab", "abc", "abcc", "abccc", "abcd", "abcdd"};    // match, match, match, match, not match (must be preceeding char), not match
    ```
    - ```\s*``` means any number of white spaces
    - ```.``` is wild card for any character
6. At least 1 preceeding char, +
    ```cpp
    regex r("abc+");         // * is [1, inf] of the preceeding char. equivalent to "ab", "abc"
    vector<string> vec {"ab", "abc", "abcc", "abccc", "abcd", "abcdd"};    // not match, match, match, match, not match (must be preceeding char), not match
    ```
4. scope operators
7. A single char from []
    ```cpp
    regex r("ab[cd]");         // a single char from []
    vector<string> vec {"ab", "abc", "abcc", "abccc", "abcd", "abcdd"};    // not match, match, not match, not match, not match, not match
    ```
8. A range of char
    ```cpp
    regex r("ab[a-z]+");         // [a-z] means anything in a-z
    vector<string> vec { "abcdfaasdfa"};    // match
    ```
5. number of chars using {}
11. Exactly some number of chars
    ```cpp
    regex r("ab[^cd]{3}");         // 3 chars that are not in [cd] 
    vector<string> vec {"abcdc", "abc", "abd", "abeee"};    // not match, not match, not match, match
    ```

12. A range of chars
    ```cpp
    regex r("ab[^cd]{3,5}");         // 3-5 chars that are not in [cd] 
    vector<string> vec { "abeeeeee", "abeee"};    //not match, match
    ```
13. more than some number of chars
    ```cpp
    regex r("ab[^cd]{3,}");         // 3+ chars that are not in [cd] 
    vector<string> vec { "abeeeeee", "abeee"};    //match, match
    ```

6. Composite operators
8. [0, inf] number of chars from []
    ```cpp
    regex r("ab[cd]*");         // [0, inf] number of chars from []
    vector<string> vec {"ab", "abc", "abcc", "abccc", "abcd", "abcdd"};    // match, match, match, match, match, match
    ```
9. [^ ... ] is anything but these chars
    ```cpp
    regex r("ab[^c]");         // [^] is anything but these char
    vector<string> vec {"ab", "abc", "abd"};    // not match, not match, match
    regex r("ab[^cd]");         // ^ is anything but these chars
    vector<string> vec {"ab", "abc", "abd"};    // not match, not match, not match
    ```
10. [^...]* is [0, inf] number of anything but these chars
    ```cpp
    regex r("ab[^cd]*");         // [^...]* is [0, inf] number of anything but these chars
    vector<string> vec {"ab", "abc", "abd", "abfg"};    // match, not match, not match, match
    ```
11. () is a sub_group, and ```\\1``` means to repeat the first sub_group
    ```cpp
    regex r("(ab)\\1");         // 3 chars that are not in [cd]. () is called capture group, which is the sequence matching "ab"
    vector<string> vec { "ab", "abab"};    //not match, match
    ```
    - with an +
      ```cpp
      regex r("(abc)de+\\1");         // 3 chars that are not in [cd] 
      vector<string> vec { "ab", "abpabd", "abcdeeabc"};    //not match, not match, match
        ```
    - multiple sub_groups, with + in ()
      ```cpp
      regex r("(ab)c(de+)\\2\\1");         // 3 chars that are not in [cd] 
      vector<string> vec { "ab", "abpabd", "abcdeedeeab"};    //not match, not match, match
      ```
13. ^means to be at the beginning of the string, when used alone
    ```cpp
    regex r("^abc.");         // searching for an email, [[:w]] is a word char, @ is @, \\. is to escape and we get a pure . 
    vector<string> vec { "abcd", "bbabcd"};    // match, not matched 
    ```
14. Don't use this: Cpp doesn't support this. $ means abc should be at the end of line 
    ```cpp
    regex r("abc$");         //Don't use this: Cpp doesn't support this. $ means abc should be at the end of line 
    vector<string> vec { "abcd", "bbabc"};    //not match, not matched
    ```
7. Examples
1. tell if something is an email: 
    ```cpp
    regex r("[[:w:]]+@[[:w:]]+\\.com");         // searching for an email, [[:w]] is a word char, @ is @, \\. is to escape and we get a pure . 
    // word char: digit, number, underscore
    vector<string> vec { "rj@gmail.com"};    // match
    ```
2. Tell if a string **contains** a match: 
    ```cpp
    int main()
    {
        regex r("[[:w:]]+@[[:w:]]+\\.com");         // searching for an email, [[:w]] is a word char, @ is @, \\. is to escape and we get a pure .
        vector<string> vec { "rj@gmail.comsadfdf"};    // match
        for(const string& str: vec){
            bool match = regex_search(str, r);
            cout << (match ? "matched" : "not matched") << endl;
        }
        return 0;
    }
    ```
