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
python simulateur.py
```

- Par défaut, l’activité est simulée toutes les **120 secondes**.  
- Tu peux modifier l’intervalle en passant un argument :  
  ```bash
  python simulateur.py 60
  ```
  *(ici toutes les 60 secondes)*  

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

## ⚠️ Avertissement
Ce script est un **contournement simple** pour éviter la mise en veille.  
- Il ne doit pas être utilisé pour contourner des politiques de sécurité en entreprise.  
- L’auteur décline toute responsabilité en cas d’usage abusif.  
