define e = Character("Eli", color="#C8C8D0")
define n = Character("Noah", color="#79A9E8")
define m = Character("Mira", color="#EAC65A")
define r = Character("Rohan", color="#E56B65")

define sprite_zoom = 0.5

init python:
    renpy.register_shader("sprites.remove_white",
        fragment_300="""
            if (gl_FragColor.r > 0.999 &&
                gl_FragColor.g > 0.999 &&
                gl_FragColor.b > 0.999) {
                gl_FragColor = vec4(0.0);
            }
        """
    )

transform sprite_setup:
    shader "sprites.remove_white"
    zoom sprite_zoom

image eli happy = At("images/base_happy.png", sprite_setup)
image eli sad = At("images/base_sad.png", sprite_setup)
image eli angry = At("images/base_angry.png", sprite_setup)
image eli boring = At("images/base_boring.png", sprite_setup)

image noah happy = At("images/blue_happy.png", sprite_setup)
image noah sad = At("images/blue_sad.png", sprite_setup)
image noah angry = At("images/blue_angry.png", sprite_setup)
image noah boring = At("images/blue_boring.png", sprite_setup)

image mira happy = At("images/yellow_happy.png", sprite_setup)
image mira sad = At("images/yellow_sad.png", sprite_setup)
image mira angry = At("images/yellow_angry.png", sprite_setup)
image mira boring = At("images/yellow_boring.png", sprite_setup)

image rohan happy = At("images/red_happy.png", sprite_setup)
image rohan sad = At("images/red_sad.png", sprite_setup)
image rohan angry = At("images/red_angry.png", sprite_setup)
image rohan boring = At("images/red_boring.png", sprite_setup)
