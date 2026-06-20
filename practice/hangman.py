import random
import string


def matrix():
    data = []
    for i in range(8):
        data.append(dict())
        for j in range(6):
            data[i][j] = " "
            if i == 0:
                data[i][2] = "|"
                if j >= 3:
                    data[i][j] = "-"
            elif i == 1:
                if j == 2:
                    data[i][j] = "|"
                elif j == 5:
                    data[i][j] = "|"
            elif (i >= 1 and i <= 6) and j == 5:
                data[i][j] = "|"

            elif i == 7:
                data[i][j] = "-"
    data[0] = dict(sorted(data[0].items(), key=lambda x: x[0]))
    return data


def print_matrix(data):
    for i in data:
        print(*i.values())


def drawing(person, number):
    if number == 0:
        print_matrix(person)
        return person
    elif number == 1:
        person[2][2] = '0'
        print_matrix(person)
        return person
    elif number == 2:
        person[3][1] = '/'
        print_matrix(person)
        return person
    elif number == 3:
        person[3][2] = '|'
        print_matrix(person)
        return person
    elif number == 4:
        person[3][3] = "\\"
        print_matrix(person)
        return person
    elif number == 5:
        person[4][4] = '|'
        print_matrix(person)
        return person
    elif number == 6:
        person[5][1] = '/'
        print_matrix(person)
        return person
    elif number == 7:
        person[5][3] = '\\'
        print_matrix(person)
        return person


def hidden_word():
    words = ["apple", "book", "desk", "pen", "cat", "dog", "tree", "house", "car", "phone",
             "computer", "laptop", "keyboard", "mouse", "chair", "table", "door", "window", "wall", "floor"]
    word = words[random.randint(0, len(words) - 1)]
    result = dict()
    for i in word:
        if i in result.keys():
            result[i + str(random.randint(1, 1999))] = '_'
        else:
            result[i] = '_'
    return result


def game_hangman():
    count = []
    hangman = matrix()
    word = hidden_word()
    points = 0
    while True:
        drawing(hangman, points)
        print("Word: ", *word.values())
        if points <= 7:
            if '_' not in word.values():
                print("\nYou saved that poor bastard! Gratulation! ")
                return

            else:
                letter = input("Enter your letter: ").lower()
                count.append(letter)

                # if letter in count or letter not in string.ascii_lowercase:
                #     print("\n\nYou made a mistake!, so im gonna hurt Dexter Mouser Morgan!\n")
                #     points += 1
                if letter in word.keys():
                    for i in word:
                        if letter in i:
                            word[i] = letter
                else:
                    points += 1
        else:
            drawing(hangman, points)
            print("You lost!")
            print(*word.keys())
            return


game_hangman()


