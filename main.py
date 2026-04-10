from modules import username, phone, name
from core.utils import save_results

def main():
    print("=== ShadowScan v2 ===")
    print("1. Username")
    print("2. Phone")
    print("3. Name")

    choice = input("Choice: ").strip()

    if choice == "1":
        data = input("Username: ")
        res = username.run(data)
        save_results(res, f"username_{data}")

    elif choice == "2":
        data = input("Phone: ")
        res = phone.run(data)
        save_results(res, f"phone_{data}")

    elif choice == "3":
        data = input("Name: ")
        res = name.run(data)
        save_results(res, f"name_{data}")

    else:
        print("Invalid")

if __name__ == "__main__":
    main()
