"""One number and one reason for Bitcoin next Friday."""

# The call leans on the base, not the bounce: support first, target second.
FRIDAY_CALL = "BTC closes next Friday at $49150 because the 46700 double bottom held twice and short covering keeps lifting dips toward the 50k supply wall."


def publish_the_call():
    try:
        ticker = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        ticker = open('output/entry.txt', 'w', encoding='utf-8')
    with ticker:
        ticker.write(FRIDAY_CALL)
    print(FRIDAY_CALL)


publish_the_call()
