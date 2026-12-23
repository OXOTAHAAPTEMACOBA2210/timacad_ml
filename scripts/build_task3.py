import json

with open("task3.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

# Map headings to code blocks to insert after them
# Let's inspect headings in task3
cells = nb["cells"]
new_cells = []

inserts = {
    "**Корректировка названий колонок**": """# Приводим названия колонок к общепринятому стилю snake_case
rename_dict = {
    "Id": "id",
    "Sepal Length Cm": "sepal_length",
    "Sepal Width (Cm)": "sepal_width",
    "Petal-Length-Cm": "petal_length",
    "Petal-WIDTH(Cm)": "petal_width",
    "SPECIES": "species",
    "unit": "unit"
}
df = df.rename(columns=rename_dict)
print("Скорректированные названия колонок:")
print(df.columns.tolist())
display(df.head())
""",
    "**Выявление проблем: пропуски, дубликаты, выбросы, противоречивые и «странные» значения.**": """print("=== 1. Размерность датасета ===")
print(f"Строк: {df.shape[0]}, Столбцов: {df.shape[1]}")

print("\\n=== 2. Пропущенные значения (isna().sum()) ===")
print(df.isna().sum())

print("\\n=== 3. Анализ единиц измерения (столбец unit) ===")
print(df["unit"].value_counts(dropna=False))

print("\\n=== 4. Анализ уникальных значений целевой переменной (species) ===")
print(df["species"].value_counts(dropna=False))

print("\\n=== 5. Поиск дубликатов ===")
print(f"Полных строк-дубликатов: {df.duplicated().sum()}")
print(f"Дубликатов по ID: {df['id'].duplicated().sum()}")

print("\\n=== 6. Поиск нечисловых артефактов в sepal_length ===")
for val in df["sepal_length"].dropna().unique():
    try:
        float(val)
    except ValueError:
        print(f"Нечисловое значение: '{val}' (встречается {(df['sepal_length'] == val).sum()} раз)")

print("\\n=== 7. Описательная статистика числовых столбцов ===")
display(df.describe(include="all"))
""",
    "Удаление или объединение дубликатов.": """# 1. Приведение строк с unit == 'mm' к единому масштабу 'cm' (деление на 10)
df["sepal_length"] = pd.to_numeric(df["sepal_length"], errors="coerce")

mm_mask = df["unit"] == "mm"
for col in ["sepal_length", "sepal_width", "petal_length", "petal_width"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df.loc[mm_mask, col] = df.loc[mm_mask, col] / 10.0
df.loc[mm_mask, "unit"] = "cm"

# 2. Исправление опечаток в названиях видов (убираем пробелы и стандартизируем имена)
df["species"] = df["species"].str.strip()
species_mapping = {
    "Iris-setosa": "setosa",
    "setsoa": "setosa",
    "Iris-versicolor": "versicolor",
    "versi color": "versicolor",
    "Iris-virginica": "virginica",
    "virginica": "virginica"
}
df["species"] = df["species"].replace(species_mapping)

# 3. Удаление дубликатов по ID (строки 150-184 являлись повторными замерами)
print(f"Количество строк до удаления дубликатов: {len(df)}")
df = df.drop_duplicates(subset=["id"], keep="first").reset_index(drop=True)
print(f"Количество строк после удаления дубликатов: {len(df)}")
""",
    "Обработка пропущенных значений: удаление строк/столбцов или заполнение статистическими и/или модельными методами.": """print("Пропуски до заполнения:")
print(df.isna().sum())

# Обработка строки с species == 'unknown' (id 11)
# При характеристиках sepal_length=5.4, sepal_width=3.7, petal_length=1.5, petal_width=0.2 цветок однозначно относится к setosa
print("\\nСтрока с неизвестным видом (id 11):")
display(df[df["species"] == "unknown"])
df.loc[df["species"] == "unknown", "species"] = "setosa"

# Заполнение пропусков в sepal_length и petal_length медианой соответствующего вида
# Медиана устойчива к выбросам
for col in ["sepal_length", "petal_length"]:
    df[col] = df.groupby("species")[col].transform(lambda group: group.fillna(group.median()))

print("\\nПропуски после заполнения медианой внутри вида:")
print(df.isna().sum())
""",
    "Обработка выбросов и шума: фильтрация, обрезка, замена, устойчивые оценки.": """# Обнаружение аномалий в petal_width (значения > 10 cm, введённые в миллиметрах вместо сантиметров)
outliers = df[df["petal_width"] > 5.0]
print("Выбросы в petal_width (значения > 5 см):")
display(outliers[["id", "sepal_length", "sepal_width", "petal_length", "petal_width", "species"]])

# Корректируем ошибку ввода (делим на 10)
df.loc[df["petal_width"] > 10.0, "petal_width"] = df.loc[df["petal_width"] > 10.0, "petal_width"] / 10.0

print("\\nСтатистика числовых признаков после исправления выбросов:")
display(df[["sepal_length", "sepal_width", "petal_length", "petal_width"]].describe())
""",
    "Приведение типов": """# Приводим числовые признаки к типу float64, а целевой класс species — к типу category
num_features = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
for col in num_features:
    df[col] = df[col].astype(float)

df["species"] = df["species"].astype("category")

print("Информация о датасете после приведения типов:")
df.info()
""",
    "Масштабирование числовых признаков": """from sklearn.preprocessing import StandardScaler, MinMaxScaler

# 1. StandardScaler (Z-масштабирование: mean = 0, std = 1)
scaler_std = StandardScaler()
df_std = df.copy()
df_std[num_features] = scaler_std.fit_transform(df[num_features])

# 2. MinMaxScaler (масштабирование в диапазон [0, 1])
scaler_minmax = MinMaxScaler()
df_minmax = df.copy()
df_minmax[num_features] = scaler_minmax.fit_transform(df[num_features])

print("1. Данные после StandardScaler (первые 5 строк):")
display(df_std[num_features].head())

print("\\n2. Данные после MinMaxScaler (первые 5 строк):")
display(df_minmax[num_features].head())
""",
    "Кодирование категориальных признаков": """from sklearn.preprocessing import LabelEncoder

# 1. Label Encoding (кодирование классов целыми числами 0, 1, 2)
le = LabelEncoder()
df["species_code"] = le.fit_transform(df["species"])

print("Соответствие названий видов и числовых меток (LabelEncoder):")
for cls, code in zip(le.classes_, le.transform(le.classes_)):
    print(f"  {cls} -> {code}")

# 2. One-Hot Encoding (кодирование бинарными признаками)
df_onehot = pd.get_dummies(df[["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]], columns=["species"], prefix="is")
print("\\nТаблица после One-Hot кодирования (первые 5 строк):")
display(df_onehot.head())
""",
    "## **Сокращение и отбор признаков**": """# Удаляем технический идентификатор id и константный признак unit
df_clean = df.drop(columns=["id", "unit", "species_code"]).copy()

print("Датасет признаков df_clean:")
display(df_clean.head())

print("\\nКорреляционная матрица признаков:")
display(df_clean.corr(numeric_only=True))
""",
    "## **EDA (Разведочный анализ данных)**": """import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="deep")

# 1. Сводные средние значения признаков для каждого вида
print("Средние значения признаков для каждого вида:")
display(df_clean.groupby("species", observed=False).mean())

# 2. Попарные диаграммы рассеяния (Pairplot)
sns.pairplot(df_clean, hue="species", markers=["o", "s", "D"], height=2.5)
plt.suptitle("Попарные распределения признаков датасета Iris", y=1.02)
plt.show()

# 3. Диаграммы размаха (Boxplot) для каждого признака
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
for i, col in enumerate(num_features):
    ax = axes[i // 2, i % 2]
    sns.boxplot(data=df_clean, x="species", y=col, ax=ax, hue="species", palette="Set2", legend=False)
    ax.set_title(f"Разброс значений {col} по видам")
plt.tight_layout()
plt.show()

# 4. Тепловая карта корреляций
plt.figure(figsize=(7, 5))
sns.heatmap(df_clean.corr(numeric_only=True), annot=True, cmap="mako", fmt=".2f", linewidths=0.5)
plt.title("Корреляция признаков цветка")
plt.show()
""",
    "Разделение на train/validation/test.": """from sklearn.model_selection import train_test_split

X = df_clean.drop(columns=["species"])
y = df["species_code"]

# Разделение: 70% обучающая выборка, 15% валидационная, 15% тестовая
# stratify=y гарантирует баланс классов во всех подвыборках
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50, random_state=42, stratify=y_temp
)

print(f"Размер обучающей выборки (train): {len(X_train)} строк ({len(X_train)/len(X):.0%})")
print(f"Размер валидационной выборки (val): {len(X_val)} строк ({len(X_val)/len(X):.0%})")
print(f"Размер тестовой выборки (test): {len(X_test)} строк ({len(X_test)/len(X):.0%})")

print("\\nРаспределение классов в train:")
print(y_train.value_counts(normalize=True))
""",
    "Автоматизация всех шагов предобработки (создания конвейера - pipeline).": """from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix

# Создаем конвейер: Масштабирование признаков (StandardScaler) -> Классификатор (LogisticRegression)
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(random_state=42))
])

# Обучаем конвейер на train
pipeline.fit(X_train, y_train)

# Оценка качества на валидационной выборке
y_val_pred = pipeline.predict(X_val)
val_acc = accuracy_score(y_val, y_val_pred)
print(f"Точность (Accuracy) на валидационной выборке: {val_acc:.4f}")

# Финальная оценка качества на отложенной тестовой выборке
y_test_pred = pipeline.predict(X_test)
test_acc = accuracy_score(y_test, y_test_pred)
print(f"Точность (Accuracy) на тестовой выборке: {test_acc:.4f}")

print("\\nФинальный отчёт классификации (Classification Report):")
print(classification_report(y_test, y_test_pred, target_names=le.classes_))

# Матрица ошибок (Confusion Matrix)
plt.figure(figsize=(5, 4))
sns.heatmap(confusion_matrix(y_test, y_test_pred), annot=True, fmt="d", cmap="Blues",
            xticklabels=le.classes_, yticklabels=le.classes_)
plt.xlabel("Предсказанный класс")
plt.ylabel("Истинный класс")
plt.title("Матрица ошибок на тестовой выборке")
plt.show()
"""
}

for cell in cells:
    new_cells.append(cell)
    src = "".join(cell["source"]).strip()
    for header, code in inserts.items():
        if header in src:
            code_cell = {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [line + "\n" for line in code.splitlines()]
            }
            new_cells.append(code_cell)
            break

nb["cells"] = new_cells

with open("task3.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=2)

print(f"task3.ipynb successfully updated! Total cells: {len(new_cells)}")
