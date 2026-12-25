# MiCONE : guide utilisateur

Version 2.2.5 · macOS 14 ou plus · DESKTOP MAC TOOLKIT

MiCONE transforme une image en icône macOS (`.ICNS`) posée sur le fond sombre des icônes de macOS 27, pour que le système n'ajoute pas de plaque blanche derrière les PNG transparents ou non carrés. Il fabrique aussi des icônes de dossier façon Finder.

## Installer

Téléchargez `MiCONE.zip` depuis la [dernière version](https://github.com/starbudweiser/MiCONE/releases/latest), décompressez-le et placez `MiCONE.app` dans Applications. L'appli est signée Developer ID et notariée par Apple.

## Créer une icône

1. Ouvrez une image (⌘O), glissez-la dans la fenêtre ou déposez-la sur l'icône du Dock. Formats : PNG, JPG, JPEG, WEBP, SVG, HEIC, TIFF, GIF, BMP, ICNS.
2. Choisissez le type, « Application » ou « Dossier ».
3. Réglez le fond, le motif et les effets. L'aperçu montre aussi les tailles 128, 64, 32 et 16 px.
4. Cliquez sur « Créer le .ICNS ». L'image d'origine n'est pas modifiée.

![La fenêtre principale](img/main-fr.png)

## Réglages

| Réglage | Effet |
|---|---|
| Fond | Sombre (macOS 27), Graphite, Nuit, Clair ou couleur personnalisée |
| Aplat de couleur | une seule couleur, sans dégradé |
| Motif | contenir dans la forme ou remplir la forme (photo) |
| Taille | 20 à 100 % (72 % par défaut), en mode « Contenir » |
| Décalage vertical | −20 à +20 %, en mode « Contenir » |
| Retirer les marges transparentes | recadre l'image avant de la placer |
| Détourage automatique | retire la plaque d'une icône ou isole le sujet (Vision d'Apple), sinon efface le fond relié aux bords ; tout se fait sur le Mac |
| Reflet verre, ombres | bord clair et lumière haute ; ombre sous le motif (mode « Contenir ») ou autour de l'icône |

Les réglages sont gardés d'un lancement à l'autre.

## Icônes de dossier

Couleurs : Bleu, Graphite, Nuit, Clair ou personnalisée. « Motif gravé dans le dossier » transforme l'image en gravure ; une silhouette simple donne le meilleur résultat. « Appliquer à un dossier… » pose l'icône sur le dossier choisi.

![Une icône de dossier](img/dossier-fr.png)

## Enregistrer et envoyer

- Le `.ICNS` contient toutes les tailles de 16 à 1024 px. Une case ajoute le PNG 1024 px.
- « Envoyer à iCONIQ » (iCONIQ installé) : donnez un nom et choisissez une collection, « MiCONE » par défaut. Un nouvel envoi depuis la même image met l'icône à jour. Rien n'est envoyé automatiquement.

## Créer avec une IA

Ouvrez la fenêtre avec « Créer avec une IA… » (⌘N).

| Service | Accès |
|---|---|
| IA gratuite (Pollinations) | sans inscription ; sans clé, petit logo incrusté et une image toutes les 45 s au plus |
| Hugging Face | clé gratuite |
| Google Gemini | clé API |
| OpenAI | clé API |

Styles : 3D brillant, plat minimaliste, glyphe blanc ou flat vectoriel. Envoyez avec ⌘↩, puis affinez : Gemini et OpenAI retouchent la dernière image, les deux autres services rejouent la conversation avec la même graine. « Utiliser cette image » l'enregistre dans `~/Pictures/MiCONE` et la charge dans la fenêtre principale.

Les clés sont rangées dans le Trousseau macOS. Vos demandes partent vers le service choisi, et vers Google Traduction si « Traduire ma demande en anglais » est cochée.

![La fenêtre de création par IA](img/ia-fr.png)

## Ligne de commande

```bash
MiCONE.app/Contents/MacOS/MiCONE --cli image.png [autres…]
```

Options : `--sortie DOSSIER`, `--fond sombre|graphite|nuit|clair|perso`, `--couleur #rrggbb`, `--taille 72`, `--remplir`, `--sans-verre`, `--dossier`, `--fond-dossier bleu|graphite|nuit|clair|#rrggbb`, `--grave`, `--sans-grave`, `--detourer`, `--appliquer DOSSIER` (une seule image), `--png`.

## Mises à jour et apparence

Le menu ⚙ permet de rechercher les mises à jour, de les installer automatiquement (activé par défaut), de lancer iCONIQ après un envoi et de choisir l'apparence, Sombre ou Clair sable. La recherche a lieu au lancement, une fois par jour au plus, et rien n'est installé tant qu'une image est chargée : la mise à jour vous est alors proposée. Après une installation automatique, l'appli se relance, sans prendre le focus si vous n'étiez pas dessus.

L'interface suit la langue du Mac : français, anglais, espagnol ou italien (anglais sinon).

## Aide et licence

Problèmes et idées : [Issues GitHub](https://github.com/starbudweiser/MiCONE/issues). Licence MIT, © 2026 Starbudweiser, logiciel fourni en l'état.
