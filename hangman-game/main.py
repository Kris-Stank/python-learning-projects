import random

word_list = [
    "брейнрот", "скуф", "альтушка", "сигма", "рилс", "вайб",
    "кринж", "имба", "жиза", "рофл", "чел", "шаришь",
    "база", "зумер", "думер", "бумер", "тильт", "краш",
    "слэй", "делулу", "чилл", "флекс", "хайп", "душнила",
    "скам", "нпс", "аура", "мьют", "бан", "токсик",
    "пикми", "мяуинг", "ризз", "риззлер", "гяат",
    "скибиди", "охайо", "амогус", "сус", "помни",
    "роблокс", "фортнайт", "гигачад", "чад", "лабубу",
    "сикссэвен", "троллфейс", "ждун", "чиназес",
    "тюбик", "масик", "хомяк", "колбасенко", "филяй",

    "тралалеро", "бомбардиро", "лирилли", "патапим",
    "тунгтунг", "сахур", "шимпанзини", "триппитроппи",
    "трулимеро", "балерина", "капучина", "крокодило",
    "бананини"
]


def get_word():
    return random.choice(word_list).upper()


# функция получения текущего состояния
def display_hangman(tries):
    stages = [
        # финальное состояние: голова, торс, обе руки, обе ноги
        '''
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        ''',
        # голова, торс, обе руки, одна нога
        '''
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        ''',
        # голова, торс, обе руки
        '''
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        ''',
        # голова, торс и одна рука
        '''
           --------
           |      |
           |      O
           |     \\|
           |      |
           |     
           -
        ''',
        # голова и торс
        '''
           --------
           |      |
           |      O
           |      |
           |      |
           |     
           -
        ''',
        # голова
        '''
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        ''',
        # начальное состояние
        '''
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        '''
    ]
    return stages[tries]

def play(word):
    word_completion = '_' * len(word)
    guessed = False
    guessed_letters = []
    guessed_words = []
    tries = 6

    print("Давай поиграем в виселицу")
    print(display_hangman(tries))
    print(word_completion)

    while not guessed and tries > 0:
        guess = input("Введите букву или слово: ").upper()

        if not guess.isalpha():
            print("Введите только буквы.")
            continue

        if len(guess) == 1:
            if guess in guessed_letters:
                print("Вы уже называли букву", guess)
                continue

            guessed_letters.append(guess)

            if guess in word:
                print("Супер! Буква", guess, "есть в слове.")

                word_as_list = list(word_completion)

                for i in range(len(word)):
                    if word[i] == guess:
                        word_as_list[i] = guess

                word_completion = ''.join(word_as_list)

                if '_' not in word_completion:
                    guessed = True

            else:
                print("Буквы", guess, "нет в слове.")
                tries -= 1

        else:
            if guess in guessed_words:
                print("Вы уже называли слово", guess)
                continue

            guessed_words.append(guess)

            if guess == word:
                guessed = True
                word_completion = word
            else:
                print("Слово", guess, "неправильное.")
                tries -= 1

        print(display_hangman(tries))
        print(word_completion)

    if guessed:
        print("Поздравляем, вы угадали слово! Вы победили!")
    else:
        print("Вы проиграли.")
        print("Загаданное слово было:", word)
    



word = get_word()
play(word)