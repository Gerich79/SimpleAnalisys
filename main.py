import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Генерация данных
# ==========================

random_numbers = np.random.randint(-10000, 10001, 1000)
series = pd.Series(random_numbers)

# ==========================
# Числовые характеристики
# ==========================

min_val = series.min()
max_val = series.max()
sum_val = series.sum()
duplicates = series.duplicated().sum()

# Ручной расчёт среднеквадратического отклонения с использованием math.sqrt
mean_val = series.mean()
squared_diff_sum = sum((x - mean_val) ** 2 for x in series)
std_manual = math.sqrt(squared_diff_sum / (len(series) - 1))  # ddof=1, как в pandas

# Проверка через math.isclose, что ручной расчёт совпадает со встроенным
std_match = math.isclose(std_manual, series.std(), rel_tol=1e-9)

print("Числовые характеристики набора данных:\n")
print(f"Минимальное значение: {min_val}")
print(f"Максимальное значение: {max_val}")
print(f"Сумма чисел: {sum_val}")
print(f"Количество повторяющихся значений: {duplicates}")
print(f"Среднеквадратическое отклонение (встроенное): {series.std():.2f}")
print(f"Среднеквадратическое отклонение (ручной расчёт через math.sqrt): {std_manual:.2f}")
print(f"Результаты расчётов совпадают: {std_match}")

# Проверка, что все значения входят в заданный диапазон, с использованием math.isfinite
all_finite = all(math.isfinite(x) for x in series)
print(f"Все значения конечны: {all_finite}")

# ==========================
# Линейный график
# ==========================

plt.figure(figsize=(10, 5))
plt.plot(series)
plt.title("Линейный график исходных данных")
plt.xlabel("Индекс")
plt.ylabel("Значение")
plt.grid(True)
plt.show()

# ==========================
# Гистограмма (округление до сотен через math.floor)
# ==========================

def round_to_hundreds_math(x):
    return math.floor(x / 100 + 0.5) * 100

rounded_series = series.apply(round_to_hundreds_math)

plt.figure(figsize=(10, 5))
plt.hist(rounded_series, bins=range(-10000, 10100, 100))
plt.title("Гистограмма (значения округлены до сотен через math.floor)")
plt.xlabel("Значение")
plt.ylabel("Частота")
plt.grid(True)
plt.show()

# ==========================
# Создание DataFrame
# ==========================

dataframe = pd.DataFrame({
    "Исходные данные": series.reset_index(drop=True),
    "По возрастанию": series.sort_values().reset_index(drop=True),
    "По убыванию": series.sort_values(ascending=False).reset_index(drop=True)
})

print("\nПервые 20 строк DataFrame:\n")
print(dataframe.head(20))

# ==========================
# Графики отсортированных данных
# ==========================

plt.figure(figsize=(10, 5))
plt.plot(dataframe["По возрастанию"], label="По возрастанию")
plt.plot(dataframe["По убыванию"], label="По убыванию")

plt.title("Отсортированные данные")
plt.xlabel("Индекс")
plt.ylabel("Значение")
plt.legend()
plt.grid(True)
plt.show()