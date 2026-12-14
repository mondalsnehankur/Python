import random
import streamlit as st
from quiz_data import QUIZZES
from database import save_quiz_attempt

def show_quizzes():
    st.title("📝 Quizzes & Assessments")
    st.write("Choose a topic and test your understanding. Your results are saved for future analysis.")

    topic = st.selectbox("Select a quiz topic", list(QUIZZES.keys()))
    difficulty_note = "Each topic currently contains four beginner-to-intermediate questions."
    st.caption(difficulty_note)

    quiz_key = f"quiz_{topic}"
    result_key = f"result_{topic}"

    if st.button("Start / Restart quiz", type="primary"):
        questions = QUIZZES[topic].copy()
        random.shuffle(questions)
        st.session_state[quiz_key] = questions
        st.session_state.pop(result_key, None)

    questions = st.session_state.get(quiz_key)
    if not questions:
        st.info("Select a topic and click **Start / Restart quiz** to begin.")
        return

    with st.form(f"quiz_form_{topic}"):
        answers = {}
        for i, question in enumerate(questions):
            st.markdown(f"**Q{i + 1}. {question['q']}**")
            answers[i] = st.radio(
                "Choose one answer",
                question["options"],
                key=f"{quiz_key}_answer_{i}",
                index=None,
                label_visibility="collapsed"
            )
            st.divider()
        submitted = st.form_submit_button("Submit answers", type="primary")

    if submitted:
        unanswered = [i for i, answer in answers.items() if answer is None]
        if unanswered:
            st.warning("Please answer every question before submitting.")
        else:
            score = sum(answers[i] == q["answer"] for i, q in enumerate(questions))
            review = [
                {"question": q["q"], "selected": answers[i], "correct": q["answer"], "why": q["why"]}
                for i, q in enumerate(questions)
            ]
            save_quiz_attempt(topic, score, len(questions), review)
            st.session_state[result_key] = {"score": score, "total": len(questions), "review": review}

    result = st.session_state.get(result_key)
    if result:
        percentage = result["score"] / result["total"] * 100
        st.subheader("Your result")
        st.metric("Score", f"{result['score']} / {result['total']}", f"{percentage:.0f}%")
        if percentage >= 80:
            st.success("Excellent work! You have a strong understanding of this topic.")
        elif percentage >= 50:
            st.info("Good attempt. Review the explanations and try again.")
        else:
            st.warning("Keep practising. Revisit the learning module and attempt the quiz again.")
        st.subheader("Answer review")
        for i, item in enumerate(result["review"], 1):
            st.markdown(f"**{i}. {item['question']}**")
            if item["selected"] == item["correct"]:
                st.success(f"Correct: {item['correct']}")
            else:
                st.error(f"Your answer: {item['selected']} · Correct answer: {item['correct']}")
            st.caption(item["why"])
