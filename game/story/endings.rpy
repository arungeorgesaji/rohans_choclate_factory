label ending_bitter:
    $ ending_id = "bitter"
    scene bg room
    "I close the lid. Tomorrow, I tell myself."
    "The message on my phone stays unanswered."
    jump ending_finish

label ending_sweet:
    $ ending_id = "sweet"
    scene bg memory
    show rohan happy at center
    r "Welcome to the factory!"
    "The room is warm. The clock has not moved."
    "I know every word he is going to say."
    jump ending_finish

label ending_aftertaste:
    $ ending_id = "aftertaste"
    scene bg room
    "I type a message before I can talk myself out of it."
    e "Hey. It's been a while."
    "I press send."
    jump ending_finish

label ending_true:
    $ ending_id = "true"
    $ persistent.true_ending = True
    scene bg cafe
    show rohan boring at right
    "We meet on Saturday. I tell him I have been having a difficult time."
    r "I didn't know."
    e "I didn't know how to say it."
    "I have also made an appointment to talk to someone. Rohan is not responsible for fixing me."
    "I put a crooked chocolate on the table."
    r "The seventh?"
    e "I couldn't get it right."
    show rohan happy
    r "Good. Neither could I."
    "We split it in half."
    jump ending_finish

label ending_finish:
    centered "End — [ending_id!t]"
    "You can start a new game to explore other choices."
    return
