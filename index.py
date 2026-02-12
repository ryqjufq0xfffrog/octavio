import argparse
import json
import math
from os import path

parser = argparse.ArgumentParser(description='A script that generates frequency table for MIDI players like Timidity++.')

parser.add_argument("filename", type=str, help='The name of the file to write the output')
parser.add_argument("-i", "--interactive", action="store_true")
parser.add_argument("-n", "--name", type=str, help="The name of the temperament to use", default="equal")
parser.add_argument("-b", type=str, help="The note name or note number whose frequency you know", default="69")
parser.add_argument("-f", "--freq", type=float, help="The frequency of the note given with -b")
parser.add_argument("--rotate", type=int, help="Rotate tuning by...", default=0)

args = parser.parse_args()

def parseNote(s, default):
    try:
        return int(s)
    except:
        try:
            note = {
                "C": 0,
                "D": 2,
                "E": 4,
                "F": 5,
                "G": 7,
                "A": 9,
                "B": 11,
            }.get(s[0]);
            # handle sharp and flat
            count = 2
            if s[1] == "#":
                note += 1
            elif s[1] == "b":
                note -= 1
            else:
                count = 1
            # octave
            note += 12 * (int(s[count : len(s)]) + 1)
            return note
        except:
            return default

table_fh = open(path.join(path.dirname(path.abspath(__file__)), "cent_chart.json"))
table_json = json.load(table_fh)

name = args.name
baseN = parseNote(args.b, 69)
baseFreq = (args.freq or 440 * (2 ** ((baseN - 69) / 12))) * 1000
shiftN = args.rotate

# Interactive?
if(args.interactive):
    # octave
    name = input("Temperament? (default: {default})".format(default=name)) or name

    # baseN
    baseN = parseNote(input("Input the note whose frequency you know (default: {default}): ".format(default=baseN)), baseN)

    # baseFreq
    try:
        baseFreq = float(input("Input the frequency of that note (default: {default}): ".format(default=baseFreq / 1000))) * 1000
    except:
        pass

    # shiftN
    try:
        shiftN = int(input("Rotate tuning by (default: {default}): ".format(default=shiftN)))
    except:
        pass

octave = [x / 1200 for x in table_json[name]]

with open(args.filename, 'w') as f:
    for n in range(0, 128):
        print(round(2 ** (
            octave[(n - shiftN) % 12] - octave[(baseN - shiftN) % 12]
           + math.floor((n - shiftN) / 12) - math.floor((baseN - shiftN) / 12)
        ) * baseFreq), file=f)
