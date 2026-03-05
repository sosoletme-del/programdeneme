Param(
  [string]$Python = "python"
)

# 1) PyInstaller yükle
& $Python -m pip install --upgrade pyinstaller

# 2) Tek EXE üret
& $Python -m PyInstaller --noconfirm --onefile --windowed --name MoodMirror windows_app/mood_mirror.py

Write-Host "Derleme tamamlandı. EXE konumu: dist/MoodMirror.exe"
