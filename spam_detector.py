# ==============================================================================
# AI SPAM DETECTOR - Explainable Colab Script (Large Verdict Font, Sentences)
# Tech Stack: Python, Pandas, Scikit-learn, kagglehub
# Model: TF-IDF Vectorizer (1–2 n-grams, 5,000 max) + Multinomial Naive Bayes
# ==============================================================================

# 1. IMPORT LIBRARIES
import os
import re
import pandas as pd
import kagglehub

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Optional HTML display for larger font size in Google Colab / Jupyter
try:
    from IPython.display import display, HTML
    HAS_IPYTHON = True
except ImportError:
    HAS_IPYTHON = False


# ANSI color codes for Colab / terminal output
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
AMBER = "\033[38;5;214m"     # Spam signal / warning highlight
RED = "\033[38;5;203m"       # Spam verdict highlight
GREEN = "\033[38;5;82m"      # Safe / Ham signal & verdict highlight
CYAN = "\033[38;5;117m"      # Metadata / label highlight


def print_spaced(text=""):
    """Prints a line followed by one blank line."""
    print(f"{text}\n")


def print_header(title):
    """Prints a clean section banner with blank-line spacing."""
    print_spaced("=" * 72)
    print_spaced(f"{BOLD}{CYAN}  {title}{RESET}")
    print_spaced("=" * 72)


def print_verdict_large(is_spam, spam_prob, ham_prob):
    """Displays the Verdict line in a larger font in Colab/Jupyter (with CLI fallback)."""
    if HAS_IPYTHON:
        verdict_text = "SPAM 🚨" if is_spam else "HAM (Safe) ✅"
        v_color = "#ff6b6b" if is_spam else "#4ade80"
        display(HTML(
            f"<div style='font-size: 20px; font-weight: 700; margin: 6px 0 14px 0; "
            f"font-family: monospace;'>"
            f"<span style='color:#67e8f9;'>Verdict</span>     : "
            f"<span style='color:{v_color}; font-size: 24px;'>{verdict_text}</span>"
            f" &nbsp;|&nbsp; "
            f"<span style='color:#fbbf24;'>Spam: {spam_prob*100:.1f}%</span>"
            f" &nbsp;|&nbsp; "
            f"<span style='color:#4ade80;'>Ham: {ham_prob*100:.1f}%</span>"
            f"</div>"
        ))
    else:
        verdict_colored = (
            f"{BOLD}{RED}SPAM 🚨{RESET}" if is_spam else f"{BOLD}{GREEN}HAM (Safe) ✅{RESET}"
        )
        print_spaced(
            f"{CYAN}Verdict{RESET}     : {verdict_colored}  |  "
            f"{AMBER}Spam: {spam_prob*100:.1f}%{RESET}  |  "
            f"{GREEN}Ham: {ham_prob*100:.1f}%{RESET}"
        )


# 2. LOAD DATA & TRAIN MODEL (Silent — no dataset summary printed)
p1 = kagglehub.dataset_download("uciml/sms-spam-collection-dataset")
df1 = pd.read_csv(os.path.join(p1, "spam.csv"), encoding="latin-1")[["v1", "v2"]]
df1.columns = ["label", "message"]
df1["label_num"] = df1["label"].map({"ham": 0, "spam": 1})
df1 = df1[["label_num", "message"]]

p2 = kagglehub.dataset_download("venky73/spam-mails-dataset")
df2 = pd.read_csv(os.path.join(p2, "spam_ham_dataset.csv"))[["label_num", "text"]]
df2.columns = ["label_num", "message"]

df = pd.concat([df1, df2], ignore_index=True).drop_duplicates(subset="message")

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=5000,
)
X_vec = vectorizer.fit_transform(df["message"])

model = MultinomialNB()
model.fit(X_vec, df["label_num"])

feature_names = vectorizer.get_feature_names_out()
vocab_set = set(feature_names)
log_diff = model.feature_log_prob_[1] - model.feature_log_prob_[0]


