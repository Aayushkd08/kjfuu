# 1. Training emails (spam vs normal)
spam_emails = [
    "Congratulations you won a free prize claim now",
    "Urgent bank account locked click link to verify password",
    "Win free cash reward today limited offer claim now",
    "Exclusive discount buy now cheap deal limited time",
    "Free gift card worth 500 click link to claim bonus",
    "Final notice unclaimed lottery prize expires urgent reply",
    "Make fast money work from home free bonus offer",
    "Alert unusual login verify account password link now",
    "Cheap loan approved zero interest apply link today",
    "Warning bank account suspended verify password urgent",
    "Urgent otp alert verify kyc link immediately to avoid block",
    "Secret cash bonus unlocked win free credit now",
]

normal_emails = [
    "Hi team please check attached project report for tomorrow meeting",
    "Are you free for lunch after class tomorrow",
    "Reminder our project presentation slides are due Friday morning",
    "Thanks please send class notes for the exam",
    "Can we shift our meeting to Thursday afternoon",
    "Did you finish the python assignment let us compare",
    "Mom asked if you are coming home for dinner weekend",
    "Professor uploaded lecture slides on the college portal",
    "Library books are ready for pickup at main desk",
    "Good morning class lab session shifted to room 204",
    "Happy birthday hope you have great day with friends",
    "Please share pdf copy of chapter notes when free",
]

# Common filler words to ignore
ignore_words = {
    "the", "is", "a", "an", "to", "in", "for", "of", "and", "on",
    "your", "you", "my", "are", "at", "with", "this", "it", "us",
    "we", "our", "from", "by", "be", "if", "can", "please"
}
