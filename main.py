import os
import src.consts as consts
import src.mp4_utils as mp4
import whisper

if __name__ == "__main__":
    os.makedirs(consts.PATH_INPUT_DIRECTORY, exist_ok=True)
    os.makedirs(consts.PATH_OUTPUT_DIRECTORY, exist_ok=True)

    vrModel = whisper.load_model("small")

    vrFiles = [f for f in os.listdir(consts.PATH_INPUT_DIRECTORY) if f.lower().endswith(consts.FILE_INPUT_EXTENSION)]

    for vrItem in vrFiles:
        print("Arquivo: ", vrItem)
        mp4.transcript_mp4(vrItem, vrModel)