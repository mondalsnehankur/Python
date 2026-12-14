import pandas as pd
import plotly.express as px
import streamlit as st
from database import get_quiz_attempts, get_study_sessions


def show_analytics():
    st.title("📊 Learning Analytics")
    st.caption("A compact overview of your quiz performance and study habits.")

    attempts = get_quiz_attempts()
    sessions = get_study_sessions()
    template = "plotly_dark" if st.context.theme == "dark" else "plotly_white"

    if not attempts and not sessions:
        st.info("Your analytics will appear after you complete a quiz or record a study session.")
        return

    if attempts:
        q = pd.DataFrame([dict(row) for row in attempts])
        q["attempted_at"] = pd.to_datetime(q["attempted_at"])
        avg = q["percentage"].mean()
        best = q["percentage"].max()

        st.subheader("Quiz performance")
        m1, m2, m3 = st.columns(3)
        m1.metric("Quiz attempts", len(q))
        m2.metric("Average accuracy", f"{avg:.1f}%")
        m3.metric("Best result", f"{best:.1f}%")

        topic = q.groupby("topic", as_index=False)["percentage"].mean().sort_values("percentage")

        # Display two charts side by side to keep the page compact.
        left, right = st.columns(2)
        with left:
            fig = px.bar(topic, x="percentage", y="topic", orientation="h", range_x=[0, 100],
                         text_auto=".1f", title="Average score by topic",
                         labels={"topic": "Topic", "percentage": "Score (%)"})
            fig.update_layout(template=template, height=300, margin=dict(t=55, b=35, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)
        with right:
            fig = px.line(q.sort_values("attempted_at"), x="attempted_at", y="percentage",
                          color="topic", markers=True, range_y=[0, 100],
                          title="Performance over time",
                          labels={"attempted_at": "Date", "percentage": "Score (%)", "topic": "Topic"})
            fig.update_layout(template=template, height=300, margin=dict(t=55, b=35, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)

        left, right = st.columns(2)
        with left:
            fig = px.histogram(q, x="percentage", nbins=10, title="Score distribution",
                               labels={"percentage": "Score (%)"})
            fig.update_layout(template=template, height=280, margin=dict(t=55, b=35, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)
        with right:
            fig = px.pie(topic, names="topic", values="percentage", hole=0.48,
                         title="Topic score comparison")
            fig.update_layout(template=template, height=280, margin=dict(t=55, b=20, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)

        strongest, weakest = topic.iloc[-1], topic.iloc[0]
        c1, c2 = st.columns(2)
        c1.metric("Strongest topic", strongest["topic"], f'{strongest["percentage"]:.1f}%')
        c2.metric("Topic to revisit", weakest["topic"], f'{weakest["percentage"]:.1f}%')

        if avg >= 80:
            st.success("Your average is strong. Try applying these concepts in the ML Playground.")
        elif avg >= 60:
            st.info(f'Focus your next revision session on **{weakest["topic"]}**.')
        else:
            st.warning(f'Consider revisiting **{weakest["topic"]}** and reviewing quiz explanations.')

        with st.expander("View complete quiz history"):
            history = q[["attempted_at", "topic", "score", "total", "percentage"]].sort_values(
                "attempted_at", ascending=False
            ).rename(columns={"attempted_at": "Date", "topic": "Topic", "score": "Correct",
                              "total": "Questions", "percentage": "Score (%)"})
            st.dataframe(history, use_container_width=True, hide_index=True)

    if sessions:
        s = pd.DataFrame([dict(row) for row in sessions])
        s["studied_on"] = pd.to_datetime(s["studied_on"])
        daily = s.groupby(s["studied_on"].dt.date)["minutes"].sum().reset_index()
        daily.columns = ["studied_on", "minutes"]

        st.divider()
        st.subheader("Study habits")
        total = int(s["minutes"].sum())
        hours, minutes = divmod(total, 60)
        m1, m2 = st.columns(2)
        m1.metric("Total study time", f"{hours}h {minutes}m")
        m2.metric("Study sessions", len(s))

        left, right = st.columns(2)
        with left:
            fig = px.bar(daily, x="studied_on", y="minutes", title="Study time by day",
                         labels={"studied_on": "Date", "minutes": "Minutes"}, text="minutes")
            fig.update_layout(template=template, height=300, margin=dict(t=55, b=35, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)
        with right:
            topic_time = s.groupby("topic", as_index=False)["minutes"].sum()
            fig = px.pie(topic_time, names="topic", values="minutes", hole=0.48,
                         title="Study time by topic")
            fig.update_layout(template=template, height=300, margin=dict(t=55, b=20, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)
