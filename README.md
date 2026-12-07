# AI Transcription Assistant

AI Transcription Assistant is a Python desktop application I’m building for my A-level Computer Science NEA. Its goal is to let users turn spoken audio into text and manage their transcripts in one place.

The project is in active development. The desktop interface and account system are implemented, and I’ve started building the audio input workflow.

## Development progress

| Iteration | Status | Features |
| --- | --- | --- |
| 1. Desktop interface | Implemented | Main workspace, collapsible sidebar, and navigation to settings |
| 2. User accounts | Implemented | Account registration with username and password validation, sign-in, sign-out, guest access, show/hide password controls, and Argon2 password hashing |
| 3. Audio input | In progress | The file picker can select MP3, WAV, M4A, and FLAC files. Audio validation and processing are still to come. |
| Speech-to-text and transcript history | Planned | Connect a speech-to-text API, display the resulting transcript, and let signed-in users access their saved recordings and transcripts. |
| Voice recording and real-time transcription | Planned | Capture microphone audio and add a live transcription workflow. |

## Built with

- **Python** for application logic
- **PySide6 and Qt Designer** for the desktop interface
- **PostgreSQL and Psycopg** for account storage
- **Argon2** for hashing and verifying account passwords

## Run locally

You’ll need Python and a running PostgreSQL server. The app connects to PostgreSQL at startup, including when you intend to continue as a guest.

1. Clone the repository and install the Python dependencies.

   ```bash
   git clone https://github.com/sdSadi/AI-Transcription-Assistant.git
   cd AI-Transcription-Assistant
   python -m pip install PySide6 "psycopg[binary]" argon2-cffi
   ```

2. Create a PostgreSQL database named `transcription_db`. Connect to that database in pgAdmin or `psql` and run:

   ```sql
   CREATE TABLE IF NOT EXISTS users (
       user_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
       username TEXT NOT NULL UNIQUE,
       password_hash TEXT NOT NULL
   );
   ```

   The default connection in `database.py` uses `localhost`, port `5432`, and the `postgres` role. If your local setup uses different settings, update the connection parameters in your local copy.

3. Launch the app from a terminal.

   ```bash
   python main.py
   ```

   Enter your PostgreSQL password when prompted in the terminal. Once the window opens, you can create an app account, sign in, or continue as a guest.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Starts the Qt application and opens the main window |
| `mainWindow.py` | Handles navigation, account actions, and audio file selection |
| `account_handler.py` | Validates registration inputs and hashes or verifies passwords |
| `database.py` | Manages the PostgreSQL connection and user queries |
| `ui_userInterface.py` | Contains the generated PySide6 interface |
| `resource.qrc` | Lists the assets bundled into the Qt resource module |