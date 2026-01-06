from functions.get_files_info import get_files_info

def test_get_files_info():
    # 1️⃣ Current directory
    result = get_files_info("calculator", ".")
    print(result)

    # 2️⃣ pkg directory
    result = get_files_info("calculator", "pkg")
    print(result)

    # 3️⃣ Absolute path escape attempt
    result = get_files_info("calculator", "/bin")
    print(result)

    # 4️⃣ Parent directory escape attempt
    result = get_files_info("calculator", "../")
    print(result)

if __name__ == "__main__":
    test_get_files_info()