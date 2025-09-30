import streamlit as st

st.title("Sentiment Analyzer")

text = st.text_area("Enter The Review")

def rule_based_sentiment(s):
    s_lower = s.lower()
    positive_words = ["good","great","excellent","love","amazing","best","nice","enjoyed","fantastic","awesome"]
    negative_words = ["bad","worst","boring","terrible","awful","hate","poor","disappoint","waste","slow"]
    pos = sum(s_lower.count(w) for w in positive_words)
    neg = sum(s_lower.count(w) for w in negative_words)
    if pos == neg:
        return "Neutral"
    return "Positive" if pos>neg else "Negative"

if st.button("Predict Sentiment"):
    if text.strip():
        result = rule_based_sentiment(text)
        st.success(result)
    else:
        st.warning("Please enter a review")
