import random


def roll_dice():
    result = random.randint(1, 6)
    return result


def flip_coin():
    my_list = ["Орел", "Решка"]
    result = random.choice(my_list)
    return result


def generate_password():
    my_list = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    result1 = random.choice(my_list)
    result2 = random.choice(my_list)
    result3 = random.choice(my_list)
    result4 = random.choice(my_list)
    result5 = random.choice(my_list)
    result6 = random.choice(my_list)
    result7 = random.choice(my_list)
    result8 = random.choice(my_list)
    result = int(result1 + result2 +
                 result3 + result4 +
                 result5 + result6 +
                 result7 + result8)
    return result


def generate_joke():
    my_list2 = ["Якщо забув удома паспорт - "
                "та ніби як і не "
                "громадянин. "
                "А якщо забув удома "
                "телефон - "
                "то вже й не людина",
                "зупиняє поліція вночі "
                "п'яненьку дамочку куди "
                "поспішаємо? На лекцію. "
                "Хто в такий "
                "час лекції читає?Чоловік!  "
                ]
    result = random.choice(my_list2)
    return result


def predict_future():
    my_list = ["Сьогодні понеділок",
               "завтра п'ятниця",
               "Сьогодні треба в школу",
               "Сьогодні твоє день народженя"]
    result = random.choice(my_list)
    return result


def generate_quote():
    my_list = ["ти молодець",
               "ти добре попрацював",
               "ти вчинив правельно"]
    result = random.choice(my_list)
    return result
