import os
import src.consts as consts

import moviepy as mp
import speech_recognition as sr
import sys
from pydub import AudioSegment

def transcript_mp4(prFilePath, prModel):
    vrNome, vrExtensao = os.path.splitext(prFilePath)

    vrFileMp3  = consts.PATH_OUTPUT_DIRECTORY + vrNome + ".mp3"
    vrFilemp4t = consts.PATH_OUTPUT_DIRECTORY + vrNome + ".md"

    #converter de mp4 para mp3
    clip = mp.VideoFileClip(consts.PATH_INPUT_DIRECTORY + prFilePath)

    clip.audio.write_audiofile(vrFileMp3, codec=consts.CODEC, bitrate=consts.BITRATE)

    result = prModel.transcribe(vrFileMp3)

    with open(vrFilemp4t, "w", encoding="utf-8") as file: 
        file.write(result["text"])