label empty_slot:
    scene bg dream
    show rohan happy at center
    r "Seven recipes. Remember?"
    e "There are only six."
    r "Then whose turn is it?"
    "The seventh slot is empty because we never made the seventh recipe."
    "I can keep trying to make the past come out right. Or I can do something now."
    menu:
        "Close the box and go home.":
            jump ending_bitter
        "Stay inside the memory.":
            jump ending_sweet
        "Send Rohan a message.":
            if saw_letter and saw_argument and acceptance >= 1:
                jump ending_true
            else:
                jump ending_aftertaste
