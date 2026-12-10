from pathlib import Path

from pygame import mixer, time

mixer.init()

clock = time.Clock()

sounds_path = Path(__file__).parent / "sounds"

def play_beep_sound():
    sound_path = sounds_path / "beep.wav"
    
    mixer.music.load(str(sound_path))
    mixer.music.set_volume(1)
    mixer.music.play()
    while mixer.music.get_busy():
        clock.tick(60)
    
def play_bep_sound():
    sound_path = sounds_path / "bep.wav"
    
    mixer.music.load(str(sound_path))
    mixer.music.set_volume(1)
    mixer.music.play()
    while mixer.music.get_busy():
            clock.tick(60)

