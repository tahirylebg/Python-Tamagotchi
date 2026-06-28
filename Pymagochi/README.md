# Pymagochi - Tamagotchi kawaii en Pygame-CE

Tamagotchi virtuel avec un vrai front Pygame : pet animé, HUD, mini-jeu, sauvegarde
basée sur le temps réel. Architecture MVC (models/controllers existants + views/systems
ajoutés pour le rendu).

## Lancer le projet

```bash
pip install -r requirements.txt
python main.py
```

Au démarrage, la sauvegarde précédente (`savegame.json`) est chargée si elle existe,
et la décroissance des jauges correspondant au temps réel écoulé hors-ligne est appliquée
automatiquement. Fermer la fenêtre sauvegarde la partie.

## Contrôles

- **Boutons en bas d'écran** : Nourrir, Jouer, Dormir (bascule), Laver, Câliner, Mini-jeu
- **Clic gauche sur le pet** : petit câlin/rebond
- Dans le mini-jeu : déplacer la souris pour attraper les bonbons, `Échap` pour quitter

## Structure du projet

```
Pymagochi/
├── main.py                          # Point d'entrée : charge la sauvegarde, lance la boucle Pygame
├── requirements.txt
├── test_tamagotchi.py               # Tests unitaires du modèle/contrôleur (logique pure, sans Pygame)
├── savegame.json                    # Sauvegarde JSON (générée automatiquement)
│
├── src/
│   ├── config/
│   │   ├── constants.py             # Résolution, FPS, enums (Etape, Emotion, TypeAction, NomScene)
│   │   └── colors.py                # Palette pastel + accents kawaii
│   │
│   ├── models/
│   │   └── tamagotchi.py            # Jauges, étape d'évolution, émotion, horodatage de décroissance
│   │
│   ├── controllers/
│   │   ├── tamagotchi_controller.py # Actions (feed/sleep/play/clean/cuddle), decay temps réel, save/load
│   │   └── game_controller.py       # Fenêtre Pygame, state machine, transitions, boucle dt
│   │
│   ├── views/
│   │   ├── scenes/
│   │   │   ├── main_scene.py        # Pet + HUD + boutons d'action
│   │   │   └── minigame_scene.py    # Mini-jeu "attrape les bonbons"
│   │   ├── widgets/
│   │   │   ├── button.py            # États idle/hover/pressed/disabled
│   │   │   ├── stat_bar.py          # Barres animées (lerp vers la valeur cible)
│   │   │   ├── popup.py             # Notification bounce-in / fade-out
│   │   │   └── transitions.py       # Fondu entre scènes
│   │   ├── pet_view.py              # Dessin vectoriel du pet + micro-animations idle
│   │   └── background_view.py       # Dégradé jour/nuit selon l'heure réelle
│   │
│   ├── systems/
│   │   ├── state_machine.py         # Scene + MachineAEtats génériques
│   │   ├── animator.py              # Easing, Tween, ValeurLissee (lerp)
│   │   ├── particles.py             # Cœurs, étoiles/confettis
│   │   └── sound_manager.py         # Lecture de sons, tolère l'absence d'assets
│   │
│   └── utils/
│       └── shapes.py                # rounded_rect, blob, dégradé, cœur, étoile
│
└── assets/
    ├── fonts/                       # Vide : voir "Remplacer les placeholders"
    ├── sprites/                     # Vide : tout est dessiné en code pour l'instant
    └── sounds/                      # Vide : sound_manager fonctionne en silence sans fichiers
```

## Remplacer les placeholders par de vrais assets

Tout le visuel actuel est dessiné en formes vectorielles (`src/utils/shapes.py`,
`src/views/pet_view.py`) pour rester cohérent visuellement sans assets définitifs.

- **Police** : déposer une police ronde (ex. [Fredoka](https://fonts.google.com/specimen/Fredoka)
  ou Baloo 2) sous `assets/fonts/Fredoka-Regular.ttf` (nom attendu dans
  `src/config/constants.py::NOM_FICHIER_POLICE`), puis remplacer les appels
  `pygame.font.SysFont(...)` par `pygame.font.Font(constants.NOM_FICHIER_POLICE, taille)`.
- **Sprites** : déposer les images dans `assets/sprites/` puis remplacer le contenu de
  `VuePet.dessiner()` (`src/views/pet_view.py`) par des `surface.blit(image, ...)`.
- **Sons** : déposer les fichiers `.wav`/`.ogg` dans `assets/sounds/` avec les noms définis
  dans `src/systems/sound_manager.py::NOMS_SONS` (`manger.wav`, `jouer.wav`, `caliner.wav`,
  `erreur.wav`, `evolution.wav`) — ils seront chargés automatiquement, aucun code à changer.

## Logique de jeu

- Les jauges décroissent en temps réel (`TamagotchiController.mettre_a_jour_temps_reel`),
  jamais liées au framerate (delta-time à chaque frame).
- `dernier_horodatage` est sauvegardé avec la partie : à la relance,
  `appliquer_decroissance_hors_ligne()` rattrape le temps passé pendant que le jeu était fermé
  (plafonné à 2h pour éviter une mort instantanée après une longue absence).
- Le pet évolue automatiquement bébé → ado → adulte selon son âge (`src/models/tamagotchi.py`),
  avec un popup + confettis à chaque évolution.
- Le mini-jeu (bonbons qui tombent) convertit le score en points de bonheur au retour
  à la scène principale.

## Tests

```bash
python test_tamagotchi.py
```

Ces tests couvrent uniquement la logique pure (modèle + contrôleur), sans dépendance à
Pygame, pour rester rapides et indépendants de l'affichage.
