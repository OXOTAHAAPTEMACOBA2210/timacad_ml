import json

with open("task1.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

solutions = {
    2: r"""import pandas as pd
import numpy as np

# 1. Создание Series из списка чисел
numbers = [15, 28, 42, 55, 67, 80, 94]
s = pd.Series(numbers)

# Первые 3 элемента
print("Первые 3 элемента Series:")
print(s.head(3))

# Сумма, среднее и стандартное отклонение
print("\nСтатистические характеристики:")
print(f"Сумма: {s.sum()}")
print(f"Среднее: {s.mean():.2f}")
print(f"Стандартное отклонение: {s.std():.2f}")
""",
    4: r"""# 2. Создание DataFrame из словаря Python вручную
data = {
    "fam": ["Иванов", "Петров", "Сидоров", "Кузнецов", "Смирнов", "Попов", "Васильев"],
    "name": ["Иван", "Пётр", "Сергей", "Андрей", "Алексей", "Максим", "Денис"],
    "surname": ["Иванович", "Петрович", "Сергеевич", "Андреевич", "Алексеевич", "Максимович", "Денисович"],
    "position": ["директор", "менеджер", "менеджер", "рабочий", "рабочий", "менеджер", "рабочий"],
    "salary": [300000, 100000, 50000, 40000, 55000, 40000, 65000],
    "age": [50, 45, 40, 35, 47, 33, 30],
    "experience": [10, 9, 7, 6, 8, 6, 5],
}

df = pd.DataFrame(data)
display(df)
""",
    6: r"""# 3. Свойства DataFrame
print(f"Форма (строки, столбцы) [shape]: {df.shape}")
print(f"Число измерений [ndim]: {df.ndim}")
print(f"Общее количество элементов [size]: {df.size}")
print(f"\nСписок названий столбцов: {df.columns.tolist()}")
print("\nТипы данных столбцов (dtypes):")
print(df.dtypes)
""",
    8: r"""# 4. Переименование столбцов
df = df.rename(columns={"name": "employee_name", "salary": "salary_rub"})
display(df.head())
""",
    10: r"""# 5. Загрузка таблицы из Excel-файла
url_excel = "https://kalitvin.github.io/notebooks/pandas/pandas.xlsx"
try:
    df_excel = pd.read_excel(url_excel, sheet_name="List1")
except Exception:
    df_excel = pd.read_excel("pandas.xlsx", sheet_name="List1")

print("Информация о таблице Excel (info):\n")
df_excel.info()

print("\nПервые 5 строк Excel-таблицы:")
display(df_excel.head(5))
""",
    12: r"""# 6. Загрузка таблицы из CSV-файла
url_csv = "https://kalitvin.github.io/notebooks/pandas/pandas.csv"
try:
    df_csv = pd.read_csv(url_csv, sep=";")
except Exception:
    df_csv = pd.read_csv("pandas.csv", sep=";")

print("Информация о таблице CSV (info):\n")
df_csv.info()

print("\nПоследние 2 строки:")
display(df_csv.tail(2))

print("\nКоличество пропусков в каждом столбце:")
print(df_csv.isna().sum())
""",
    14: r"""# 7. Индексация и доступ к данным
print("Первая строка таблицы (через iloc[0]):")
print(df.iloc[0])

print("\nПоследняя строка таблицы (через iloc[-1]):")
print(df.iloc[-1])

# В Python срез с 3-й по 7-ю строку включительно по позиции (строки с индексами 2..6):
print("\nСрез строк с 3-й по 7-ю включительно (df.iloc[2:7]):")
display(df.iloc[2:7])

print("\nСтолбец employee_name в виде Series:")
print(df["employee_name"])

print("\nСтолбец employee_name в виде массива NumPy (.values):")
print(df["employee_name"].values)
""",
    16: r"""# Поиск сотрудника с максимальной зарплатой
idx_max = df["salary_rub"].idxmax()
max_salary_row = df.loc[idx_max, ["fam", "employee_name", "position", "salary_rub"]]

print("Сотрудник с максимальной зарплатой:")
print(max_salary_row)
""",
    18: r"""# Изменение значения зарплаты у конкретного сотрудника (Иванов)
df["salary_rub"] = df["salary_rub"].astype(float)

mask = df["fam"] == "Иванов"
df.loc[mask, "salary_rub"] = df.loc[mask, "salary_rub"] * 1.10

display(df)
""",
    20: r"""# Увеличение зарплаты сотрудников младше 35 лет на 10%
mask_young = df["age"] < 35
df.loc[mask_young, "salary_rub"] = df.loc[mask_young, "salary_rub"] * 1.10

display(df)
""",
    22: r"""# Замена в столбце position всех вхождений 'менеджер' на 'manager'
df["position"] = df["position"].replace("менеджер", "manager")

display(df)
""",
    24: r"""# 8. Фильтрация и выборка
print("1. Сотрудники старше 35 лет:")
display(df[df["age"] > 35])

print("\n2. Сотрудники с зарплатой в диапазоне от 50 000 до 100 000 руб:")
display(df[(df["salary_rub"] >= 50000) & (df["salary_rub"] <= 100000)])

print("\n3. Возраст > 30 и одновременно стаж > 5 лет:")
display(df[(df["age"] > 30) & (df["experience"] > 5)])

print("\n4. Новый DataFrame со столбцами employee_name и salary_rub:")
df_subset = df[["employee_name", "salary_rub"]].copy()
display(df_subset)

print("\n5. Каждая вторая строка таблицы (через iloc[::2]):")
display(df.iloc[::2])
""",
    26: r"""# 9. Сортировка и изменение столбцов
print("1. Сортировка таблицы по зарплате по убыванию:")
display(df.sort_values(by="salary_rub", ascending=False))

print("\n2. Сортировка по возрасту (возр.) и зарплате (убыв.):")
display(df.sort_values(by=["age", "salary_rub"], ascending=[True, False]))

print("\n3. Удаление столбца experience и одной строки (индекс 0):")
df_modified = df.drop(columns=["experience"]).drop(index=0)
display(df_modified)
""",
    28: r"""# Зарплата в тысячах
df["salary_k"] = df["salary_rub"] / 1000

print("Первые 5 строк с новым столбцом salary_k:")
display(df.head(5))

print(f"Минимальная зарплата: {df['salary_k'].min():.2f} тыс. руб.")
print(f"Максимальная зарплата: {df['salary_k'].max():.2f} тыс. руб.")
print(f"Средняя зарплата: {df['salary_k'].mean():.2f} тыс. руб.")
""",
    30: r"""# Возрастные категории
def age_to_group(age):
    if age < 30:
        return "молодой"
    elif age <= 45:
        return "средний"
    else:
        return "старший"

df["age_group"] = df["age"].apply(age_to_group)

print("Первые 10 строк с колонками employee_name, age, age_group:")
display(df[["employee_name", "age", "age_group"]].head(10))

print("\nКоличество сотрудников в каждой категории (value_counts):")
print(df["age_group"].value_counts())
""",
    32: r"""# Годовой доход
df["income_year"] = df["salary_rub"] * 12

print(f"Минимальный годовой доход: {df['income_year'].min():,.0f} руб.")
print(f"Максимальный годовой доход: {df['income_year'].max():,.0f} руб.")
print(f"Средний годовой доход: {df['income_year'].mean():,.2f} руб.")

idx_max_income = df["income_year"].idxmax()
print("\nСотрудник с максимальным годовым доходом:")
display(df.loc[[idx_max_income], ["fam", "position", "salary_rub", "income_year"]])
""",
    34: r"""# 10. Пропуски и типы данных
# Создадим копию датафрейма с пропусками для демонстрации методов:
df_demo = df.copy()
df_demo.loc[1, "age"] = np.nan
df_demo.loc[3, "salary_rub"] = np.nan

print("1. Подсчет пропусков:")
print(f"Общее число пропусков: {df_demo.isna().sum().sum()}")
print("Число пропусков в каждом столбце:\n", df_demo.isna().sum())

# Заполнение среднего и медианы
df_mean_filled = df_demo.copy()
df_mean_filled["age"] = df_mean_filled["age"].fillna(df_mean_filled["age"].mean())
print(f"\nВозраст после заполнения средним (строка 1): {df_mean_filled.loc[1, 'age']:.1f}")

df_median_filled = df_demo.copy()
df_median_filled["age"] = df_median_filled["age"].fillna(df_median_filled["age"].median())
print(f"Возраст после заполнения медианой (строка 1): {df_median_filled.loc[1, 'age']:.1f}")

# Удаление строк с пропусками
print(f"\nСтрок до удаления dropna(): {len(df_demo)}, после dropna(): {len(df_demo.dropna())}")

# Преобразование столбца position в тип category
df["position"] = df["position"].astype("category")
print(f"\nТип данных столбца position: {df['position'].dtype}")

# Преобразование salary_rub в тип float с очисткой от возможных строковых символов
df["salary_rub"] = (
    df["salary_rub"]
    .astype(str)
    .str.replace(" ", "")
    .str.replace("₽", "")
    .str.replace("руб", "")
    .str.strip()
    .astype(float)
)
print(f"Тип данных столбца salary_rub: {df['salary_rub'].dtype}")
""",
    36: r"""import matplotlib.pyplot as plt

# 11. Мини-задачи на анализ
print(f"Минимальная зарплата: {df['salary_rub'].min():,.0f} руб.")
print(f"Максимальная зарплата: {df['salary_rub'].max():,.0f} руб.")
print(f"Средняя зарплата: {df['salary_rub'].mean():,.2f} руб.")
print(f"Медианный возраст: {df['age'].median():.1f} лет")

younger_30 = (df["age"] < 30).sum()
from_30_and_older = (df["age"] >= 30).sum()
print(f"\nСотрудников моложе 30 лет: {younger_30}")
print(f"Сотрудников 30 лет и старше: {from_30_and_older}")

# 1. Графики распределения зарплаты и возраста
plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.hist(df["salary_rub"], bins=6, color="skyblue", edgecolor="black")
plt.title("Распределение зарплаты")
plt.xlabel("Зарплата, руб.")
plt.ylabel("Количество сотрудников")
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.hist(df["age"], bins=6, color="salmon", edgecolor="black")
plt.title("Распределение возраста")
plt.xlabel("Возраст, лет")
plt.ylabel("Количество сотрудников")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# 2. Линейный график зависимости зарплаты от возраста
df_sorted = df.sort_values(by="age")
plt.figure(figsize=(8, 4))
plt.plot(df_sorted["age"], df_sorted["salary_rub"], marker="o", color="purple", linestyle="-")
plt.title("Зависимость зарплаты от возраста")
plt.xlabel("Возраст, лет")
plt.ylabel("Зарплата, руб.")
plt.grid(True, alpha=0.3)
plt.show()

# 3. Коэффициент корреляции между возрастом и зарплатой
corr = df["age"].corr(df["salary_rub"])
print(f"Коэффициент корреляции между возрастом и зарплатой: {corr:.4f}")
"""
}

for idx, code in solutions.items():
    nb["cells"][idx]["source"] = [line + "\n" for line in code.splitlines()]

with open("task1.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=2)

print("task1.ipynb successfully updated with raw strings!")
