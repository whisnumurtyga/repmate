from html import escape

import streamlit as st

from utils.workout_loader import set_count


def checkbox_key(workout_id, exercise_id, index):
    return f"set_{workout_id}_{exercise_id}_{index}"


def update_set(workout_id, exercise_id, index):
    done = st.session_state.workout_progress[workout_id]
    if st.session_state[checkbox_key(workout_id, exercise_id, index)]:
        done.add((exercise_id, index))
    else:
        done.discard((exercise_id, index))


def render_summary(workout, done, intro_limit):
    exercises = workout["exercises"]
    active_sets = {
        (exercise["id"], index)
        for exercise in exercises
        for index in range(set_count(exercise, intro_limit))
    }
    completed = len(done & active_sets)
    total = len(active_sets)
    progress = completed / total if total else 0
    percent = round(progress * 100)
    muscles = escape(" · ".join(workout["target_muscles"]))

    with st.container(border=True, key="workout-summary", gap="small"):
        st.html(
            f"""
            <div class="repmate-summary">
              <div>
                <h2>{escape(workout["name"])}</h2>
                <p>Target · {muscles}</p>
              </div>
              <dl>
                <div><dt>Blok latihan</dt><dd>{len(exercises)}</dd></div>
                <div><dt>Set utama</dt><dd>{total}</dd></div>
                <div><dt>Estimasi</dt><dd>{workout["duration_minutes"]} mnt</dd></div>
              </dl>
            </div>
            <div class="repmate-progress">
              <span>Progres latihan</span><strong>{percent}%</strong>
            </div>
            """
        )
        st.progress(progress, text=f"{completed} dari {total} set selesai")
        if total and completed == total:
            st.success("Semua set selesai. Latihan tuntas!", icon=":material/check_circle:")


@st.dialog("Reset latihan?")
def confirm_reset(workout_id, workout):
    st.write(f"Kosongkan semua centang set untuk {workout['name']}?")
    with st.container(horizontal=True, horizontal_alignment="right"):
        if st.button("Batal", key="cancel_reset"):
            st.rerun()
        if st.button("Ya, reset", type="primary", key="confirm_reset"):
            st.session_state.workout_progress[workout_id].clear()
            for exercise in workout["exercises"]:
                for index in range(exercise["sets"]):
                    st.session_state[checkbox_key(workout_id, exercise["id"], index)] = False
            st.rerun()
