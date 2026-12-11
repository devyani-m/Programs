import random
import string
COMMON_WORDS = {"the", "and", "a", "an", "of", "to", "in", "is", "it", "that",
                "for", "on", "was", "with", "as", "at", "by", "or", "be", "will"}

def get_int(prompt, low, high):
    """Keep asking until the user enters a whole number between low and high."""
    while True:
        text = input(prompt).strip()
        if not text.lstrip("-").isdigit():
            print("  Please enter a whole number.")
        elif not low <= int(text) <= high:
            print(f"  Number must be between {low} and {high}.")
        else:
            return int(text)


# ---------- Guessing game ----------

def calculate_score(attempts):
    """Scoring rule: 100 points, minus 10 for every extra attempt (min 0)."""
    return max(0, 100 - 10 * (attempts - 1))


def play_game():
    secret = random.randint(1, 100)  # picked ONCE per game
    attempts = 0
    print("\nI'm thinking of a number between 1 and 100.")

    while True:
        guess = get_int("Your guess: ", 1, 100)
        attempts += 1
        if guess < secret:
            print("  Too low!")
        elif guess > secret:
            print("  Too high!")
        else:
            print(f"Correct! The number was {secret}.")
            print(f"Attempts: {attempts} | Score: {calculate_score(attempts)}/100")
            return


# ---------- Word counter ----------

def count_words(text, ignore_common=False):
    """Return a dict of {word: count} from a block of text."""
    counts = {}
    for word in text.lower().split():
        word = word.strip(string.punctuation)
        if not word or (ignore_common and word in COMMON_WORDS):
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def run_word_counter():
    filename = input("\nText file name (e.g. sample.txt): ").strip()
    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print("  File not found.")
        return
    except OSError as error:
        print(f"  Could not read file: {error}")
        return

    if not text.strip():
        print("  The file is empty.")
        return

    skip = input("Ignore common words like 'the' and 'and'? (y/n): ").strip().lower()
    counts = count_words(text, ignore_common=(skip == "y"))
    if not counts:
        print("  No words found.")
        return

    ranked = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
    print(f"\nTotal words: {sum(counts.values())} | Unique words: {len(counts)}")
    print("Top 10 words:")
    for position, (word, count) in enumerate(ranked[:10], start=1):
        print(f"  {position}. {word}: {count}")


# ---------- Main menu ----------

def main():
    print("=== Guessing Game & Word Counter ===")
    while True:
        print("\n1. Play number guessing game")
        print("2. Count words in a file")
        print("3. Quit")
        choice = get_int("Choose (1-3): ", 1, 3)
        if choice == 1:
            play_game()
        elif choice == 2:
            run_word_counter()
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
