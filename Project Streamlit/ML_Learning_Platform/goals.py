import streamlit as st
from database import get_dashboard_stats
from content import all_lessons

def show_goals():
    st.title("🎯 Goals & Milestones")
    st.write("Track small milestones and build a consistent learning routine.")
    stats=get_dashboard_stats(len(all_lessons())); a,b,c=st.columns(3)
    a.metric("Lessons completed",f"{stats['completed']} / {stats['total_lessons']}")
    b.metric("Quizzes attempted",stats['attempts'])
    b2=stats['study_minutes']; c.metric("Study time",f"{b2//60}h {b2%60}m")
    st.divider(); st.subheader("Suggested milestones")
    goals=[("Complete 3 lessons",stats['completed']>=3,"Build your foundation by completing three lessons."),("Attempt 3 quizzes",stats['attempts']>=3,"Test your understanding across different topics."),("Study for 2 hours",b2>=120,"Record at least 120 minutes of study time."),("Complete the course",stats['completed']==stats['total_lessons'],"Finish every lesson in the learning library.")]
    for title,achieved,description in goals:
        with st.container(border=True):
            left,right=st.columns([4,1]); left.markdown(f"**{'🏆' if achieved else '🎯'} {title}**"); left.caption(description); right.markdown("**Achieved**" if achieved else "**In progress**")
    st.caption("Milestones are calculated automatically from your saved learning activity.")
