import random

def load_words():
    try:
        with open("words.txt", "r", encoding="utf-8") as file:
            words = [line.strip().upper() for line in file if line.strip()]
        return words
    except FileNotFoundError:
        print("Помилка: файл words.txt не знайдено")
        return ["ПІТОН"]

def save_history(word, result):
    with open("history.txt", "a", encoding="utf-8") as file:
        file.write(f"Слово: {word} | Результат: {result}\n")

def play_game():
    words = load_words()
    secret_word = random.choice(words)
    guessed_letters = []
    attempts = 6
    
    print("--- ГРА ШИБЕНИЦЯ ПОЧАЛАСЯ ---")

    while attempts > 0:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "_"
        
        print(f"\nСлово: {display_word}")
        print(f"Спроби: {attempts} | Названі літери: {', '.join(guessed_letters)}")

        if "_" not in display_word:
            print("🎉 Вітаємо! Ви вгадали слово!")
            save_history(secret_word, "Перемога")
            break

        guess = input("Введіть літеру або все слово: ").upper().strip()


        if guess == secret_word:
            print(f"Це дійсно слово {secret_word}!")
            save_history(secret_word, "Перемога")
            break

        if len(guess) == 1:
            if guess in guessed_letters:
                print("Ви вже називали цю літеру")
            elif guess in secret_word:
                print("Є така літера")
                guessed_letters.append(guess)
            else:
                print("Такої літери немає")
                guessed_letters.append(guess)
                attempts -= 1
        else:
            print("Неправильне слово")
            attempts -= 1

    if attempts == 0:
        print(f"Ви програли.Загадане слово було: {secret_word}")
        save_history(secret_word, "Поразка")

while True:
    print("\n[1] Грати\n[2] Історія ігор\n[3] Вихід")
    choice = input("Оберіть дію: ")

    if choice == "1":
        play_game()
    elif choice == "2":
        try:
            with open("history.txt", "r", encoding="utf-8") as f:
                print("\n--- ІСТОРІЯ ---")
                print(f.read())
        except FileNotFoundError:
            print("Історія поки порожня")
    elif choice == "3":
        break