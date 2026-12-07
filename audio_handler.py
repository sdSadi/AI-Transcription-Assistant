from pathlib import Path
from mutagen import File, MutagenError


def validate_audio(file_path):

    path = Path(file_path)
    valid_extensions = (".mp3", ".wav", ".m4a", ".flac", ".ogg", ".mpeg")
    max_file_size = 25 * 1024 * 1024
    max_duration = 30 * 60

    if not path.is_file():
        return False, "The selected file could not be found."

    if path.suffix.lower() not in valid_extensions:
        return (
            False,
            "Unsupported audio format. Please select an MP3, WAV M4A, or FLAC file.",
        )

    try:
        file_size = path.stat().st_size
    except OSError:
        return False, "Unable to access the selected file."

    if file_size <= 0:
        return False, "The selected audio file is empty."

    if file_size > max_file_size:
        return False, "The audio file exceeds the maximum upload size."

    try:
        audio = File(file_path)
    except (MutagenError, OSError):
        return (
            False,
            "Unable to read the audio file. It may be corrupted or inaccessible.",
        )

    if audio is None:
        return False, "The selected audio file is not a recognized auido file."

    if audio.info.length <= 0:
        return False, "The audio file has invalid duration."

    if audio.info.length >= max_duration:
        return False, "The audio duration exceeds the permitted limit."

    return True, "Audio Uploaded."
