import yfinance as yf

def analyze_stock(ticker):
    df = yf.download(
        ticker,
        period="1y",
        auto_adjust=True,
        progress=False
    )

    if df.empty:
        raise ValueError("종목을 찾을 수 없습니다.")

    close = df["Close"]

    if hasattr(close, "ndim") and close.ndim > 1:
        close = close.iloc[:, 0]

    df["MA20"] = close.rolling(20).mean()
    df["MA60"] = close.rolling(60).mean()

    ma20 = float(df["MA20"].dropna().iloc[-1])
    ma60 = float(df["MA60"].dropna().iloc[-1])

    score = 50
    opinion = []

    # 이동평균
    if ma20 > ma60:
        opinion.append("📈 상승 추세")
        score += 20
    else:
        opinion.append("📉 하락 추세")
        score -= 20

    # 최근 5일 수익률
    change = ((close.iloc[-1] - close.iloc[-5]) / close.iloc[-5]) * 100

    if change > 3:
        opinion.append("🚀 최근 상승세")
        score += 15
    elif change < -3:
        opinion.append("⚠ 최근 하락세")
        score -= 15

    # 거래량
    volume = df["Volume"]

    if hasattr(volume, "ndim") and volume.ndim > 1:
        volume = volume.iloc[:, 0]

    if volume.iloc[-1] > volume.tail(20).mean():
        opinion.append("📊 거래량 증가")
        score += 10

    # 점수 제한
    score = max(0, min(100, score))

    # 추천
    if score >= 70:
        recommend = "🟢 매수 추천"
    elif score >= 40:
        recommend = "🟡 보유 추천"
    else:
        recommend = "🔴 매도 추천"

    opinion.insert(0, recommend)
    opinion.insert(1, f"⭐ AI 점수 : {score}/100")

    return df, opinion