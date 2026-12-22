label aftertaste:
    scene bg factory
    show mira boring at left
    show noah boring at right
    m "You came back."
    n "We thought you might."
    e "Did he send the box?"
    m "No. You left it here. I put it under your bed when we helped you move."
    "I remember the cardboard now. Not the doorbell I imagined."
    n "We tried to call. You weren't answering."
    m "Neither was Rohan, for a while. We were all bad at this."
    menu:
        "Ask what happened to Rohan.":
            $ trust += 1
            m "He moved. He's still in town sometimes. He asked about you."
        "Say it doesn't matter.":
            e "Whatever. It doesn't matter."
    jump broken_mold
