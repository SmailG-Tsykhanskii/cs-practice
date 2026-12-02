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

