import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Recruit Searching", layout="wide")
st.title("Title")

def load_csv(path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(path)
    except Exception as e:
        st.error(f"CSV 로딩 실패: {path} / {e}")
        return pd.DataFrame(columns=["Site","Col_Company","Col_Recruit","Col_detail","Col_url"])

if st.button("Recruit Searching"):
    df_job = load_csv("data_tmp/data_jobkorea.csv")
    df_sara = load_csv("data_tmp/data_saramin.csv")

    df = pd.concat([df_job, df_sara], ignore_index=True)

    # (선택) 컬럼 순서 정리
    wanted_cols = ["Site", "Col_Company", "Col_Recruit", "Col_detail", "Col_url"]
    df = df[[c for c in wanted_cols if c in df.columns]]

    st.subheader("Title")
    st.dataframe(df, use_container_width=True)

    # 집계표
    summary = df.groupby("Site").size().reset_index(name="Count")
    total = summary["Count"].sum()
    summary["Ratio"] = (summary["Count"] / total * 100).round(2) if total else 0

    st.dataframe(summary, use_container_width=False)

    # 파이차트
    st.markdown("**Recruitment Ratio**")
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.pie(
        summary["Count"],
        labels=summary["Site"],
        autopct="%1.1f%%",
        startangle=90
    )
    ax.axis("equal")
    st.pyplot(fig)
else:
    st.write("버튼을 클릭하면 채용공고를 수집한 결과를 표시합니다.")