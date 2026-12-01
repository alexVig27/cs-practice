import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]


plt.figure()
plt.plot(days, visitors, marker="o")
plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True)
plt.savefig(charts / "01_library.png")
plt.close()


courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]
fig, ax = plt.subplots()
bars = ax.bar(courses, students)
ax.bar_label(bars)
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)
plt.savefig(charts / "02_courses.png")
plt.close()