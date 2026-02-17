from Analysis import (
    count_words,
    count_characters,
    chars_dict_to_sorted_list,
)

def get_book_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
    
def final_report(book_path, num_words, chars_sorted_list):
    print(" Content Analysis Report")
    print(f"Analyzing book found at {book_path}...")
    print("Total Word Count")
    print(f"Found {num_words} total words")
    print("Total Character Count")
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")
        
def main():
    book_path = "books/Content.txt"
    words = get_book_text(book_path)
    Total_num_words = count_words(words)
    chars_dict = count_characters(words)
    chars_sorted_list = chars_dict_to_sorted_list(chars_dict)
    final_report(book_path, Total_num_words, chars_sorted_list)




main()
