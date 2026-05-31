import streamlit as st
import yfinance as yf

# 페이지 설정 (모바일 중심 좁은 레이아웃)
st.set_page_config(page_title="내 손안의 경제 지표", layout="centered")

st.title("📱 My 경제 대시보드")
st.caption("비트코인, 주요 주식 및 7일간의 트렌드 차트")
st.markdown("---")

with st.spinner("7일간의 금융 데이터를 분석 중입니다..."):
    # 1. 비트코인 7일치 데이터 가져오기
    btc_hist = yf.Ticker("BTC-USD").history(period="7d")
    btc_now = btc_hist['Close'].iloc[-1]
    btc_prev = btc_hist['Close'].iloc[-2]
    btc_diff = btc_now - btc_prev

    # 2. 애플 7일치 데이터 가져오기
    appl_hist = yf.Ticker("AAPL").history(period="7d")
    appl_now = appl_hist['Close'].iloc[-1]
    appl_prev = appl_hist['Close'].iloc[-2]
    appl_diff = appl_now - appl_prev

    # 3. 삼성전자 7일치 데이터 가져오기
    ss_hist = yf.Ticker("005930.KS").history(period="7d")
    ss_now = ss_hist['Close'].iloc[-1]
    ss_prev = ss_hist['Close'].iloc[-2]
    ss_diff = ss_now - ss_prev

# --- 화면 배치 시작 ---

# [섹션 1] 암호화폐 & 미국 증시
st.subheader("🪙 비트코인 & 🇺🇸 애플 (최근 7일 흐름)")
col1, col2 = st.columns(2)

with col1:
    st.metric(label="비트코인 (BTC)", value=f"${btc_now:,.0f}", delta=f"${btc_diff:,.0f}")
    # 비트코인 7일간의 종가(Close) 흐름을 선 그래프로 그리기
    st.line_chart(btc_hist['Close'], height=150) 

with col2:
    st.metric(label="애플 (AAPL)", value=f"${appl_now:,.2f}", delta=f"${appl_diff:,.2f}")
    # 애플 7일간의 종가(Close) 흐름을 선 그래프로 그리기
    st.line_chart(appl_hist['Close'], height=150)

st.markdown("---")

# [섹션 2] 한국 증시
st.subheader("🇰🇷 삼성전자 (최근 7일 흐름)")
st.metric(label="삼성전자 (005930)", value=f"{ss_now:,.0f} 원", delta=f"{ss_diff:,.0f} 원")
# 삼성전자 7일간의 종가(Close) 흐름을 선 그래프로 그리기
st.line_chart(ss_hist['Close'], height=150)

st.markdown("---")
if st.button("🔄 실시간 시세 새로고침"):
    st.rerun()