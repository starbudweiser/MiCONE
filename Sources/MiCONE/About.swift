import AppKit
import MiCONECore

/// Fenêtre « À propos » : modèle Socle (swift/AboutWindow.swift), mêmes mesures et même ordre.
@MainActor
enum About {
    private static var window: NSWindow?

    private static let sideMargin: CGFloat = 28
    private static let textWidth: CGFloat = 300

    static func show() {
        if window == nil { window = makeWindow() }
        guard let window else { return }
        Apparence.habiller(window)
        window.updaterCenter()   // au centre de la fenêtre de l'appli (règle Socle)
        window.present()
    }

    private static func label(_ text: String, size: CGFloat = 12, bold: Bool = false, secondary: Bool = false) -> NSTextField {
        let field = NSTextField(wrappingLabelWithString: text)
        field.font = bold ? NSFont.boldSystemFont(ofSize: size) : NSFont.systemFont(ofSize: size)
        field.textColor = NSColor(secondary ? Socle.C.textMuted : Socle.C.text)
        field.alignment = .center
        field.preferredMaxLayoutWidth = textWidth
        field.isSelectable = false
        field.translatesAutoresizingMaskIntoConstraints = false
        field.widthAnchor.constraint(lessThanOrEqualToConstant: textWidth).isActive = true
        return field
    }

    /// Nom de l'appli avec son « i » dans la couleur du logo.
    private static func brandedName() -> NSTextField {
        let field = label("MiCONE", size: 17, bold: true)
        let text = NSMutableAttributedString(attributedString: field.attributedStringValue)
        text.addAttribute(.foregroundColor, value: Brand.nsColor, range: NSRange(location: 1, length: 1))
        field.attributedStringValue = text
        return field
    }

    // Lien « Soutenir » (règle Socle « Fenêtre À propos ») : discret, seulement dans cette fenêtre.
    private final class SupportOpener: NSObject {
        @objc func go() { NSWorkspace.shared.open(URL(string: "https://github.com/sponsors/starbudweiser")!) }
    }
    private static let supportOpener = SupportOpener()

    private static func supportLink() -> NSButton {
        let title = NSAttributedString(string: "♥ " + L("apropos_soutien"), attributes: [
            .font: NSFont.systemFont(ofSize: 12, weight: .medium), .foregroundColor: NSColor(Socle.C.text),
            .underlineStyle: NSUnderlineStyle.single.rawValue])
        let button = NSButton(title: "", target: supportOpener, action: #selector(SupportOpener.go))
        button.isBordered = false
        button.attributedTitle = title
        return button
    }

    private static func makeWindow() -> NSWindow {
        let info = Bundle.main.infoDictionary ?? [:]
        let version = info["CFBundleShortVersionString"] as? String ?? "?"
        let build = info["CFBundleVersion"] as? String ?? "?"

        let icon = NSImageView(image: NSApp.applicationIconImage)
        icon.imageScaling = .scaleProportionallyUpOrDown
        icon.translatesAutoresizingMaskIntoConstraints = false
        icon.widthAnchor.constraint(equalToConstant: 84).isActive = true
        icon.heightAnchor.constraint(equalToConstant: 84).isActive = true

        let views: [NSView] = [
            icon,
            brandedName(),
            label(L("apropos_version", version, build), secondary: true),
            label(L("apropos_collection"), secondary: true),
            label(L("apropos_description")),
            label(L("apropos_auteurs"), bold: true),
            label(L("apropos_licence")),
            label(L("apropos_garantie"), secondary: true),
            supportLink(),
        ]
        let stack = NSStackView(views: views)
        stack.orientation = .vertical
        stack.alignment = .centerX
        stack.spacing = 12
        stack.setCustomSpacing(6, after: views[1])
        stack.setCustomSpacing(18, after: views[3])
        stack.edgeInsets = NSEdgeInsets(top: 28, left: sideMargin, bottom: 28, right: sideMargin)
        stack.translatesAutoresizingMaskIntoConstraints = false
        stack.widthAnchor.constraint(equalToConstant: textWidth + 2 * sideMargin).isActive = true

        let window = NSWindow(contentRect: .zero, styleMask: [.titled, .closable], backing: .buffered, defer: false)
        window.title = L("apropos_menu")
        window.isReleasedWhenClosed = false
        let content = NSView()
        content.addSubview(stack)
        NSLayoutConstraint.activate([
            stack.topAnchor.constraint(equalTo: content.topAnchor),
            stack.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            stack.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            stack.bottomAnchor.constraint(equalTo: content.bottomAnchor),
        ])
        window.contentView = content
        content.layoutSubtreeIfNeeded()
        content.layoutSubtreeIfNeeded()
        window.setContentSize(content.fittingSize)
        return window
    }
}
