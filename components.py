"""HTML pieces for the page. No detection logic lives here."""
from html import escape
from pathlib import Path


def load_css():
    css = (Path(__file__).parent / "style.css").read_text(encoding="utf-8")
    return f"<style>{css}</style>"


def verdict(label, spam_pct, normal_pct):
    if label == "SPAM":
        kind, title, note = "spam", "Spam", "Don't click links or share passwords or OTPs."
    elif label == "NOT SPAM":
        kind, title, note = "safe", "Not spam", "This reads like a normal message."
    else:
        kind, title, note = "unsure", "Unsure", "None of these words appear in the training emails."
    return f"""
<div class="verdict {kind}" role="status">
<h2>{title}</h2>
<p>{note}</p>
<div class="meter" aria-hidden="true"><span style="width:{spam_pct:.1f}%"></span></div>
<div class="legend"><span>Spam {spam_pct:.1f}%</span><span>Not spam {normal_pct:.1f}%</span></div>
</div>"""


def word_table(words, spam_counts, normal_counts):
    rows = "".join(
        f"<tr><th scope='row'>{escape(w)}</th>"
        f"<td class='s'>{spam_counts.get(w, 0)}</td>"
        f"<td class='n'>{normal_counts.get(w, 0)}</td></tr>"
        for w in sorted(set(words))
    )
    return (
        "<table class='words'><thead><tr><th>Word</th><th>In spam emails</th>"
        f"<th>In normal emails</th></tr></thead><tbody>{rows}</tbody></table>"
    )
