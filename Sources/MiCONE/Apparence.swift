import AppKit
import SwiftUI

/// Thème de l'appli : Socle sombre (par défaut) ou clair sable, choisi dans le menu Réglages.
@MainActor
enum Apparence {
    static let cle = "apparence"
    static let sombre = "sombre", sable = "sable"

    /// La variable `MICONE_THEME` impose un thème le temps d'un essai.
    static var choix: String {
        ProcessInfo.processInfo.environment["MICONE_THEME"] ?? UserDefaults.standard.string(forKey: cle) ?? sombre
    }

    /// Vrai si l'appli doit être en clair sable (`enregistre` : le choix suivi par la vue).
    static func estSable(_ enregistre: String) -> Bool { (ProcessInfo.processInfo.environment["MICONE_THEME"] ?? enregistre) == sable }

    static func appliquer() {
        Socle.apply(choix == sable ? .light : .dark)
        for w in NSApp.windows { habiller(w) }
    }

    /// En sable, la barre de titre des fenêtres secondaires prend la surface Socle ; en sombre, celle du système reste.
    /// La fenêtre principale (contenu plein cadre) garde toujours sa barre transparente.
    static func habiller(_ w: NSWindow) {
        guard w.styleMask.contains(.titled), !(w is NSPanel) else { return }
        let clair = choix == sable
        w.titlebarAppearsTransparent = clair || w.styleMask.contains(.fullSizeContentView)
        w.backgroundColor = clair ? NSColor(Socle.C.surfaceRaised) : .windowBackgroundColor
    }
}
