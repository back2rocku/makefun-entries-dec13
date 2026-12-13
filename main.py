"""The official explanation for the 400-line hello-world config."""

# Somewhere in those 400 lines, a printer is being apologized to.
CONFIG_EXCUSE = "Line 1 prints hello world, line 2 apologizes to the printer, and lines 3 to 400 are the committee minutes approving the apology."


def print_the_excuse():
    try:
        ledger = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        ledger = open('output/entry.txt', 'w', encoding='utf-8')
    with ledger:
        ledger.write(CONFIG_EXCUSE)
    print(CONFIG_EXCUSE)


print_the_excuse()
