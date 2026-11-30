#!/usr/bin/env python3
from pathlib import Path
import os
import sys
import subprocess

HELPMESSAGE=f"""Usage:\n  {sys.argv[0]} [OPTIONS] <SEARCH>
Options:
  -o    pass the args to MPV Player
  -a    play all the results
Help:
  -h    show this help menu"""

def usageHelp():
    print(HELPMESSAGE)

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
    if len(sys.argv) < 2:
        usageHelp()
        sys.exit(1)

    term = sys.argv[1]

    #for i in searchMusic(term):
        #print(i)

    musics = str(searchMusic(term)[0])
    print(musics)
    input()

    subprocess.run(["mpv", musics])

if __name__ == "__main__":
    main()
