import demucs.api
from pathlib import Path

def separateAudio(audioPath):
    output_dir = Path("audio/separated")
    output_dir.mkdir(parents=True, exist_ok=True)

    separator = demucs.api.Separator() # htdemucs is the best, htdemucs_6s for guitar and piano

    audio = Path(audioPath)

    origin, separated = separator.separate_audio_file(audio)

    # for file, sources in separated:
    for stem, source in separated.items():
        output_path = output_dir / f"{stem}_{audio.stem}.mp3"
        demucs.api.save_audio(source, output_path, samplerate=separator.samplerate)

def main():
    separateAudio("audio/I_Cant_Help_It.mp3")


if __name__ == "__main__":
    main()

