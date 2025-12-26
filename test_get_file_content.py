from functions.get_file_content import get_file_content

def main():
    # 1. lorem.txt truncation test
    lorem_content = get_file_content("calculator", "lorem.txt")
     # Make sure we got a string, not an error
    assert isinstance(lorem_content, str)

    # Check that the truncation message is present
    assert '[...File "lorem.txt" truncated at 10000 characters]' in lorem_content

    # 2. other required calls
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()