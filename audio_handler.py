from pathlib import Path
from mutagen import File, MutagenError


def extract_metadata(file_path, audio):
    path = Path(file_path)

    filename = path.name
    duration = format_duration(audio.info.length)
    audio_size = format_file_size(path.stat().st_size)
    audio_format = path.suffix.upper().lstrip(".")
    bitrate = format_bitrate(getattr(audio.info, "bitrate", None))
    sample_rate = format_sample_rate(getattr(audio.info, "sample_rate", None))
    channels = getattr(audio.info, "channels", None)

    metadata = {
        "filename": filename,
        "seconds": round(audio.info.length),
        "duration": duration,
        "size": audio_size,
        "size_bytes": path.stat().st_size,
        "audio_format": audio_format,
        "bitrate": bitrate,
        "bitrate_bps": getattr(audio.info, "bitrate", None),
        "sample_rate_hz": getattr(audio.info, "sample_rate", None),
        "sample_rate": sample_rate,
        "channels": channels,
    }

    return metadata


def format_sample_rate(sample_rate):
    if sample_rate is None:
        return "_____"

    return f"{sample_rate} Hz"


def format_bitrate(bitrate):
    if bitrate is None:
        return "_____"

    formatted_bitrate = bitrate / 1000

    return f"{formatted_bitrate:.0f} kbps"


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

    try:
        # Validate file path
        if not path.is_file():
            return False, "The selected file could not be found."

        # Validate extension
        if path.suffix.lower() not in valid_extensions:
            return False, "Unsupported audio format."

        # Validate file size
        file_size = path.stat().st_size

        if file_size <= 0:
            return False, "The selected audio file is empty."

        if file_size > max_file_size:
            return False, "The audio file exceeds the maximum upload size."

        # Validate audio
        audio = File(file_path)

        if audio is None:
            return False, "Unrecognised audio file."

        # Validate duration
        duration = getattr(audio.info, "length", None)

        if duration is None or duration <= 0:
            return False, "The audio file has an invalid duration."

        if duration > max_duration:
            return False, "The audio duration exceeds the permitted limit."

        return True, audio

    except (MutagenError, OSError):
        return False, "The audio file may be corrupted or inaccessible."
