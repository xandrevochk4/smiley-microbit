def on_gesture_shake():
    basic.show_icon(IconNames.ASLEEP)
    music.play(music.string_playable("C5 A B G A F G E ", 120),
        music.PlaybackMode.UNTIL_DONE)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_button_pressed_a():
    basic.show_leds("""
        . . . . .
        # # . # #
        . . . . .
        . # . # .
        . . # . .
        """)
    music.play(music.string_playable("B A G A G F A C5 ", 120),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_string("Hello!")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_logo_pressed():
    basic.show_icon(IconNames.SURPRISED)
    music.play(music.string_playable("E B C5 A B G A F ", 120),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_icon(IconNames.SILLY)
    basic.show_string("lol")
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_button_pressed_b():
    music.play(music.string_playable("- - - - - - - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.B, on_button_pressed_b)
