def get_non_empty_string(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("Invalid input. Text cannot be empty. Please try again.")

def get_valid_index(prompt, max_length):
    while True:
        try:
            choice = int(input(prompt).strip())
            if 1 <= choice <= max_length:
                return choice - 1
            print(f"Please enter a number between 1 and {max_length}.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")