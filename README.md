# 🖥️ Simulateur d’activité clavier (Num Lock)

Ce script Python permet de **simuler une activité clavier** sur Windows en activant/désactivant la touche **Num Lock** à intervalles réguliers.  
Cela permet d’empêcher la mise en veille automatique ou le verrouillage de session lorsqu’aucune activité n’est détectée.  

---

## 🚀 Fonctionnalités
- Simule un appui sur la touche **Num Lock** à intervalles réguliers (par défaut toutes les 2 minutes).  
- Affiche un **chronomètre en temps réel** dans le terminal.  
- Permet un arrêt propre via `Ctrl + C`.  

---

## 📦 Prérequis
- **Windows** (le script utilise `ctypes.windll.user32`)  
- **Python 3.6+**  

---

## ⚙️ Installation
Clone le projet ou copie le script, puis installe Python si ce n’est pas déjà fait.  

Vérifie l’installation :  
```bash
python --version
```

---

## ▶️ Utilisation
Lancer le script avec :  
```bash
python numlock.py
```

- Par défaut, l’activité est simulée toutes les **120 secondes**.  
- Tu peux modifier l’intervalle (entier ≥ 1, en secondes) en passant un argument :  
  ```bash
  python numlock.py 60
  ```
  *(ici toutes les 60 secondes)*  
- Aide : `python numlock.py --help`  
- Num Lock est basculé deux fois à chaque impulsion : son état initial est toujours conservé, même en cas d’arrêt avec `Ctrl + C`.  

---

## ⌨️ Exemple de sortie
```
⏱️  Temps écoulé : 03:25
```

*(la ligne s’actualise chaque seconde)*  

---

## 🛑 Arrêt
Appuyer sur **Ctrl + C** pour stopper proprement le programme.  

---

## 📦 Créer un exécutable Windows (optionnel)
Pour obtenir un `.exe` autonome avec l’icône du projet :  
```bash
pip install pyinstaller
pyinstaller --onefile --icon numlock.ico numlock.py
```
L’exécutable est généré dans `dist/numlock.exe`.  

---

## 🧪 Tests
Les tests utilisent uniquement la bibliothèque standard et simulent l’API Windows (ils tournent donc sur tous les systèmes) :  
```bash
python -m unittest -v
```

---

## ⚠️ Avertissement
Ce script est un **contournement simple** pour éviter la mise en veille.  
- Il ne doit pas être utilisé pour contourner des politiques de sécurité en entreprise.  
- L’auteur décline toute responsabilité en cas d’usage abusif.  
