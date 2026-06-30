import streamlit as st
import plotly.graph_objects as go
from analyzer import analyze_stock

st.set_page_config(page_title="AI 주식 분석기", layout="wide")

st.title("📈 AI 주식 분석기")

ticker = st.text_input("종목 코드", "AAPL")

if st.button("분석하기"):
    try:
        df, opinion = analyze_stock(ticker)

        st.subheader("분석 결과")

        for item in opinion:
            st.success(item)

        # Close를 Series로 변환
        close = df["Close"]
        if hasattr(close, "ndim") and close.ndim > 1:
            close = close.iloc[:, 0]

        ma20 = df["MA20"]
        if hasattr(ma20, "ndim") and ma20.ndim > 1:
            ma20 = ma20.iloc[:, 0]

        ma60 = df["MA60"]
        if hasattr(ma60, "ndim") and ma60.ndim > 1:
            ma60 = ma60.iloc[:, 0]

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=close,
                mode="lines",
                name="종가"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=ma20,
                mode="lines",
                name="20일선"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=ma60,
                mode="lines",
                name="60일선"
            )
        )

        fig.update_layout(
            title=f"{ticker} 주가 차트",
            xaxis_title="날짜",
            yaxis_title="가격",
            template="plotly_white",
            height=600,
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"오류 발생: {e}")