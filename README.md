# Mood Mirror (Windows Masaüstü)

Bu proje artık **Windows'ta kurulabilir/çalıştırılabilir** basit bir masaüstü uygulamasıdır.

## Özellikler

- Sabah modunu seç.
- Akşam modunu seç.
- İstersen akşam notu (anı) yaz.
- "Farkı Yorumla" butonuyla sabah-akşam mood farkını otomatik yorumla.

## Proje dosyaları

- `windows_app/mood_mirror.py` → Tkinter tabanlı Windows masaüstü uygulaması.
- `windows_app/build_windows_exe.ps1` → Tek dosya `.exe` üretmek için PowerShell scripti.

## Windows'ta çalıştırma (Python ile)

1. Python 3.10+ kur.
2. Projeyi indir/klonla.
3. PowerShell aç ve proje klasöründe çalıştır:

```powershell
python windows_app/mood_mirror.py
```

## Windows için .exe üretme (kurulabilir dağıtım adımı)

PowerShell'de proje kökünde:

```powershell
./windows_app/build_windows_exe.ps1
```

Derleme sonrası çıktı:

- `dist/MoodMirror.exe`

Bunu doğrudan Windows'ta çalıştırabilirsin. İstersen daha sonra Inno Setup ile klasik kurulum sihirbazı (`.msi`/installer benzeri) da eklenebilir.

## Not

Önceki SwiftUI iOS iskeleti repo içinde tutuldu; ancak aktif kullanım senaryosu artık Windows masaüstüdür.
