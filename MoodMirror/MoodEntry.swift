import Foundation

enum Mood: String, CaseIterable, Codable, Identifiable {
    case veryBad = "😞 Çok Kötü"
    case bad = "🙁 Kötü"
    case neutral = "😐 Nötr"
    case good = "🙂 İyi"
    case veryGood = "😄 Çok İyi"

    var id: String { rawValue }

    var score: Int {
        switch self {
        case .veryBad: return 1
        case .bad: return 2
        case .neutral: return 3
        case .good: return 4
        case .veryGood: return 5
        }
    }
}

struct DayMoodEntry: Codable {
    let date: Date
    let morningMood: Mood
    let eveningMood: Mood
    let eveningNote: String
}
