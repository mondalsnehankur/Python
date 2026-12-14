import pandas as pd
import plotly.express as px
import streamlit as st
from content import MODULES, all_lessons
from database import get_dashboard_stats, get_recent_activity, get_quiz_attempts, get_completed_lessons


def _chart_style(fig, height=285):
    fig.update_layout(
        template="plotly_white", height=height, paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=48, b=24, l=12, r=12),
        font=dict(family="Arial, sans-serif", color="#647084", size=11),
        title=dict(font=dict(size=14, color="#263449")),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor="#e8edf3")
    fig.update_yaxes(gridcolor="#edf0f4", zeroline=False)
    return fig


def show_dashboard():
    stats = get_dashboard_stats(len(all_lessons()))
    completed_ids = get_completed_lessons()
    pending = [lesson for lesson in all_lessons() if lesson["id"] not in completed_ids]
    attempts = get_quiz_attempts()

    st.markdown(
        "<div class='hero-panel'><div class='eyebrow'>YOUR LEARNING SPACE</div>"
        "<h1>Build skills. Explore ideas. Make progress.</h1>"
        "<p>Welcome to your machine-learning workspace. Continue a lesson, experiment with an algorithm, "
        "or use your learning insights to decide what comes next.</p></div>",
        unsafe_allow_html=True,
    )

    st.markdown("<div class='section-kicker'>AT A GLANCE</div>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Learning progress", f"{stats['completion']:.0f}%", f"{stats['completed']} of {stats['total_lessons']} lessons")
    c2.metric("Average quiz score", f"{stats['avg_score']:.1f}%", "Across all attempts" if attempts else "No attempts yet")
    c3.metric("Quiz attempts", stats["attempts"], "Keep practising")
    hours, mins = divmod(stats["study_minutes"], 60)
    c4.metric("Time invested", f"{hours}h {mins}m", "Total recorded study time")

    st.write("")
    main_col, side_col = st.columns([1.85, 1], gap="large")
    with main_col:
        with st.container(border=True):
            top_l, top_r = st.columns([3, 1])
            with top_l:
                st.markdown("### Continue your learning")
                st.caption("Pick up where you left off and keep your momentum going.")
            with top_r:
                st.markdown("<div style='text-align:right;padding-top:8px'><span class='tag'>LEARNING PATH</span></div>", unsafe_allow_html=True)
            st.progress(stats["completion"] / 100)
            st.caption(f"{stats['completed']} completed · {stats['total_lessons'] - stats['completed']} remaining")
            if pending:
                next_lesson = pending[0]
                st.markdown(f"**Recommended next:** {next_lesson['title']}  ")
                st.caption(next_lesson["module"])
                if st.button("Continue learning  →", type="primary", key="dashboard_continue"):
                    st.session_state["main_navigation"] = "📚  Learning centre"
                    st.rerun()
            else:
                st.success("You've completed every lesson. Try a new experiment in the ML laboratory.")
                if st.button("Open ML laboratory", key="dashboard_lab"):
                    st.session_state["main_navigation"] = "🧪  ML laboratory"
                    st.rerun()

        with st.container(border=True):
            st.markdown("### Your study activity")
            st.caption("Minutes spent learning over the last seven days.")
            activity = get_recent_activity(7)
            days = pd.date_range(end=pd.Timestamp.today().normalize(), periods=7)
            activity_map = {row["studied_on"]: row["minutes"] for row in activity}
            df = pd.DataFrame({"Day": [d.strftime("%a") for d in days], "Minutes": [activity_map.get(d.date().isoformat(), 0) for d in days]})
            fig = px.bar(df, x="Day", y="Minutes", text="Minutes", color="Minutes", color_continuous_scale=["#f8dfb5", "#e69a36"])
            fig.update_traces(marker_line_width=0, textposition="outside", cliponaxis=False)
            fig.update_coloraxes(showscale=False)
            fig.update_layout(title=None, yaxis_title="Minutes", xaxis_title=None, bargap=.48)
            st.plotly_chart(_chart_style(fig, 245), use_container_width=True, config={"displayModeBar": False})

    with side_col:
        with st.container(border=True):
            st.markdown("### Quick access")
            st.caption("Jump straight into an activity.")
            for label, page, key in [
                ("📖  Explore lessons", "📚  Learning centre", "qa_learn"),
                ("✍️  Take a quiz", "📝  Quizzes", "qa_quiz"),
                ("⚗️  Try an algorithm", "🧪  ML laboratory", "qa_lab"),
                ("📈  View insights", "📊  Analytics", "qa_analytics"),
            ]:
                if st.button(label, use_container_width=True, key=key):
                    st.session_state["main_navigation"] = page
                    st.rerun()

        with st.container(border=True):
            st.markdown("### Learning modules")
            st.caption("Your course is organised into focused topics.")
            for module in MODULES:
                ids = [lesson[0] for lesson in module["lessons"]]
                done = sum(lesson_id in completed_ids for lesson_id in ids)
                total = len(ids)
                st.markdown(f"**{module['title']}**")
                st.progress(done / total if total else 0)
                st.caption(f"{done}/{total} lessons · {module['level']}")

    with st.container(border=True):
        st.markdown("### Recent quiz performance")
        st.caption("A quick view of how your understanding is developing.")
        if attempts:
            qdf = pd.DataFrame([dict(row) for row in attempts[-12:]])
            qdf["Attempt"] = range(1, len(qdf) + 1)
            fig = px.line(qdf, x="Attempt", y="percentage", color="topic", markers=True, range_y=[0, 105], labels={"percentage": "Score (%)", "topic": "Topic"})
            fig.update_traces(line=dict(width=2.5), marker=dict(size=8))
            st.plotly_chart(_chart_style(fig, 250), use_container_width=True, config={"displayModeBar": False})
        else:
            st.markdown("<div class='soft-note'>Your quiz performance chart will appear here after your first assessment. Start with a short topic quiz to build your learning history.</div>", unsafe_allow_html=True)
