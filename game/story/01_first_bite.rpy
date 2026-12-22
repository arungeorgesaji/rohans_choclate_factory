label first_bite:
    scene bg memory
    "Three years earlier."
    show rohan happy at right
    r "Welcome to the factory!"
    show noah boring at left
    n "It's a storage room."
    r "Every empire starts somewhere."
    show mira happy at center
    m "Then your empire needs a broom."
    "Rohan had borrowed a folding table and a chocolate mold from his aunt."
    r "Seven recipes. One for every day of the week. We finish them together."
    e "What happens if we make a terrible one?"
    r "We call it Noah."
    n "I resign."
    menu:
        "Help Rohan set up the table.":
            $ trust += 1
            e "Move over. I'll hold that."
        "Stay quiet and watch.":
            "I let their laughter fill the room."
    jump golden_wrapper
