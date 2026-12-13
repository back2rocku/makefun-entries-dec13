"""A tired wallet reviews the spending habits of its owner."""

# Every receipt tells the same story, just with different timestamps.
WALLET_REVIEW = "★★☆☆☆ 2 a.m. impulse buys, three subscriptions he swears he cancelled, and he still pats his pocket like I am the one who lost the money."


def publish_the_review():
    try:
        corkboard = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        corkboard = open('output/entry.txt', 'w', encoding='utf-8')
    with corkboard:
        corkboard.write(WALLET_REVIEW)
    print(WALLET_REVIEW)


publish_the_review()
