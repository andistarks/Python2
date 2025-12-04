

'''
Run in terminal:

bash
python regex_tester.py

=== Python Regex Tester ===
Enter your regex pattern: \d+
Enter the text to search: Order 123 and 456
Enable debug mode? (y/n): n

Found 2 match(es):

[Match 1] '123' at position (6, 9)
[Match 2] '456' at position (14, 17)


'''
import re

def regex_tester():
    print("=== Python Regex Tester ===")

    # Ask for regex pattern
    pattern = input("Enter your regex pattern: ")

    # Ask for text
    text = input("Enter the text to search: ")

    # Optional: Debug output
    debug = input("Enable debug mode? (y/n): ").lower() == "y"

    try:
        # Compile with optional debug mode
        if debug:
            regex = re.compile(pattern, re.DEBUG)
        else:
            regex = re.compile(pattern)

        # Find matches
        matches = list(regex.finditer(text))

        if not matches:
            print("No matches found.")
        else:
            print(f"\nFound {len(matches)} match(es):\n")
            for i, match in enumerate(matches, 1):
                print(f"[Match {i}] '{match.group()}' at position {match.span()}")
                if match.groups():
                    print("   Capture groups:", match.groups())

    except re.error as e:
        print(f"Regex error: {e}")

if __name__ == "__main__":
    regex_tester()
