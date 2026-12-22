label broken_mold:
    scene bg memory
    show eli angry at left
    show rohan sad at right
    r "I can't keep making everyone happy."
    e "Then stop trying."
    r "Eli, I—"
    "The memory cuts off. This is where it always ends."
    menu:
        "Stay and listen to the rest.":
            $ saw_argument = True
            $ memory += 1
            r "I need someone to tell me it's okay to be tired."
            e "I don't know what to say."
            r "You could start there."
            "He had waited for an answer. I had already walked away."
        "Turn away from the memory.":
            "The door closes before I hear the rest."
    scene bg factory
    "Under the table is a folded letter."
    menu:
        "Read it.":
            $ saw_letter = True
            $ memory += 1
            "Eli, I am moving next month. I told you yesterday, but I don't think you heard me."
            "I don't blame you. I just wish we could talk."
            "The letter is signed Rohan."
        "Leave it folded.":
            "I put it back."
    jump empty_slot
