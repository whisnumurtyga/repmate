from html import escape
from pathlib import Path

import streamlit as st
from PIL import Image

from components.progress import checkbox_key, update_set


ASSET_DIR = Path(__file__).resolve().parents[1] / "assets" / "exercises"
METHOD_NOTES = {
    "Ascending Pyramid": "Tambah beban saat repetisi berkurang pada set berikutnya.",
    "Superset": "Selesaikan gerakan A lalu B sebelum istirahat dan mencentang set.",
    "Drop Set": "Selesaikan seluruh tahap beban tanpa istirahat sebelum mencentang set.",
    "Unilateral Training": "Latih setiap sisi secara terpisah.",
}


def reps_for_set(value, index):
    if isinstance(value, list):
        value = value[index] if index < len(value) else None
    return f"{value} rep" if value is not None else "rep belum ditentukan"


def describe_load(movement, index):
    reps = reps_for_set(movement.get("reps"), index)
    weight = movement.get("weight_kg")
    if movement.get("per_leg"):
        reps += "/kaki"
    if weight is not None:
        load = f"{weight:g} kg" if weight else "tanpa beban"
        return f"{load} · {reps}"
    return reps


def describe_set(exercise, index):
    if exercise.get("sub_exercises"):
        return "  •  ".join(
            f"{letter} {describe_load(movement, index)}"
            for letter, movement in zip("AB", exercise["sub_exercises"])
        )
    if exercise.get("drop_set_stages"):
        return " → ".join(describe_load(stage, index) for stage in exercise["drop_set_stages"])
    return describe_load(exercise, index)


def show_reference(movement):
    image_path = movement.get("image_path")
    image = None
    if image_path:
        try:
            with Image.open(ASSET_DIR / image_path) as source:
                image = source.copy()
        except OSError:
            pass

    if image is not None:
        st.image(image, alt=f"Posisi awal dan akhir untuk {movement['name']}", width=520)
        st.html('<div class="repmate-reference-labels"><span>Posisi awal</span><span>Posisi akhir</span></div>')
        if movement.get("image_note"):
            st.caption(movement["image_note"])
        if movement.get("image_source"):
            source = movement["image_source"]
            st.caption(
                f"Gambar oleh [{source['author']}]({source['url']}) "
                f"· [{source['license']}]({source['license_url']})"
            )
    else:
        st.caption(":material/image_not_supported: Gambar referensi belum tersedia.")
    if movement.get("reference_url"):
        st.link_button("Buka referensi", movement["reference_url"], icon=":material/open_in_new:")


def show_guide(exercise, movements, card_key):
    guide = st.expander(
        "Panduan & referensi",
        icon=":material/menu_book:",
        key=f"guide_{card_key}",
        on_change="rerun",
    )
    if not guide.open:
        return

    with guide:
        for movement in movements:
            st.markdown(f"**{movement['name']}**")
            if movement.get("pending_definition"):
                st.caption("Gerakan belum ditentukan.")
            if movement.get("setup_notes"):
                st.markdown("**Pengaturan alat**\n\n" + "\n".join(
                    f"- {line}" for line in movement["setup_notes"]
                ))
            if movement.get("instructions"):
                st.markdown("**Cara melakukan**\n\n" + "\n".join(
                    f"- {line}" for line in movement["instructions"]
                ))
            show_reference(movement)
        if exercise.get("technique_notes"):
            st.markdown("**Catatan teknik**\n\n" + "\n".join(
                f"- {line}" for line in exercise["technique_notes"]
            ))
        if exercise.get("running_benefit"):
            st.markdown(f"**Manfaat untuk lari**  \n{exercise['running_benefit']}")


def render_exercise(workout_id, exercise, sets, done):
    exercise_id = exercise["id"]
    card_key = f"{workout_id}_{exercise_id}"
    movements = exercise.get("sub_exercises") or [exercise]
    card_complete = all((exercise_id, index) in done for index in range(sets))

    with st.container(border=True, key=f"exercise-card_{card_key}", gap="small"):
        completion = '<span class="repmate-done">✓ Selesai</span>' if card_complete else ""
        st.html(
            f"""
            <div class="repmate-exercise-heading">
              <span class="repmate-order" aria-label="Latihan {exercise['order']}">{exercise['order']:02d}</span>
              <h3>{escape(exercise['name'])}</h3>
              {completion}
            </div>
            """
        )

        for index, movement in enumerate(movements):
            equipment = movement.get("equipment", exercise.get("equipment"))
            targets = movement.get("target_muscles", exercise.get("target_muscles", []))
            prefix = f"**{'AB'[index]}. {movement['name']}**  \n" if len(movements) > 1 else ""
            if movement.get("pending_definition"):
                st.markdown(f"{prefix}Gerakan belum ditentukan.")
            else:
                st.markdown(f"{prefix}{equipment} · {', '.join(targets)}")

        with st.container(horizontal=True, gap="small"):
            st.badge(exercise["method"], color="green")
            st.badge(f"{sets} set", color="gray")
        st.caption(METHOD_NOTES[exercise["method"]])
        if exercise.get("suggested_weights"):
            st.caption("Beban yang ditampilkan adalah saran awal dan belum dikonfirmasi.")

        for index in range(sets):
            key = checkbox_key(workout_id, exercise_id, index)
            st.session_state.setdefault(key, (exercise_id, index) in done)
            st.checkbox(
                f"**Set {index + 1}** — {describe_set(exercise, index)}",
                key=key,
                on_change=update_set,
                args=(workout_id, exercise_id, index),
                width="stretch",
            )

        show_guide(exercise, movements, card_key)
