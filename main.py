"""A one-sentence product review of the human experience."""

# Drafted from the customer side of the counter, where the graphics
# are gorgeous and the warranty is nowhere to be found.
HUMAN_REVIEW = "Being human: stunning graphics, no save button, and a tutorial written by parents who were also guessing — brave subscription, would not renew ★★☆☆☆"


def file_the_review():
    try:
        receipt = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        receipt = open('output/entry.txt', 'w', encoding='utf-8')
    with receipt:
        receipt.write(HUMAN_REVIEW)
    print(HUMAN_REVIEW)


file_the_review()
