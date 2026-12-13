"""A home-bench copycat of a bright citrus-rose perfume."""

# Measured in drops and patience: the maceration does the heavy lifting.
RECIPE_TEXT = "Into 10 ml perfumer's alcohol add: 8 drops sweet orange, 4 drops grapefruit, 3 drops litchi fragrance oil, 6 drops rose absolute, 5 drops jasmine, 4 drops patchouli, 3 drops vanilla, 2 drops white musk. Swirl gently, rest 48 hours in dark glass, shake once daily, then macerate 14 days. Chill 24 hours, filter through coffee paper into a spray vial. Two sprays give the bright citrus-rose opening over a soft patchouli-vanilla base: fresh, polished, close to the original's sparkle without the boutique price."


def bottle_the_blend():
    try:
        vial = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        vial = open('output/entry.txt', 'w', encoding='utf-8')
    with vial:
        vial.write(RECIPE_TEXT)
    print(RECIPE_TEXT)


bottle_the_blend()
