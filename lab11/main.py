import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.figure()
plt.plot(days,visitors)
plt.title('Посещения библиотеки за неделю')
plt.xlabel('День недели')
plt.ylabel('Посетители, чел.')
plt.grid()
plt.savefig('charts/01_library.png')

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

plt.figure()
plt.hist(courses, weights = students)
plt.title('Запись на факультативы')
plt.xlabel('Факультатив')
plt.ylabel('Студенты, чел')
plt.savefig('charts/courses.png')

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.figure()
