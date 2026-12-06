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


# The floating "kindness lights" in the background.
# Each light is: [how far from the left (%), size (px), seconds to float up, wait before starting]
LIGHTS = [
    [5, 10, 18, 0], [12, 6, 24, 4], [20, 14, 20, 9], [28, 8, 26, 2],
    [37, 5, 22, 12], [45, 12, 19, 6], [53, 7, 25, 15], [61, 10, 21, 3],
    [70, 6, 23, 10], [78, 13, 20, 7], [86, 8, 27, 1], [94, 11, 22, 13],
]
# Each speech bubble is: [how far from the top (%), seconds to float across, wait before starting]
BUBBLES = [[18, 60, 0], [55, 75, 20], [80, 68, 40]]


def night_sky():
    # Adds the floating lights and bubbles to the page.
    # They are only decoration (style.css makes them move).
    parts = '<div class="sky">'
    for light in LIGHTS:
        parts = parts + ('<span class="light" style="left:' + str(light[0]) + '%;width:' + str(light[1])
                         + 'px;height:' + str(light[1]) + 'px;animation-duration:' + str(light[2])
                         + 's;animation-delay:' + str(light[3]) + 's"></span>')
    for bubble in BUBBLES:
        parts = parts + ('<span class="bubble" style="top:' + str(bubble[0]) + '%;left:-90px;animation-duration:'
                         + str(bubble[1]) + 's;animation-delay:' + str(bubble[2]) + 's"></span>')
    parts = parts + '</div>'
    st.markdown(parts, unsafe_allow_html=True)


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
