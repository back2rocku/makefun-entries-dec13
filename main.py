"""A game character reviews the player who keeps steering them."""

# Filed from inside the save file, where every reload is remembered.
CHARACTER_REVIEW = "★★☆☆☆ He reloads after every death like I chose the cliff, hoards 99 potions he will never drink, and calls walking me into the same trap twice 'recon'."


def post_the_review():
    try:
        noticeboard = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        noticeboard = open('output/entry.txt', 'w', encoding='utf-8')
    with noticeboard:
        noticeboard.write(CHARACTER_REVIEW)
    print(CHARACTER_REVIEW)


post_the_review()
