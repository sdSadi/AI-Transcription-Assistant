from pathlib import Path
from mutagen import File, MutagenError


def extract_metadata(file_path, audio):
    path = Path(file_path)

    filename = path.name
    duration = format_duration(audio.info.length)
    audio_size = format_file_size(path.stat().st_size)
    audio_format = path.suffix.upper().lstrip(".")
    bitrate = getattr(audio.info, "bitrate", None)
    sample_rate = getattr(audio.info, "sample_rate", None)
    channels = getattr(audio.info, "channels", None)

    metadata = {
        "filename": filename,
        "duration": duration,
        "size": audio_size,
        "audio_format": audio_format,
        "bitrate": bitrate,
        "sample_rate": sample_rate,
        "channels": channels,
    }

    return metadata


def format_duration(duration):
    duration = int(duration)
    minutes = duration // 60
    seconds = duration % 60
    formatted_duration = f"{minutes:02d}:{seconds:02d}"

    return formatted_duration


def format_file_size(file_size):
    converted_size = file_size / (1000 * 1000)
    formatted_size = f"{converted_size:.2f} MB"

    return formatted_size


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

    return True, audio
