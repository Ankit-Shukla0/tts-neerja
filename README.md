# Loacal Volcal

A local browser app for creating MP3 voice prompts with Microsoft Neerja Neural (English, India). Type up to 2,000 characters, adjust the speed and pitch, then choose **Generate audio** and **Download MP3**.

## Windows setup

Install Python 3.12 and Git. Run these commands in PowerShell or the Antigravity terminal.

```powershell
git clone https://github.com/Ankit-Shukla0/tts-neerja.git
cd tts-neerja
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe Neerja.py
```

The app opens at [127.0.0.1:18765](http://127.0.0.1:18765/). Keep the terminal open during use. Press Ctrl+C to stop the server. After setup, double-click **Start Neerja.cmd** to launch it again.

## Voices and privacy

- **Neerja Neural** sends text to Microsoft's online speech service through the third-party edge-tts library. This path needs internet access and no Azure key. Availability depends on the upstream service.
- **Offline voices** use your browser's installed speech voices for playback only. Available voices vary by computer.
- **Voice settings** offers an optional Azure Speech route with your own region and key. Azure charges may apply. Keep credentials out of the repository.

The Python server listens only on the local loopback address. It returns audio in memory. Save the MP3 from the browser to keep a copy. The page includes a short embedded Neerja sample for “Maximum volume” at default settings.
