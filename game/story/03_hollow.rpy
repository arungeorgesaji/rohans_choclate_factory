label hollow:
    scene bg room
    "The next chocolate tastes of almost nothing."
    "I used to draw every afternoon. Now even opening the sketchbook feels like a task."
    "My phone lights up. A message from Mira, sent yesterday: Are you around?"
    menu:
        "Reply honestly.":
            $ acceptance += 1
            e "Not doing great. But I'm here."
        "Put the phone down.":
            "I turn the screen over."
    scene bg factory
    "The old factory is unlocked. On the table sits a fresh chocolate mold."
    e "Someone's been here."
    jump perfect_recipe
