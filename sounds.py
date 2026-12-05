from pygame import mixer, time

mixer.init()

clock = time.Clock()


def play_beep_sound():
    mixer.music.load("sounds/beep.wav")
    mixer.music.set_volume(1)
    mixer.music.play()
    while mixer.music.get_busy():
        clock.tick(60)
    
def play_bep_sound():
    mixer.music.load("sounds/bep.wav")
    mixer.music.set_volume(1)
    mixer.music.play()
    while mixer.music.get_busy():
            clock.tick(60)

