import streamlit as st

st.set_page_config(page_title="어휘 확장 학습 앱", page_icon="🌱")

st.title("🌱 어휘 확장 학습 앱")

st.write("단어를 입력하면 관련 어휘를 확장해서 보여줘요!")

word = st.text_input("단어를 입력하세요")

# 어휘 데이터
vocab = {
    "행복": {
        "유의어": ["기쁨", "즐거움", "뿌듯함"],
        "반의어": ["슬픔", "우울"],
        "관련어": ["웃음", "친구", "선물"],
        "예문": "친구를 만나서 행복했어요."
    },
    "슬픔": {
        "유의어": ["우울", "비애"],
        "반의어": ["행복"],
        "관련어": ["눈물", "이별"],
        "예문": "영화를 보고 슬퍼졌어요."
    },
    "화남": {
        "유의어": ["분노", "짜증"],
        "반의어": ["평온", "행복"],
        "관련어": ["소리치다", "불만"],
        "예문": "동생이 장난감을 망가뜨려서 화가 났어요."
    }
}

if word:
    if word in vocab:
        st.subheader(f"'{word}' 어휘 확장")

        st.write("👉 유의어:", ", ".join(vocab[word]["유의어"]))
        st.write("👉 반의어:", ", ".join(vocab[word]["반의어"]))
        st.write("👉 관련어:", ", ".join(vocab[word]["관련어"]))
        st.write("👉 예문:", vocab[word]["예문"])

        st.divider()

        # 퀴즈
        st.subheader("🎯 퀴즈")

        correct_answer = vocab[word]["반의어"][0]
        options = vocab[word]["유의어"] + [correct_answer]

        answer = st.radio(f"'{word}'의 반의어는?", options)

        if answer:
            if answer == correct_answer:
                st.success("정답입니다! 👏")
            else:
                st.error("틀렸어요 😢")

    else:
        st.warning("아직 등록되지 않은 단어예요 😢")
