def sum_user_numbers(count=5):
    total = 0

    for index in range(count):
        while True:
            try:
                number = float(input(f"შეიყვანე რიცხვი #{index + 1}: "))
                total += number
                break
            except ValueError:
                print("გთხოვ, შეიყვანე სწორი რიცხვი.")

    return total
