try:
    username = input("Enter username: ")
    age = int(input("Enter age: "))

    with open("users.txt", "a") as f:
        f.write(f"{username} - {age}\n")

    print("\n--- Saved Users ---")
    with open("users.txt", "r") as f:
        print(f.read())

except ValueError:
    print("Invalid age! Please enter a number.")

finally:
    print("System complete.")