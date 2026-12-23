# Timacad ML — Практические работы по машинному обучению

Репозиторий с выполненными практическими работами, датасетами, шпаргалками и методическими материалами по курсу **«Методы машинного обучения / Интеллектуальный анализ данных»** (РГАУ-МСХА им. К.А. Тимирязева, преподаватель: Калитвин В. А.).

## 📚 Выполненные практические работы (Jupyter Notebooks)

| № | Тема | Ноутбук | Данные |
|---|---|---|---|
| **ПЗ 1** | Базовые операции в `pandas` (`Series`, `DataFrame`, фильтры, группировки) | [`task1.ipynb`](./task1.ipynb) | [`pandas.csv`](./pandas.csv), [`pandas.xlsx`](./pandas.xlsx) |
| **ПЗ 2** | Базовый анализ агроданных в `pandas` (`pivot_table`, `merge`, encoding) | [`task2.ipynb`](./task2.ipynb) | — |
| **ПЗ 3** | Предобработка сырых данных и ML-пайплайн (`Iris`) | [`task3.ipynb`](./task3.ipynb) | [`iris_teach.csv`](./iris_teach.csv) |
| **ПЗ 4** | Линейная регрессия (МНК вручную, матрично, диагностика остатков, `hprice1`, свой класс, градиентный спуск, контрольные вопросы) | [`linear_regression_orlov.ipynb`](./linear_regression_orlov.ipynb) / [`linear_regression_fam.ipynb`](./linear_regression_fam.ipynb) | [`hprice1.csv`](./hprice1.csv) |

### 🌐 Интерактивный интерфейс к ПЗ 4 (Доп. задание 3)
* [`app_regression_streamlit.py`](./app_regression_streamlit.py) — веб-калькулятор стоимости участка на Streamlit.
* Запуск локально:
  ```bash
  py -3.12 -m streamlit run app_regression_streamlit.py
  ```
  или через [`run_app.bat`](./run_app.bat) (Windows).

---

## 📝 Шпаргалки и пояснения к защите (`docs/`)
* [`docs/ПОЯСНЕНИЕ_К_ПРАКТИЧЕСКИМ_РАБОТАМ.md`](./docs/ПОЯСНЕНИЕ_К_ПРАКТИЧЕСКИМ_РАБОТАМ.md) — подробный разбор ПЗ 1–3 (`pandas` и предобработка `Iris`).
* [`docs/ПОЯСНЕНИЕ_К_ЛИНЕЙНОЙ_РЕГРЕССИИ.md`](./docs/ПОЯСНЕНИЕ_К_ЛИНЕЙНОЙ_РЕГРЕССИИ.md) — гайд к защите ПЗ 4 по линейной регрессии и `hprice1`.
* [`docs/ШПАРГАЛКА_ЛИНЕЙНАЯ_РЕГРЕССИЯ.docx`](./docs/ШПАРГАЛКА_ЛИНЕЙНАЯ_РЕГРЕССИЯ.docx) — шпаргалка в Word.
* [`docs/screenshots/`](./docs/screenshots/) — визуальные карточки этапов и графики EDA/пайплайна.

## 📄 Методические материалы и следующие задания (`materials/`)
* `linear_regression_final.pdf` — Линейная регрессия
* `polynomial_regression_final1.pdf` — Полиномиальная регрессия
* `scaling_task.pdf` — Масштабирование данных
* `metrics_norms_task.pdf` — Метрики и нормы
* `kalitvin_metric_spaces.pdf` — Метрические пространства
* `knn_task.pdf` — Метод k-ближайших соседей (KNN)
* `logreg_task.pdf` — Логистическая регрессия
* `regularization.pdf` — Регуляризация
* `regression.pdf` — Лекция по регрессии
