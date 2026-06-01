import os
import src.consts as consts

import moviepy as mp


def _format_vtt_timestamp(prSeconds):
    vrTotalMilliseconds = int(round(max(prSeconds, 0) * 1000))
    vrHours, vrRemainder = divmod(vrTotalMilliseconds, 3_600_000)
    vrMinutes, vrRemainder = divmod(vrRemainder, 60_000)
    vrSeconds, vrMilliseconds = divmod(vrRemainder, 1000)
    return f"{vrHours:02}:{vrMinutes:02}:{vrSeconds:02}.{vrMilliseconds:03}"


def _write_vtt(prFilePath, prSegments):
    with open(prFilePath, "w", encoding="utf-8") as vrFile:
        vrFile.write("WEBVTT\n\n")

        for vrIndex, vrSegment in enumerate(prSegments, start=1):
            vrStart = _format_vtt_timestamp(vrSegment["start"])
            vrEnd = _format_vtt_timestamp(vrSegment["end"])
            vrText = vrSegment["text"].strip()

            if not vrText:
                continue

            vrFile.write(f"{vrIndex}\n")
            vrFile.write(f"{vrStart} --> {vrEnd}\n")
            vrFile.write(f"{vrText}\n\n")

def transcript_mp4(prFilePath, prModel):
    vrNome, vrExtensao = os.path.splitext(prFilePath)

    vrFileMp3 = os.path.join(consts.PATH_OUTPUT_DIRECTORY, vrNome + ".mp3")
    vrFileText = os.path.join(consts.PATH_OUTPUT_DIRECTORY, vrNome + consts.FILE_OUTPUT_TEXT_EXTENSION)
    vrFileVtt = os.path.join(consts.PATH_OUTPUT_DIRECTORY, vrNome + consts.FILE_OUTPUT_VTT_EXTENSION)

    #converter de mp4 para mp3
    with mp.VideoFileClip(os.path.join(consts.PATH_INPUT_DIRECTORY, prFilePath)) as clip:
        clip.audio.write_audiofile(vrFileMp3, codec=consts.CODEC, bitrate=consts.BITRATE)

    result = prModel.transcribe(vrFileMp3)

    with open(vrFileText, "w", encoding="utf-8") as file:
        file.write(result["text"])

    _write_vtt(vrFileVtt, result.get("segments", []))