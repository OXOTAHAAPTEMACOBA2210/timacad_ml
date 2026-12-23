"""
Streamlit Web App: Interactive Land & Real Estate Price Predictor
Запуск: streamlit run app_regression_streamlit.py
"""
import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Калькулятор стоимости недвижимости", page_icon="🏡", layout="centered")

st.title("🏡 Оценка стоимости земельного участка")
st.markdown("Интерактивное веб-приложение для практической работы по **Линейной регрессии**.")

st.sidebar.header("Параметры участка")
area = st.sidebar.slider("Площадь участка (сотки):", min_value=5.0, max_value=40.0, value=12.0, step=0.5)
distance = st.sidebar.slider("Расстояние до центра (км):", min_value=5.0, max_value=50.0, value=20.0, step=1.0)
electricity = st.sidebar.checkbox("Наличие электричества", value=True)

# Модель, обученная в Задании 7
b = 1.503
w_area = 0.1798
w_dist = -0.0249
w_elec = 0.3985

e_val = 1 if electricity else 0
price_predicted = b + w_area * area + w_dist * distance + w_elec * e_val
price_rub = price_predicted * 1_000_000

st.subheader("Результат прогнозирования модели:")
st.metric(label="Оценочная стоимость (млн руб.)", value=f"{price_predicted:.3f} млн руб.", delta=f"{'+' if electricity else '-'}0.40 млн руб. (свет)")
st.info(f"💵 Стоимость в рублях: **{price_rub:,.0f} руб.**")

if area > 25.0:
    st.warning("⚠️ Внимание: площадь участка превышает изученный диапазон (5–25 соток). Прогноз является экстраполяцией и может быть ненадежным!")

st.markdown("---")
st.markdown("### Формула модели:")
st.latex(r"\hat{y} = 1.503 + 0.180 \cdot \text{area} - 0.025 \cdot \text{distance} + 0.399 \cdot \text{electricity}")
