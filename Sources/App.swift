// mPARLE — traduction de n'importe quel texte sélectionné. Appli de barre de menus.
import AppKit
import SwiftUI

@main
struct MParleApp {
    static func main() {
        let app = NSApplication.shared
        let delegate = AppDelegate()
        app.delegate = delegate
        app.setActivationPolicy(.accessory)
        app.run()
    }
}

@MainActor
final class AppDelegate: NSObject, NSApplicationDelegate {
    private var item: NSStatusItem!
    private var windows: [String: NSWindow] = [:]

    func applicationDidFinishLaunching(_ n: Notification) {
        applyTheme()
        NSApp.mainMenu = editMenu()
        NSApp.servicesProvider = self
        item = NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)
        if let b = item.button {
            let img = NSImage(systemSymbolName: "character.bubble", accessibilityDescription: Brand.name)
            img?.isTemplate = true; b.image = img
            b.target = self; b.action = #selector(openMenu); b.sendAction(on: [.leftMouseUp, .rightMouseUp])
        }
        let h1 = Prefs.hotkey(1), h2 = Prefs.hotkey(2), h3 = Prefs.hotkey(3)
        HotKeys.shared.register(1, code: h1.code, mods: h1.mods) { [weak self] in self?.translateSelection() }
        HotKeys.shared.register(2, code: h2.code, mods: h2.mods) { [weak self] in self?.showQuick() }
        HotKeys.shared.register(3, code: h3.code, mods: h3.mods) { [weak self] in self?.translateScreen() }
        Timer.scheduledTimer(withTimeInterval: 3600, repeats: true) { _ in Task { @MainActor in Updater.shared.tick() } }
        Task { @MainActor in Updater.shared.tick() }
        SystemAccess.setUp(lang: { L.lang }, why: ["fr", "en", "es", "it"].map { L.tables[$0]?["access.why"] ?? "" })
        if !Selection.trusted { SystemAccess.ask() }
        // Aide aux captures d'écran (variable d'environnement, sans effet en usage normal) : ouvre une fenêtre sans prendre le focus.
        if let shot = ProcessInfo.processInfo.environment["MPARLE_SHOT"] {
            switch shot {
            case "quick": showQuick()
            case "settings": showSettings()
            case "history": showHistory()
            case "about": showAbout()
            case "ocr":   // essai de la lecture sur une image, sans capture d'écran
                if let f = ProcessInfo.processInfo.environment["MPARLE_OCR_IMAGE"] {
                    Task { @MainActor in self.showScreenText(await ScreenText.read(URL(fileURLWithPath: f))) }
                }
            case "bubble": BubbleController.shared.show(text: ProcessInfo.processInfo.environment["MPARLE_DEMO_TEXT"] ?? "", editable: false)
            default: break
            }
        }
    }

    func applicationShouldTerminateAfterLastWindowClosed(_ s: NSApplication) -> Bool { false }

    /// Menu « Édition » : invisible pour une appli de barre de menus, mais sans lui ⌘X, ⌘C, ⌘V, ⌘A et ⌘Z restent sans effet dans les champs.
    private func editMenu() -> NSMenu {
        let edit = NSMenu(title: L.t("menu.edit"))
        func add(_ key: String, _ sel: Selector, _ eq: String, _ mods: NSEvent.ModifierFlags = .command) {
            let i = edit.addItem(withTitle: L.t(key), action: sel, keyEquivalent: eq); i.keyEquivalentModifierMask = mods
        }
        add("edit.undo", Selector(("undo:")), "z")
        add("edit.redo", Selector(("redo:")), "z", [.command, .shift])
        edit.addItem(.separator())
        add("edit.cut", #selector(NSText.cut(_:)), "x")
        add("edit.copy", #selector(NSText.copy(_:)), "c")
        add("edit.paste", #selector(NSText.paste(_:)), "v")
        add("edit.selectall", #selector(NSText.selectAll(_:)), "a")
        let bar = NSMenu()
        bar.addItem(NSMenuItem())   // premier emplacement : menu de l'appli
        bar.addItem(NSMenuItem()); bar.items[1].submenu = edit
        return bar
    }

    // Menu sous l'icône (jamais statusItem.menu)
    @objc private func openMenu() {
        guard let b = item.button else { return }
        let m = NSMenu()
        func add(_ t: String, _ sel: Selector, key: String = "") { let i = NSMenuItem(title: t, action: sel, keyEquivalent: key); i.target = self; m.addItem(i) }
        let h1 = Prefs.hotkey(1), h2 = Prefs.hotkey(2), h3 = Prefs.hotkey(3)
        add(L.t("menu.translate") + "   " + shortcutLabel(code: h1.code, mods: h1.mods), #selector(translateSelection))
        add(L.t("menu.screen") + "   " + shortcutLabel(code: h3.code, mods: h3.mods), #selector(translateScreen))
        add(L.t("menu.quick") + "   " + shortcutLabel(code: h2.code, mods: h2.mods), #selector(showQuick))
        add(L.t("menu.history"), #selector(showHistory))
        m.addItem(.separator())
        add(L.t("menu.settings"), #selector(showSettings), key: ",")
        add(L.t("menu.about"), #selector(showAbout))
        m.addItem(.separator())
        add(L.t("menu.quit"), #selector(quit), key: "q")
        m.popUp(positioning: nil, at: NSPoint(x: 0, y: b.isFlipped ? b.bounds.maxY + 4 : -4), in: b)
    }

    @objc func translateSelection() {
        Task { @MainActor in
            guard Selection.trusted else {
                if SystemAccess.byHand { SystemAccess.ask() } else { BubbleController.shared.showMessage(L.t("bubble.needAX")) }
                return
            }
            guard let g = await Selection.grab() else { BubbleController.shared.showMessage(L.t("bubble.nosel")); return }
            BubbleController.shared.show(text: g.text, editable: g.editable)
        }
    }
    @objc func translateScreen() {
        BubbleController.shared.close()
        Task { @MainActor in
            guard CGPreflightScreenCaptureAccess() else {
                _ = CGRequestScreenCaptureAccess(); BubbleController.shared.showMessage(L.t("bubble.needScreen")); return
            }
            guard let t = await ScreenText.grab() else { return }
            showScreenText(t)
        }
    }
    private func showScreenText(_ t: String) {
        if t.isEmpty { BubbleController.shared.showMessage(L.t("bubble.notext")) }
        else { BubbleController.shared.show(text: t, editable: false) }
    }
    /// Service macOS « Traduire avec mPARLE » (menu Services de toute appli).
    @objc func translateService(_ pboard: NSPasteboard, userData: String, error: AutoreleasingUnsafeMutablePointer<NSString>) {
        guard let t = pboard.string(forType: .string), !t.isEmpty else { return }
        DispatchQueue.main.async { BubbleController.shared.show(text: t, editable: false) }
    }
    @objc func showQuick() { show("quick", title: L.t("quick.title"), size: NSSize(width: 640, height: 330)) { AnyView(QuickView()) } }
    @objc func showHistory() { show("history", title: L.t("hist.title"), size: NSSize(width: 480, height: 520)) { AnyView(HistoryView()) } }
    @objc func showSettings() { show("settings", title: L.t("set.title"), size: NSSize(width: 560, height: 640)) { AnyView(SettingsView()) } }
    @objc func showAbout() { About.show() }
    @objc func quit() { NSApp.terminate(nil) }

    private func show(_ key: String, title: String, size: NSSize, _ view: () -> AnyView) {
        if windows[key] == nil {
            let w = NSWindow(contentRect: NSRect(origin: .zero, size: size), styleMask: [.titled, .closable, .miniaturizable, .resizable], backing: .buffered, defer: false)
            w.title = title; w.isReleasedWhenClosed = false
            w.titlebarAppearsTransparent = true   // clair sable jusque dans la barre de titre
            w.backgroundColor = NSColor(name: nil) { $0.bestMatch(from: [.darkAqua, .aqua]) == .darkAqua ? .windowBackgroundColor : NSColor(srgbRed: 0xec / 255, green: 0xe3 / 255, blue: 0xd0 / 255, alpha: 1) }
            w.contentView = NSHostingView(rootView: view())
            w.center(); windows[key] = w
        }
        windows[key]?.present()
    }
}
