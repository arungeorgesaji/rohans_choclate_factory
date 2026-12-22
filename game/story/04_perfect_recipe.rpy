label perfect_recipe:
    scene bg memory
    show rohan angry at right
    r "No. Again. The edges are wrong."
    show mira sad at left
    m "It tastes fine."
    r "Fine isn't the point."
    "He throws the recipe book onto the table. A loose page slips out."
    scene bg dream
    show rohan boring at center
    r "You remember the good days. Convenient."
    e "Wasn't that what you wanted?"
    r "I wanted you to ask."
    "The factory hums, though the lights are off."
    menu:
        "Look at the loose page.":
            $ saw_recipe = True
            $ memory += 1
            "A note in Rohan's handwriting: I don't know how to tell them I'm tired."
        "Follow Rohan instead.":
            "The page slips out of sight."
    jump aftertaste
