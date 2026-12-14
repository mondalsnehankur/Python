import streamlit as st
from content import MODULES,all_lessons
from database import get_completed_lessons,mark_lesson_complete,save_study_session

def show_learning():
    st.title("📚 Learn Machine Learning")
    st.write("Follow the modules in order, or choose a topic you want to revise.")
    completed=get_completed_lessons(); lessons=all_lessons(); progress=len(completed)/len(lessons) if lessons else 0
    st.progress(progress,text=f"{len(completed)} of {len(lessons)} lessons completed")
    search=st.text_input("🔎 Find a lesson",placeholder="Search Python, regression, clustering...")
    level=st.selectbox("Filter by level",["All levels","Beginner","Intermediate"]); shown=0
    for module in MODULES:
        if level!="All levels" and module['level']!=level: continue
        matching=[x for x in module['lessons'] if not search or search.lower() in (x[1]+" "+x[2]+" "+module['title']).lower()]
        if not matching: continue
        shown+=len(matching); done=sum(1 for x in matching if x[0] in completed)
        with st.expander(f"{module['title']} · {module['level']} · {done}/{len(matching)} completed"):
            for lesson_id,title,description in matching:
                st.markdown(f"#### {title}"); st.write(description)
                if lesson_id in completed: st.success("✓ Completed")
                elif st.button("Mark lesson complete",key=f"complete_{lesson_id}"):
                    mark_lesson_complete(lesson_id); st.toast("Lesson progress saved!"); st.rerun()
                st.divider()
    if shown==0: st.warning("No lessons match your search. Try another keyword or filter.")
    st.divider(); st.subheader("⏱️ Record study time")
    st.caption("Log the time you spent learning. This contributes to your activity charts.")
    with st.form("study_session_form"):
        topic=st.selectbox("Study topic",[m['title'] for m in MODULES]); minutes=st.number_input("Time spent (minutes)",1,600,30,5)
        submitted=st.form_submit_button("Save study session",type="primary")
    if submitted: save_study_session(topic,int(minutes)); st.success(f"Saved {int(minutes)} minutes for {topic}.")
