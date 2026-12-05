// mPARLE — zone d'écran : capture par l'outil macOS, puis lecture du texte avec Vision (sur l'appareil).
import AppKit
import Vision

@MainActor
enum ScreenText {
    private static var busy = false

    /// Laisse tracer un rectangle et renvoie le texte lu. nil : capture annulée (Échap) ou déjà en cours.
    static func grab() async -> String? {
        guard !busy else { return nil }
        busy = true; defer { busy = false }
        let url = FileManager.default.temporaryDirectory.appendingPathComponent("mparle-\(UUID().uuidString).png")
        defer { try? FileManager.default.removeItem(at: url) }
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/usr/sbin/screencapture")
        p.arguments = ["-i", "-x", "-o", url.path]
        await withCheckedContinuation { (c: CheckedContinuation<Void, Never>) in
            p.terminationHandler = { _ in c.resume() }
            do { try p.run() } catch { p.terminationHandler = nil; c.resume() }
        }
        guard FileManager.default.fileExists(atPath: url.path) else { return nil }
        return await read(url)
    }

    /// Texte de l'image, lignes d'un même paragraphe réunies pour que la traduction garde le sens des phrases.
    nonisolated static func read(_ url: URL) async -> String {
        var req = RecognizeTextRequest()
        req.recognitionLevel = .accurate
        req.automaticallyDetectsLanguage = true
        req.usesLanguageCorrection = true
        guard let found = try? await req.perform(on: url) else { return "" }
        var text = ""
        var last: CGRect?
        for o in found {
            guard let line = o.topCandidates(1).first?.string else { continue }
            let box = o.boundingBox.cgRect   // normalisé, origine en bas à gauche
            if let l = last {
                // Nouveau paragraphe : grand écart vertical, ou ligne qui ne se trouve pas sous la précédente.
                let gap = l.minY - box.maxY
                text += gap > box.height * 0.8 || gap < -box.height * 0.5 ? "\n" : " "
            }
            text += line; last = box
        }
        return text
    }
}
