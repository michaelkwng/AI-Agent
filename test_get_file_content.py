from functions.get_file_content import get_file_content

def main():
    print("Result for main.py in calculator directory:")
    print(get_file_content("calculator", "main.py"))
    print("Result for pkg/calculator.py in calculator directory:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("Result for /bin/cat.py in calculator directory:")
    print(get_file_content("calculator", "/bin/cat"))
    print("Result for pkg/does_not_exist.py in calculator directory:")
    print(get_file_content("calculator", "/pkg/does_not_exist.py"))


if __name__ == "__main__":
    main()
