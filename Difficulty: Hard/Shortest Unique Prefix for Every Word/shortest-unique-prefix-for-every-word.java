import java.util.ArrayList;

class Solution {
    // Trie Node definition
    static class TrieNode {
        TrieNode[] children = new TrieNode[256]; // To accommodate ASCII characters
        int frequency = 0; // Number of times this node is visited during insertion
    }

    // Insert a word into the Trie and increment the frequency counter for each character node
    private void insert(TrieNode root, String word) {
        TrieNode current = root;
        for (int i = 0; i < word.length(); i++) {
            char ch = word.charAt(i);
            if (current.children[ch] == null) {
                current.children[ch] = new TrieNode();
            }
            current = current.children[ch];
            current.frequency++;
        }
    }

    // Find the shortest unique prefix for a word
    private String findUniquePrefix(TrieNode root, String word) {
        TrieNode current = root;
        StringBuilder prefix = new StringBuilder();
        
        for (int i = 0; i < word.length(); i++) {
            char ch = word.charAt(i);
            prefix.append(ch);
            current = current.children[ch];
            
            // If the frequency drops to 1, this prefix is unique to the current word
            if (current.frequency == 1) {
                return prefix.toString();
            }
        }
        return word;
    }

    public ArrayList<String> findPrefixes(ArrayList<String> arr) {
        TrieNode root = new TrieNode();
        
        // Step 1: Insert all words into the Trie
        for (String word : arr) {
            insert(root, word);
        }
        
        // Step 2: Query the unique prefix for each word in original order
        ArrayList<String> result = new ArrayList<>();
        for (String word : arr) {
            result.add(findUniquePrefix(root, word));
        }
        
        return result;
    }
}
