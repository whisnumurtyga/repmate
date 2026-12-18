from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import streamlit as st

from components.progress import confirm_reset, render_summary
from components.workout_card import render_exercise
from utils.workout_loader import load_workouts, set_count


APP_NAME = "RepMate"
TAGLINE = "Your Personal Gym Companion."
APP_DIR = Path(__file__).resolve().parent
MONTHS = (
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
)

st.set_page_config(
    page_title=f"{APP_NAME} — {TAGLINE.removesuffix('.')}",
    page_icon="🏋️",
    menu_items={"About": f"**{APP_NAME}**\n\n{TAGLINE}"},
)
st.html(APP_DIR / "assets" / "repmate.css")

workouts = load_workouts()
st.session_state.setdefault("workout_progress", {})

today = datetime.now(ZoneInfo("Asia/Jakarta")).date()
display_date = f"{today.day} {MONTHS[today.month - 1]} {today.year}"
st.html(
    f"""
    <header class="repmate-header">
      <div class="repmate-brand">
        <span class="repmate-mark" aria-hidden="true">🏋️</span>
        <div>
          <h1>{APP_NAME}</h1>
          <p>{TAGLINE}</p>
        </div>
      </div>
      <div class="repmate-schedule">
        <time datetime="{today.isoformat()}">{display_date}</time>
        <span>06:00–07:00 WIB</span>
      </div>
    </header>
    """
)

with st.container(key="workout-picker"):
    workout_id = st.segmented_control(
        "Pilih latihan",
        list(workouts),
        default=next(iter(workouts)),
        required=True,
        format_func=str.upper,
        key="workout",
        width="stretch",
        wrap=False,
    )
workout = workouts[workout_id]
exercises = workout["exercises"]
done = st.session_state.workout_progress.setdefault(workout_id, set())

intro_limit = None
if "intro_sets" in workout:
    st.session_state.setdefault("leg_intro_widget", st.session_state.get("leg_intro", False))
    intro_enabled = st.toggle(
        "Mode pengenalan",
        help=f"{workout['intro_sets']} set per blok selama dua minggu pertama.",
        key="leg_intro_widget",
    )
    st.session_state.leg_intro = intro_enabled
    if intro_enabled:
        intro_limit = workout["intro_sets"]

render_summary(workout, done, intro_limit)

if workout.get("notes"):
    with st.expander("Catatan latihan", icon=":material/info:"):
        st.markdown("\n".join(f"- {line}" for line in workout["notes"]))

with st.container(
    horizontal=True,
    horizontal_alignment="distribute",
    vertical_alignment="center",
    key="exercise-toolbar",
):
    st.header("Daftar latihan", anchor=False)
    if st.button(
        "Reset latihan",
        icon=":material/restart_alt:",
        key="reset_workout",
        disabled=not done,
    ):
        confirm_reset(workout_id, workout)

for exercise in exercises:
    render_exercise(workout_id, exercise, set_count(exercise, intro_limit), done)
