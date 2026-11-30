#!/usr/bin/env python3
from pathlib import Path
import os
import sys
import subprocess
import argparse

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
    musicDir = (Path(os.getenv("HOME")) / "Music").resolve() # Linux only
    musicFiles = musicDir.rglob('*.mp3')
    filtered = []

    term = termToSearch.lower()

    for music in musicFiles:
        if str(music).lower().find(term) != -1:
            filtered.append(music)

    return filtered

def main():
    args = parserOptions()

    term = args.term
    mpvOptions = args.options

    print(f"[*] Searching for \"{term}\"")

    resultSearch = searchMusic(term)
    resultLen = len(resultSearch)

    if resultLen == 0:
        print("[!] No music was found")
        sys.exit(0)

    elif resultLen == 1:
        musicToPlay = str(resultSearch[0])

        print(f"[*] Playing {musicToPlay}")
        if mpvOptions is None:
            subprocess.run(["mpv", musicToPlay])
        else:
            subprocess.run(["mpv", mpvOptions, musicToPlay])
        sys.exit(0)

    elif args.all:
        musicToPlay = ""

        for music in resultSearch:
            musicToPlay += str(music) + " "

        musicToPlay.strip()

        print(f"[*] Playing all the {resultLen} results")
        if mpvOptions is None:
            subprocess.run(["mpv", musicToPlay])
        else:
            subprocess.run(["mpv", mpvOptions, musicToPlay])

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

    musicToPlay = resultSearch[userChoice-1]
    
    print(f"\n[*] Playing \"{musicToPlay.stem}\"")
    if mpvOptions is None:
        subprocess.run(["mpv", musicToPlay])
    else:
        subprocess.run(["mpv", mpvOptions, musicToPlay])

if __name__ == "__main__":
    main()
