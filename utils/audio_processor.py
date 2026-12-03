import glob
import os
import shutil


def _find_ffmpeg_dir() -> str | None:
    """Locate a directory with ffmpeg and ffprobe and ensure it is on PATH."""
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if ffmpeg and ffprobe:
        return os.path.dirname(ffmpeg)

    candidates: list[str] = []
    if os.name == "nt":
        try:
            import winreg

            for root, subkey in (
                (winreg.HKEY_CURRENT_USER, r"Environment"),
                (
                    winreg.HKEY_LOCAL_MACHINE,
                    r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment",
                ),
            ):
                try:
                    with winreg.OpenKey(root, subkey) as key:
                        raw_path, _ = winreg.QueryValueEx(key, "Path")
                        for entry in raw_path.split(os.pathsep):
                            expanded = os.path.expandvars(entry.strip())
                            if expanded:
                                candidates.append(expanded)
                except OSError:
                    pass
        except ImportError:
            pass

        local_app_data = os.environ.get("LOCALAPPDATA", "")
        if local_app_data:
            candidates.extend(
                glob.glob(
                    os.path.join(
                        local_app_data,
                        "Microsoft",
                        "WinGet",
                        "Packages",
                        "Gyan.FFmpeg*",
                        "*",
                        "bin",
                    )
                )
            )
            candidates.append(os.path.join(local_app_data, "Microsoft", "WinGet", "Links"))
        candidates.append(r"C:\ffmpeg\bin")

    for directory in candidates:
        if not os.path.isdir(directory):
            continue
        ffmpeg_exe = os.path.join(directory, "ffmpeg.exe" if os.name == "nt" else "ffmpeg")
        ffprobe_exe = os.path.join(directory, "ffprobe.exe" if os.name == "nt" else "ffprobe")
        if os.path.isfile(ffmpeg_exe) and os.path.isfile(ffprobe_exe):
            current_path = os.environ.get("PATH", "")
            if directory not in current_path.split(os.pathsep):
                os.environ["PATH"] = directory + os.pathsep + current_path
            return directory

    return None


FFMPEG_DIR = _find_ffmpeg_dir()

import yt_dlp
from pydub import AudioSegment

DOWNLOAD_DIR = 'downloades'
os.makedirs(DOWNLOAD_DIR,exist_ok = True)

def download_youtube_audio(url :str) ->str:
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")
    ffmpeg_dir = FFMPEG_DIR or _find_ffmpeg_dir()
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path,
        "js_runtimes": {"deno": {}, "node": {}},
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
                "preferredquality": "192",
            }
        ],
        "quiet": True,
    }
    if ffmpeg_dir:
        ydl_opts["ffmpeg_location"] = ffmpeg_dir
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = os.path.splitext(ydl.prepare_filename(info))[0] + ".wav"
    return filename



def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to WAV format using pydub."""
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000) #16khz
    audio.export(output_path, format="wav")
    return output_path



def chunk_audio(wav_path : str , chunk_minutes : int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000 

    chunks = []

    for i, start in enumerate(range(0,len(audio),chunk_ms)):
        chunk = audio[start : start + chunk_ms]
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        chunk.export(chunk_path , format = "wav")

        chunks.append(chunk_path)
    
    return chunks

def process_input(source: str) -> list:
    if source.startswith("http://") or source.startswith("https://"):
        print("Detected YouTube URL. Downloading audio...")
        wav_path = download_youtube_audio(source)
    else:
        print("Detected local file. Converting to WAV...")
        wav_path = convert_to_wav(source)

    print("Chunking audio...")
    chunks = chunk_audio(wav_path)
    print(f"Audio ready — {len(chunks)} chunk(s) created.")
    return chunks