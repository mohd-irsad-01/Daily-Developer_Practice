def analyze_text(sentence):

    if not sentence.strip():
        raise ValueError("Sentence cannot be empty.")

    words = sentence.lower().split()

    word_count = {}

    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    print("\nWord Frequency:")

    for word, count in word_count.items():
        print(f"{word} : {count}")

    max_frequency = max(word_count.values())

    print("\nMost Frequent Word(s):")

    for word, count in word_count.items():
        if count == max_frequency:
            print(f"{word} : {count}")

def main():
    try:
        sentence = input("Enter a sentence: ")
        analyze_text(sentence)

    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()