# 3. COLOR-CODED EXPLAINABLE ANALYZER
def check_message(msg, threshold=0.50, top_k=5):
    """Classifies a message and prints color-coded reasoning with a larger verdict line."""
    msg_vec = vectorizer.transform([msg])
    ham_prob, spam_prob = model.predict_proba(msg_vec)[0]

    is_spam = spam_prob >= threshold

    margin = (spam_prob - threshold) * 100
    if 0 <= margin <= 15:
        margin_note = f"{AMBER}+{margin:.1f}% above cutoff (borderline){RESET}"
    elif -15 <= margin < 0:
        margin_note = f"{AMBER}{margin:.1f}% below cutoff (borderline){RESET}"
    else:
        margin_note = f"{CYAN}{margin:+.1f}% vs cutoff{RESET}"

    contributions = [
        (feature_names[idx], float(val * log_diff[idx]))
        for idx, val in zip(msg_vec.indices, msg_vec.data)
    ]
    spam_pushers = sorted(
        [c for c in contributions if c[1] > 0], key=lambda x: x[1], reverse=True
    )[:top_k]
    safe_pushers = sorted(
        [c for c in contributions if c[1] < 0], key=lambda x: x[1]
    )[:top_k]

    raw_tokens = [t.lower() for t in re.findall(r"[a-z0-9']{2,}", msg)]
    coverage_pct = (
        (sum(1 for t in raw_tokens if t in vocab_set) / len(raw_tokens)) * 100
        if raw_tokens else 0.0
    )

    preview = msg if len(msg) <= 100 else msg[:97] + "..."

    print_spaced("-" * 72)
    print_spaced(f"{CYAN}Message{RESET}     : {preview}")
    print_verdict_large(is_spam, spam_prob, ham_prob)
    print_spaced(f"{CYAN}Threshold{RESET}   : {threshold:.0%}  ({margin_note})")
    print_spaced(
        f"{CYAN}Vocab Match{RESET} : {len(contributions)} TF-IDF features active "
        f"(~{coverage_pct:.0f}% token coverage)"
    )

    if spam_pushers:
        spam_items = ", ".join(
            f"{BOLD}{AMBER}{term}{RESET} {DIM}({score:+.2f}){RESET}"
            for term, score in spam_pushers
        )
        print_spaced(f"  ▲ Spam drivers : {spam_items}")
    else:
        print_spaced(f"  ▲ Spam drivers : {DIM}None in vocabulary{RESET}")

    if safe_pushers:
        safe_items = ", ".join(
            f"{BOLD}{GREEN}{term}{RESET} {DIM}({score:+.2f}){RESET}"
            for term, score in safe_pushers
        )
        print_spaced(f"  ▼ Safe drivers : {safe_items}")
    else:
        print_spaced(f"  ▼ Safe drivers : {DIM}None in vocabulary{RESET}")

    if not contributions:
        reason = f"{AMBER}No words matched the vocabulary; fell back to dataset baseline.{RESET}"
    elif is_spam and safe_pushers:
        reason = (
            f"{RED}Flagged as SPAM{RESET} because {AMBER}'{spam_pushers[0][0]}'{RESET} "
            f"outweighed safe cues like {GREEN}'{safe_pushers[0][0]}'{RESET}."
        )
    elif is_spam:
        reason = (
            f"{RED}Flagged as SPAM{RESET} mainly by indicators like "
            f"{AMBER}'{spam_pushers[0][0]}'{RESET}."
        )
    elif spam_pushers:
        reason = (
            f"{GREEN}Marked SAFE{RESET} because {GREEN}'{safe_pushers[0][0]}'{RESET} "
            f"outweighed spam cues like {AMBER}'{spam_pushers[0][0]}'{RESET}."
        )
    else:
        reason = (
            f"{GREEN}Marked SAFE{RESET} by everyday phrasing like "
            f"{GREEN}'{safe_pushers[0][0]}'{RESET}."
        )

    print_spaced(f"  • Why        : {reason}")


# 4. SAMPLE SENTENCE TESTS
print_header("1. DETAILED CLASSIFICATION INSIGHTS")

check_message("Congratulations! You won a free voucher, claim now!", threshold=0.50)

check_message("Hey, let's meet at the library to prepare our slides.", threshold=0.50)

check_message("Hello User, its free — confirm your reward before midnight.", threshold=0.50)

check_message("Reminder: your free workshop seat is confirmed for tomorrow morning.", threshold=0.50)

print_spaced("-" * 72)


# 5. INTERACTIVE CUSTOM MESSAGE TESTER
print_header("2. CUSTOM MESSAGE TESTER")
print_spaced("Type or paste any sentence below to inspect its colored signals.")
print_spaced("Type 'exit' to stop. Leave threshold blank for default (0.50).")

while True:
    user_msg = input("Enter message : ").strip()
    print()

    if user_msg.lower() == "exit":
        print_spaced("Tester closed.")
        break

    if not user_msg:
        print_spaced(f"{AMBER}  ⚠️  Please enter a non-empty message.{RESET}")
        continue

    raw_thresh = input("Threshold [0.0–1.0, Enter = 0.50]: ").strip()
    print()

    try:
        thresh = float(raw_thresh) if raw_thresh else 0.50
        if not 0.0 <= thresh <= 1.0:
            raise ValueError
    except ValueError:
        print_spaced(f"{AMBER}  ⚠️  Invalid threshold — using default 0.50.{RESET}")
        thresh = 0.50

    check_message(user_msg, threshold=thresh)
