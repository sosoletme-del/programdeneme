import Foundation

final class MoodViewModel: ObservableObject {
    @Published var morningMood: Mood = .neutral
    @Published var eveningMood: Mood = .neutral
    @Published var eveningNote: String = ""

    @Published private(set) var analysisText: String = ""

    func analyzeDay() {
        let delta = eveningMood.score - morningMood.score

        let changeSummary: String
        switch delta {
        case ..<0:
            changeSummary = "Gün içinde modun düştü. Sabah \(morningMood.rawValue), akşam \(eveningMood.rawValue)."
        case 0:
            changeSummary = "Modun gün boyu benzer kaldı: \(morningMood.rawValue)."
        default:
            changeSummary = "Günün iyi geçmiş görünüyor. Sabah \(morningMood.rawValue), akşam \(eveningMood.rawValue)."
        }

        let noteSummary: String
        if eveningNote.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
            noteSummary = "Not eklemediğin için yorum kısa tutuldu."
        } else {
            noteSummary = "Akşam notuna göre öne çıkan an: \"\(eveningNote)\""
        }

        analysisText = "\(changeSummary) \(noteSummary)"
    }

    func makeEntry() -> DayMoodEntry {
        DayMoodEntry(
            date: Date(),
            morningMood: morningMood,
            eveningMood: eveningMood,
            eveningNote: eveningNote
        )
    }
}
