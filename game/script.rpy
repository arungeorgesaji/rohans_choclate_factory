label start:
    play music "music/kingsfall.mp"
    if persistent.true_ending:
        menu:
            "Begin Eli's story":
                jump prologue
            "Read Rohan's perspective":
                jump rohan_route
    jump prologue
