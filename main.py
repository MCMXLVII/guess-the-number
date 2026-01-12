import random

def generate_secret_number(min_val=1, max_val=100):
    return random.randint(min_val, max_val)

def get_user_guess():
    while True:
        try:
            guess = int(input("Введите ваше число: "))
            return guess
        except ValueError:
            print("Пожалуйста, введите целое число.")

def check_guess(secret, guess):
    if guess < secret:
        return "Больше"
    elif guess > secret:
        return "Меньше"
    else:
        return "Угадано"

def main():
    print("Добро пожаловать в игру 'Угадай число'!")
    secret = generate_secret_number()
    attempts = 0

    while True:
        attempts += 1
        guess = get_user_guess()
        result = check_guess(secret, guess)
        print(result)

        if result == "Угадано":
            print(f"Поздравляем! Вы угадали число за {attempts} попыток.")
            break

if name == "main":
    main()
