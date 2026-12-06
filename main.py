#!/usr/bin/env python3
from pathlib import Path
import os
import sys
import subprocess
import argparse
import shutil

def parserOptions():
    parser = argparse.ArgumentParser(description="A music player written in Python. Created by GreenBoots!",
                                     epilog="The music is life! ^-^")

    parser.add_argument('term',
                        help="search by this term in this device")

    # Pass arguments to MPV directly
    parser.add_argument('-o', '--options',
                        help="parse the arguments to pass directly to MPV Player")

    # Play all musics
    parser.add_argument('-a', '--all',
                        action='store_true',
                        help="select all files from the search")

    return parser.parse_args()

def searchMusic(termToSearch):
    musicDir = (Path(Path.home() / "Music")).resolve()

    if musicDir.is_dir() is False:
        print(f"[!] \"{str(musicDir)}\" doesn't exist!")
        sys.exit(1)

    musicFiles = musicDir.rglob('*.mp3')
    filtered = []

    term = termToSearch.lower()

    for music in musicFiles:
        if str(music).lower().find(term) != -1:
            filtered.append(music)

    return filtered

def main():
    if shutil.which("mpv") is None:
        print("[!] MPV wasn't found in the PATH")
        sys.exit(1)

    args = parserOptions()

    cmdToExecute = ["mpv"]
    term = args.term
    mpvOptions = args.options

    if not mpvOptions is None:
        cmdToExecute.append(mpvOptions)

    resultSearch = searchMusic(term)
    resultLen = len(resultSearch)

    if resultLen == 0:
        print("[!] No music was found")
        sys.exit(0)

    elif resultLen == 1:
        musicToPlayPath = str(resultSearch[0])
        musicToPlayName = str(resultSearch[0].stem) 

        cmdToExecute.append(musicToPlayPath)

        print(f"[*] Playing \"{musicToPlayName}\"")
        subprocess.run(cmdToExecute)

        sys.exit(0)

    elif args.all is True:
        for music in resultSearch:
            cmdToExecute.append(str(music))

        print(f"[*] Playing all the {resultLen} results")
        subprocess.run(cmdToExecute)

        sys.exit(0)

    for number, music in enumerate(resultSearch, start=1):
        print(f"[{number}]\t{str(resultSearch[number-1].stem)}")
        
    print("[0]\tExit")

    while True:
        userChoice = int(input("Select a music: "))

        if userChoice < 0 or userChoice > resultLen:
            continue
        
        elif userChoice == 0:
            print("[!] Exiting...")
            sys.exit(0)

        break

    musicToPlayPath = resultSearch[userChoice-1]
    musicToPlayName = str(musicToPlayPath.stem)

    cmdToExecute.append(musicToPlayPath)
    
    print(f"\n[*] Playing \"{musicToPlayName}\"")
    subprocess.run(cmdToExecute)

if __name__ == "__main__":
    main()
