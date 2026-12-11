"""Interactive quiz widget for the Linux book notebooks."""

import ipywidgets as widgets
from IPython.display import display

_score = {"correct": 0, "total": 0}


def get_score():
    """Return (correct, total) for the current session."""
    return _score["correct"], _score["total"]


def render_quiz(quiz: dict):
    """Display an interactive multiple-choice quiz."""
    question = quiz["question"]
    choices = quiz["choices"]
    correct_idx = quiz["answer"]
    hint = quiz.get("hint", "")
    context = quiz.get("context", "")

    title = widgets.HTML(
        value=(
            "<h4 style='margin-bottom:4px'>Quiz</h4>"
            f"<p style='font-size:14px'>{question}</p>"
        )
    )
    radios = widgets.RadioButtons(
        options=[(c, i) for i, c in enumerate(choices)],
        value=None,
        layout=widgets.Layout(width="auto"),
    )
    check_btn = widgets.Button(
        description="Check",
        button_style="primary",
        layout=widgets.Layout(width="100px"),
    )
    feedback = widgets.HTML(value="")
    answered = {"done": False}

    def on_check(_):
        if answered["done"]:
            return
        sel = radios.value
        if sel is None:
            feedback.value = "<i>Select an answer first.</i>"
            return
        _score["total"] += 1
        if sel == correct_idx:
            _score["correct"] += 1
            msg = "<span style='color:green; font-weight:bold'>Correct.</span>"
            if context:
                msg += (
                    "<br/><span style='color:#555; font-size:13px'>"
                    f"{context}</span>"
                )
            feedback.value = msg
            answered["done"] = True
            check_btn.disabled = True
            radios.disabled = True
        else:
            msg = "<span style='color:#a33; font-weight:bold'>Not quite.</span>"
            if hint:
                msg += (
                    "<br/><span style='color:#666; font-size:13px'>"
                    f"Hint: {hint}</span>"
                )
            feedback.value = msg

    check_btn.on_click(on_check)
    box = widgets.VBox(
        [title, radios, check_btn, feedback],
        layout=widgets.Layout(
            border="1px solid #1a6b6b",
            padding="8px",
            margin="6px 0",
        ),
    )
    display(box)
