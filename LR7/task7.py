def enroll(math_scores, rus_scores, inf_scores, names, places=10):
    applicants = [
        [i, names[i], math_scores[i] + rus_scores[i] + inf_scores[i]]
        for i in range(len(names))
    ]

    applicants.sort(key=lambda x: (-x[2], x[0]))

    admitted = applicants[:places]

    print(*[f"{i}: {fio}" for i, fio, _ in admitted], sep="\n")

    return admitted


math_scores = [70, 85, 90, 60, 75, 88, 92, 55, 80, 77, 95, 68, 73, 84, 91]
rus_scores = [80, 75, 85, 65, 70, 82, 90, 60, 78, 74, 88, 66, 72, 81, 86]
inf_scores = [90, 80, 95, 70, 85, 78, 96, 65, 88, 82, 99, 75, 80, 87, 93]

names = [
    "Иванов Иван Иванович",
    "Петров Петр Петрович",
    "Сидоров Сидор Сидорович",
    "Кузнецов Алексей Олегович",
    "Смирнов Дмитрий Андреевич",
    "Попов Сергей Владимирович",
    "Васильев Андрей Игоревич",
    "Соколов Михаил Денисович",
    "Михайлов Никита Павлович",
    "Новиков Артем Романович",
    "Федоров Егор Максимович",
    "Морозов Илья Антонович",
    "Волков Кирилл Евгеньевич",
    "Алексеев Матвей Сергеевич",
    "Лебедев Роман Викторович",
]

enroll(math_scores, rus_scores, inf_scores, names, places=10)
