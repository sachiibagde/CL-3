import java.util.*;

public class CountProgram {
    public static void main(String[] args) {

        String text = "hello world hello";

        // Word Count
        HashMap<String, Integer> wordCount = new HashMap<>();
        String[] words = text.split(" ");

        for (String word : words) {
            wordCount.put(word, wordCount.getOrDefault(word, 0) + 1);
        }

        System.out.println("Word Count:");
        for (String word : wordCount.keySet()) {
            System.out.println(word + " : " + wordCount.get(word));
        }

        // Character Count
        HashMap<Character, Integer> charCount = new HashMap<>();

        for (char ch : text.toCharArray()) {
            if (ch != ' ') {
                charCount.put(ch, charCount.getOrDefault(ch, 0) + 1);
            }
        }

        System.out.println("\nCharacter Count:");
        for (char ch : charCount.keySet()) {
            System.out.println(ch + " : " + charCount.get(ch));
        }
    }
}