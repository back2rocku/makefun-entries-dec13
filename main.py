"""What the fridge light witnessed at 3 a.m., in one line."""

# The light sees everything and, mercifully, judges nothing out loud.
WITNESS_LINE = "3:07 a.m.: he ate shredded cheese from the bag, whispered 'we never speak of this,' and closed me like a witness protection program."


def testify():
    try:
        transcript = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        transcript = open('output/entry.txt', 'w', encoding='utf-8')
    with transcript:
        transcript.write(WITNESS_LINE)
    print(WITNESS_LINE)


testify()
