import ctypes
import time
import sys


KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
VK_NUMLOCK = 0x90

def press_key(hexKeyCode):
    ctypes.windll.user32.keybd_event(hexKeyCode, 0, KEYEVENTF_EXTENDEDKEY, 0)

def release_key(hexKeyCode):
    ctypes.windll.user32.keybd_event(hexKeyCode, 0, KEYEVENTF_EXTENDEDKEY | KEYEVENTF_KEYUP, 0)

def toggle_num_lock():
    press_key(VK_NUMLOCK)
    time.sleep(0.05)
    release_key(VK_NUMLOCK)

def simulate_activity(interval=120):
    print("Activité clavier lancé. Ctrl+C pour quitter.\n")
    start_time = time.time()
    next_toggle = time.time() + interval

    while True:
        # Temps écoulé
        elapsed = int(time.time() - start_time)
        minutes = elapsed // 60
        seconds = elapsed % 60

        # Affichage sur une seule ligne (remplacée à chaque seconde)
        sys.stdout.write(f"\r⏱️  Temps écoulé : {minutes:02d}:{seconds:02d}  ")
        sys.stdout.flush()

        # Simule l'activité toutes les X secondes
        if time.time() >= next_toggle:
            toggle_num_lock()
            time.sleep(0.5)
            toggle_num_lock()
            next_toggle = time.time() + interval

        time.sleep(1)  # Actualise chaque seconde

if __name__ == "__main__":
    try:
        simulate_activity()
    except KeyboardInterrupt:
        print("\n\nArrêt manuel du simulateur.")
