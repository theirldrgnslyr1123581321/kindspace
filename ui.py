# ui.py - small helpers that make the app look nice
# They use HTML + my style.css file.

import html
import os
import streamlit as st


def load_style():
    # Reads style.css and adds it to the page.
    css_file = os.path.join(os.path.dirname(__file__), "style.css")
    file = open(css_file, "r", encoding="utf-8")
    css = file.read()
    file.close()
    st.markdown("<style>" + css + "</style>", unsafe_allow_html=True)


def card(title, text, kind="info"):
    # Shows a coloured card.
    # kind can be: "kind" (green), "warn" (orange), "help" (blue), "info" (beige), "dark" (navy)
    # html.escape() makes sure text from the AI can't break my page.
    safe_title = html.escape(title)
    safe_text = html.escape(text)
    safe_text = safe_text.replace("\n", "<br>")   # so new lines show as new lines
    st.markdown(
        '<div class="card card-' + kind + '">'
        + '<div class="card-title">' + safe_title + '</div>'
        + '<div class="card-text">' + safe_text + '</div>'
        + '</div>',
        unsafe_allow_html=True,
    )
