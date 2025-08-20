#******************** Task6- Word Count Tool ****************************


from collections import Counter
import re

def analyze_text_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        print("❌ Error: File not found.")
        return

    # Split into lines, words
    lines = text.splitlines()
    words = re.findall(r"\b\w+\b", text.lower())  # better word extraction

    num_lines = len(lines)
    num_words = len(words)
    num_chars = len(text)

    # Word frequency analysis
    word_freq = Counter(words)
    most_common_words = word_freq.most_common(10)  # top 10

    # Output results with emojis
    print("📊 ===== Text File Analysis ===== 📊")
    print(f"📄 Lines: {num_lines}")
    print(f"📝 Words: {num_words}")
    print(f"🔠 Characters: {num_chars}")
    
    print("\n🏆 Top 10 Most Common Words:")
    for word, count in most_common_words:
        print(f"👉 {word}: {count}")

# Example usage
filename = "sample.txt"  # replace with your file name
analyze_text_file(filename)
