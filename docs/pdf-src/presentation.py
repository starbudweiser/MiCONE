"""MiCONE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Transformer n'importe quelle image en icône macOS, pour une application ou un dossier.",
         "Turn any image into a macOS icon, for an app or a folder."))
d.toc(art="toc-presentation.jpg")

S = ("Pourquoi MiCONE", "Why MiCONE")
d.opener("1", S, ("Derrière un PNG transparent ou pas carré, macOS 27 ajoute une plaque blanche. MiCONE pose l'image sur le fond sombre des icônes du système.",
                  "Behind a transparent or non-square PNG, macOS 27 adds a white plate. MiCONE sets the image on the dark background of system icons."), "start.jpg", S)

d.add(title(("Présentation", "Overview"), ("Ce que fait MiCONE", "What MiCONE does")) +
      cards([("Icônes d'application", "Carré arrondi à la grille d'Apple, fonds au choix, taille et décalage du motif, reflet verre et ombres. Le fichier .ICNS contient toutes les tailles.",
              "App icons", "A rounded square on Apple's grid, a choice of backgrounds, artwork size and offset, glass highlight and shadows. The .ICNS file holds every size."),
             ("Icônes de dossier", "Un dossier façon Finder avec l'image gravée dans sa couleur, posé sur le dossier de votre choix en un clic.",
              "Folder icons", "A Finder-style folder with your image engraved in its colour, set on the folder you choose in one click."),
             ("Détourage sur le Mac", "Le fond ou la plaque d'une ancienne icône s'efface sans envoyer l'image à un serveur.",
              "Cut-out on your Mac", "The background, or the plate of an old icon, is removed without sending the image to a server."),
             ("Création par IA", "Facultative : décrivez l'icône et affinez-la avec Pollinations, Hugging Face, Gemini ou OpenAI.",
              "AI creation", "Optional: describe the icon and refine it with Pollinations, Hugging Face, Gemini or OpenAI.")]),
      ("Présentation", "Overview"))

d.add(title(("En images", "In pictures"), ("Application ou dossier", "App or folder")) +
      bi2(*[f'<div style="display:flex;gap:4mm"><div class="shot" style="width:61mm">{img(lang_file("main", l))}</div><div class="shot" style="width:61mm">{img(lang_file("dossier", l))}</div></div>' for l in ("fr", "en")]) +
      '<div class="full" style="height:4mm"></div>' +
      text("La même fenêtre fait les deux. L'aperçu montre aussi l'icône en 128, 64, 32 et 16 px, pour vérifier qu'elle reste lisible.",
           "The same window does both. The preview also shows the icon at 128, 64, 32 and 16 px, so you can check it stays readable."),
      ("En images", "In pictures"))

S = ("Comment ça marche", "How it works")
d.opener("2", S, ("Une image en entrée, un fichier .ICNS ou un dossier habillé en sortie.",
                  "One image in, an .ICNS file or a dressed-up folder out."), "folder.jpg", S, right=True)

d.add(title(S, ("En quatre étapes", "In four steps")) +
      steps([("<b>Ouvrir</b> ou glisser une image (PNG, JPG, WEBP, SVG, HEIC, TIFF, GIF, BMP, ICNS).", "<b>Open</b> or drop an image (PNG, JPG, WEBP, SVG, HEIC, TIFF, GIF, BMP, ICNS)."),
             ("<b>Choisir</b> application ou dossier, puis le fond ou la couleur.", "<b>Choose</b> app or folder, then the background or colour."),
             ("<b>Ajuster</b> le motif et les effets en suivant l'aperçu.", "<b>Adjust</b> the artwork and effects while watching the preview."),
             ("<b>Créer</b> le .ICNS, appliquer à un dossier ou envoyer à iCONIQ.", "<b>Create</b> the .ICNS, apply it to a folder or send it to iCONIQ.")]) +
      note(("La même fabrication existe en ligne de commande avec <code>--cli</code>, pour traiter plusieurs images d'un coup.",
            "The same work is available from the command line with <code>--cli</code>, to process several images at once.")),
      S)

S = ("En bref", "At a glance")
d.opener("3", S, ("La fiche technique et les limites de MiCONE.", "Technical facts and the limits of MiCONE."), "brief.jpg", S)

d.add(title(S, ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "2.2.5 · licence MIT"], ["Version", "2.2.5 · MIT license"]),
             (["Système", "macOS 14 ou plus"], ["System", "macOS 14 or later"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "English, French, Spanish, Italian"]),
             (["Technique", "Swift et SwiftUI, aucune dépendance"], ["Built with", "Swift and SwiftUI, no dependency"]),
             (["Distribution", "signée Developer ID et notariée par Apple, mises à jour depuis GitHub"], ["Distribution", "Developer ID signed and notarized by Apple, updates from GitHub"])]) +
      h3(("À savoir", "Good to know")) +
      bullets([("La création par IA passe par un service en ligne ; le reste fonctionne sur le Mac.", "AI creation uses an online service; everything else runs on your Mac."),
               ("Les clés API restent dans le Trousseau macOS.", "API keys stay in the macOS Keychain."),
               ("L'image d'origine n'est pas modifiée.", "The original image is not modified.")]),
      S)

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("MiCONE fait partie du DESKTOP MAC TOOLKIT.", "MiCONE is part of the DESKTOP MAC TOOLKIT.") +
      text("MiCONE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Code source : <b>github.com/starbudweiser/MiCONE</b>.",
           "MiCONE is released under the <b>MIT license</b>, as is and without warranty. Source code: <b>github.com/starbudweiser/MiCONE</b>.", tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction bloquée. github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature locked. github.com/sponsors/starbudweiser.")) +
      stats([("2", ("types d'icônes", "icon types")), ("4", ("services d'IA", "AI services")), ("4", ("langues", "languages")), ("2.2.5", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
