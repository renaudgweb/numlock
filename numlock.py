import argparse
import ctypes
import time
import sys


KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
VK_NUMLOCK = 0x90
DEFAULT_INTERVAL = 120

def press_key(hexKeyCode):
    ctypes.windll.user32.keybd_event(hexKeyCode, 0, KEYEVENTF_EXTENDEDKEY, 0)

def release_key(hexKeyCode):
    ctypes.windll.user32.keybd_event(hexKeyCode, 0, KEYEVENTF_EXTENDEDKEY | KEYEVENTF_KEYUP, 0)

def toggle_num_lock():
    press_key(VK_NUMLOCK)
    try:
        time.sleep(0.05)
    finally:
        release_key(VK_NUMLOCK)  # jamais de touche restée enfoncée, même sur Ctrl+C

def pulse_num_lock():
    """Bascule Num Lock deux fois : l'état initial est toujours restauré, même sur Ctrl+C."""
    toggle_num_lock()
    try:
        time.sleep(0.5)
    finally:
        toggle_num_lock()

def simulate_activity(interval=DEFAULT_INTERVAL):
    print(f"Activité clavier lancée (toutes les {interval} s). Ctrl+C pour quitter.\n")
    start_time = time.monotonic()
    next_toggle = start_time + interval

    while True:
        # Temps écoulé
        elapsed = int(time.monotonic() - start_time)
        minutes = elapsed // 60
        seconds = elapsed % 60

        # Affichage sur une seule ligne (remplacée à chaque seconde)
        sys.stdout.write(f"\r⏱️  Temps écoulé : {minutes:02d}:{seconds:02d}  ")
        sys.stdout.flush()

        # Simule l'activité toutes les X secondes
        if time.monotonic() >= next_toggle:
            pulse_num_lock()
            next_toggle = time.monotonic() + interval

        time.sleep(1)  # Actualise chaque seconde

def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Simule une activité clavier en basculant Num Lock à intervalles réguliers (Windows)."
    )
    parser.add_argument(
        "interval", nargs="?", type=int, default=DEFAULT_INTERVAL,
        help=f"intervalle en secondes entre deux simulations (défaut : {DEFAULT_INTERVAL})",
    )
    args = parser.parse_args(argv)
    if args.interval < 1:
        parser.error("l'intervalle doit être un entier supérieur ou égal à 1")
    return args

def main(argv=None):
    args = parse_args(argv)  # avant le test de plateforme : --help marche partout
    if sys.platform != "win32":
        sys.exit("Erreur : ce script fonctionne uniquement sous Windows.")
    try:
        simulate_activity(args.interval)
    except KeyboardInterrupt:
        print("\n\nArrêt manuel du simulateur.")

if __name__ == "__main__":
    main()
