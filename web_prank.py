import streamlit as st
import time

# 웹사이트 설정
st.set_page_config(page_title="2026 행운의 복주머니", page_icon="🧧")

st.title("🧧 2026 신년 행운 사다리")
st.subheader("번호를 하나 선택하세요. 당신의 1년 운세가 결정됩니다!")

# 1~5번 버튼 만들기
cols = st.columns(5)
for i, col in enumerate(cols):
    if col.button(f"{i+1}번"):
        with st.status("당신의 운세를 분석하는 중...", expanded=True) as status:
            st.write("사다리 타는 중... 🏃‍♂️")
            time.sleep(1.5)
            st.write("우주 기운 모으는 중... ✨")
            time.sleep(1.5)
            status.update(label="분석 완료!", state="complete", expanded=False)
        
        st.balloons() # 축하 풍선
        st.error("🚨 [당첨] 당신은 '세상에서 제일가는 바보'로 선정되었습니다! 😜")
        
        # 낚시 짤방
        st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNHJueXF4ZzR6ZzR6ZzR6ZzR6ZzR6ZzR6ZzR6ZzR6ZzR6ZzR6JmVwPXYxX2ludGVybmFsX2dpZl9ieV9pZ29yJmN0PWc/3o7TKVUn7iM8FMEU24/giphy.gif")