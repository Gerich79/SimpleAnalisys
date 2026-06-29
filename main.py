import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

random_numbers = np.random.randint(-10000, 10001, 1000)
series = pd.Series(random_numbers)

duplicates = series.duplicated().sum()

print("Числовые характеристики набора данных:\n")
print(f"Минимальное значение: {series.min()}")
print(f"Максимальное значение: {series.max()}")
print(f"Сумма чисел: {series.sum()}")
print(f"Количество повторяющихся значений: {duplicates}")
print(f"Среднеквадратическое отклонение: {series.std():.2f}")

plt.figure(figsize=(10, 5))
plt.plot(series)
plt.title("Линейный график исходных данных")
plt.xlabel("Индекс")
plt.ylabel("Значение")
plt.grid(True)
plt.show()

rounded_series = series.round(-2)

plt.figure(figsize=(10, 5))
plt.hist(rounded_series, bins=20)
plt.title("Гистограмма (значения округлены до сотен)")
plt.xlabel("Значение")
plt.ylabel("Частота")
plt.grid(True)
plt.show()

dataframe = pd.DataFrame({
    "Исходные данные": series.reset_index(drop=True),
    "По возрастанию": series.sort_values().reset_index(drop=True),
    "По убыванию": series.sort_values(ascending=False).reset_index(drop=True)
})

print("\nПервые 20 строк DataFrame:\n")
print(dataframe.head(20))

plt.figure(figsize=(10, 5))
plt.plot(dataframe["По возрастанию"], label="По возрастанию")
plt.plot(dataframe["По убыванию"], label="По убыванию")

plt.title("Отсортированные данные")
plt.xlabel("Индекс")
plt.ylabel("Значение")
plt.legend()
plt.grid(True)
plt.show()