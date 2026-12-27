# AI Transcription Assistant

A Python desktop app for turning recorded speech into text, being built for my A-level Computer Science NEA. It currently handles user accounts and lets you upload, check and play audio files. Speech-to-text is not connected yet.

One interesting issue I worked through was getting the button hover animations to expand evenly rather than shifting towards the bottom-right. I fixed this by calculating the button's new position alongside its dimensions, using its original geometry to keep the expansion centred.

![Audio workspace](images/screenshots/audio_workspace.png)
*Audio workspace*

**Built with:** Python, PySide6 (Qt Designer), PostgreSQL, Psycopg, Argon2, Mutagen

## Progress

### Iteration 1: Desktop interface (done)

- Built the main window in Qt Designer with page-based navigation, including settings
- Added a collapsible sidebar and button hover animations

![Sidebar](images/screenshots/sidebar_animation.gif)
*Sidebar Collapsing*

### Iteration 2: User accounts (done)

- Registration, sign-in, sign-out and guest access
- Username and password validation
- Passwords hashed with Argon2
- Account data stored in PostgreSQL using parameterised queries
- Show/hide toggle on password fields

![Sign-in](images/screenshots/signin.png)
*Sign in*

### Iteration 3: Audio upload and management (done)

- Upload multiple files through a file picker or drag and drop
- Accepts MP3, WAV, M4A, FLAC, OGG and MPEG, up to 25 MB and 30 minutes
- Rejected files show the reason
- Displays duration, size, format, bitrate, sample rate and channels
- Play, pause, seek, volume and mute controls
- Remove files from the list

![Upload and playback](images/screenshots/drag&drop.gif)
*Drag and Drop*

### Iteration 4: Transcription (in progress)

- Built the transcription page, opened from the audio workspace
- Play/pause, seek and mute controls, with elapsed and total time
- Playback speed selector
- To do: connect a speech-to-text API and display the transcript
- To do: save recordings and transcripts for signed-in users

![Transcription page](images/screenshots/transcription_session.png)
*Incomplete Transcription Page*

### Voice recording and live transcription (planned)

- Record from the microphone
- Transcribe speech as it is recorded

## How to run locally

Requires Python and a running PostgreSQL server, with `createdb` and `psql` on your PATH.

```bash
git clone https://github.com/sdSadi/AI-Transcription-Assistant.git
cd AI-Transcription-Assistant
python -m pip install PySide6 "psycopg[binary]" argon2-cffi mutagen
```

```bash
createdb -U postgres transcription_db
psql -U postgres -d transcription_db -c "CREATE TABLE users (user_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, username TEXT NOT NULL UNIQUE, password_hash TEXT NOT NULL);"
```

```bash
python main.py
```

The app asks for your PostgreSQL password in the terminal. Connection settings are in `database.py`.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Starts the application |
| `mainWindow.py` | Navigation and account actions |
| `audio_workspace.py` | File upload, file list and playback |
| `audio_handler.py` | Audio validation and metadata |
| `transcription_session.py` | Transcription page controls |
| `account_handler.py` | Input validation and password hashing |
| `database.py` | PostgreSQL connection and queries |
| `animations.py` | Sidebar and button animations |
| `ui_userInterface.py` | Generated interface code |
| `resource.qrc` | Bundled asset list |