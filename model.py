# Simple Email Spam Detector (Naive Bayes - Pure Python)
from .data import spam_emails, normal_emails, ignore_words


# 2. Clean text (lowercase, remove symbols, skip filler words)
def clean_text(text):
    text = text.lower()
    for ch in ".,!?:;\"'()[]{}-$₹/%":
        text = text.replace(ch, " ")
    return [w for w in text.split() if w not in ignore_words]

# 3. Train by counting words in Spam vs Normal emails
spam_counts = {}
normal_counts = {}

for email in spam_emails:
    for word in clean_text(email):
        spam_counts[word] = spam_counts.get(word, 0) + 1

for email in normal_emails:
    for word in clean_text(email):
        normal_counts[word] = normal_counts.get(word, 0) + 1

all_words = set(spam_counts) | set(normal_counts)
total_spam_words = sum(spam_counts.values())
total_normal_words = sum(normal_counts.values())
vocab_size = len(all_words)

# 4. Predict using Naive Bayes
def check_email(email):
    total_emails = len(spam_emails) + len(normal_emails)
    spam_prob = len(spam_emails) / total_emails
    normal_prob = len(normal_emails) / total_emails
    found_words = []

    for word in clean_text(email):
        if word in all_words:
            found_words.append(word)
            # "+ 1" prevents multiplying by zero if a word is missing in one list
            p_spam = (spam_counts.get(word, 0) + 1) / (total_spam_words + vocab_size)
            p_normal = (normal_counts.get(word, 0) + 1) / (total_normal_words + vocab_size)

            spam_prob *= p_spam
            normal_prob *= p_normal

            # Rescale so both probabilities always add up to 1 (100%)
            total = spam_prob + normal_prob
            spam_prob /= total
            normal_prob /= total

    if not found_words:
        return "UNSURE (no familiar words found)", 50.0, 50.0, found_words

    label = "SPAM" if spam_prob > normal_prob else "NOT SPAM"
    return label, spam_prob * 100, normal_prob * 100, found_words
