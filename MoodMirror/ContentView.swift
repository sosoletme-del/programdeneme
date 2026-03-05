import SwiftUI

struct ContentView: View {
    @StateObject private var viewModel = MoodViewModel()

    var body: some View {
        NavigationView {
            Form {
                Section("Sabah") {
                    Picker("Sabah modun", selection: $viewModel.morningMood) {
                        ForEach(Mood.allCases) { mood in
                            Text(mood.rawValue).tag(mood)
                        }
                    }
                }

                Section("Akşam") {
                    Picker("Akşam modun", selection: $viewModel.eveningMood) {
                        ForEach(Mood.allCases) { mood in
                            Text(mood.rawValue).tag(mood)
                        }
                    }

                    TextField("İstersen günün anısını yaz", text: $viewModel.eveningNote, axis: .vertical)
                        .lineLimit(3...6)
                }

                Section {
                    Button("Farkı Yorumla") {
                        viewModel.analyzeDay()
                    }
                }

                if !viewModel.analysisText.isEmpty {
                    Section("Yorum") {
                        Text(viewModel.analysisText)
                            .font(.body)
                    }
                }
            }
            .navigationTitle("Mood Mirror")
        }
    }
}
