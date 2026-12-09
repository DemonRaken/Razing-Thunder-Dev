# The game starts from label start.
# Define three copies of the same horse image (different tags so they can be on screen at once)

image horse1 = Transform(frame_anim("ctc", [0.03] * 32, prefix="ctc_horse"), zoom=2)
image horse2 = Transform(frame_anim("ctc", [0.03] * 32, prefix="ctc_horse"), zoom=2)
image horse3 = Transform(frame_anim("ctc", [0.03] * 32, prefix="ctc_horse"), zoom=2)
image horse4 = Transform(frame_anim("ctc", [0.03] * 32, prefix="ctc_horse"), zoom=2)
image horse5 = Transform(frame_anim("ctc", [0.03] * 32, prefix="ctc_horse"), zoom=2)

# Horse runs left → right along a gentle arc.
# Tune the ypos values to match the track curve in your photo.
transform horse_run:
    xpos -200 ypos 520-75
    linear 1.0 xpos 400  ypos 470+200-50
    linear 1.0 xpos 960  ypos 450+200
    linear 1.0 xpos 1520 ypos 470+200+50
    linear 1.0 xpos 2120 ypos 520+200+100

default horses_skipped = False

screen skip_horses():
        textbutton _("Skip"):
            action [SetVariable("horses_skipped", True), Return()]
            xalign 0.98
            yalign 0.96
            text_size 18
            text_color "#ffffff88"
            text_hover_color "#ffffffff"

label intro_start:
    # Show your racetrack / menu background
    $ dossier_enabled = False
    $ quick_menu = False
    scene main_menu
    show screen skip_horses

    # Stagger three horses, each starting 0.8 s after the last
    show horse1 at horse_run
    play music "sfx/gallop.ogg" fadeout 0.5
    if not horses_skipped:
        $ renpy.pause(0.8, hard=True)
        show horse2 at horse_run
    if not horses_skipped:
        $ renpy.pause(0.8, hard=True)
        show horse3 at horse_run
    if not horses_skipped:
        $ renpy.pause(0.8, hard=True)
        show horse4 at horse_run
    if not horses_skipped:
        $ renpy.pause(0.8, hard=True)
        show horse5 at horse_run
    if not horses_skipped:
        # Wait for the last horse to finish crossing (4 s total animation)
        $ renpy.pause(4.2, hard=True)
    hide screen skip_horses
    stop music fadeout 0.5
    $ quick_menu = True

    # Continue into your actual game
    return   

label start:
    #jump start2
    call intro_start
    jump act1
    return

label start2:
    call cheat_get_all_evidence
    scene placeholder_office:
        blur 150
        linear 3.0 blur 0
    menu:
        "Jump to Portal":
            jump LastCE_Loop
        # "Jump to Act I":
        #     jump act1
        #  "Jump to Act II":
        #     jump act2
        "Jump to Act III":
            jump act3
        "Jump to Act II Inves":
            jump act2_main_inves
        "Jump to Act III Inves":
            jump b4fall
        "Jump to Debug":
            jump debug
        "Jump to Debug Room":
            jump debug_room
        "Jump to bigCE":
            jump bigCE
        "Jump to Ending":
            call ending_sequence
    return

default is_demo = False

label demo:
    label demo_s0:
        stop music fadeout 2.5
        scene black
        show tony smile
        with fade
        
       
        t "I'm Antonio Ortiz, a private eye who also takes on all kinds of odd jobs."
        
        show tony grin shine
        t "When night falls, I fight crime as the masked ally of justice, El Leopardo...!"

        show tony neutral right
        t "While I was in the middle of following up on some leads, a famous jockey hired me to be her trainer— a requirement for participating in the Razing Thunder event."

        show tony neutral closed
        t "It's a prestigious yearly racing competition held at an equally extravagant derby venue bearing the same name."

        show tony det neutral
        t "But just as I was getting familiar with the place, I suddenly heard screams coming from somewhere in the distance..."
        hide tony with dissolve

    #Super Summary Goes here of Act 1 & 2.
    $ is_demo = True
    $ dossier.add(de_mask)
    $ dossier.add(de_mate)
    $ dossier.add(de_medicalreport)
    $ dossier.add(dp_tony)
    $ dossier.add(dp_chispa)
    $ dossier.add(dp_catalina)
    $ dossier.add(dp_renata)
    $ dossier.add(dp_esteban)
    $ dossier.add(dp_lucas)
    $ dossier.add(dp_vicente)    
    $ dossier.add(dp_medina)
    $ dossier.add(dp_lorenzo)
    jump act3
    label demo_s1:
        lt "I explored every nook and cranny of the derby."
        lt "Sometime later, I began to wrap up my investigation..."
        $ dossier.add(de_shovel)
        $ dossier.add(de_blooddrops)
        $ dossier.add(de_bodybag)
        $ dossier.add(de_casualclothes)
        $ dossier.add(de_notebook)
        $ dossier.add(de_autopsy)
        
    call ce1
    label demo_s2:
        scene black
        show leo yell
        with fade

        l "There's no doubt about it. The killer is...!"
        hide leo with dissolve
        n "To be continued..."
    call ending_sequence
    $ MainMenu(confirm=False)()      # return to main menu
    return