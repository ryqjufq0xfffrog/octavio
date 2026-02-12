# octavio
This program generates frequency tables for MIDI players like Timidity++.

# Usage
```
$ python3 index.py <path/to/output> -i # for interactive generation

$ python3 index.py <path/to/output> -n <temperament name> -b A4 -f 440 -r <path/to/table.json> --rotate 4
```
Specify -i for interactive mode.

-b option accepts both string representation (e.g. A4, C3) and number representation (e.g. 69, 48) of a MIDI note.

Available temperaments are "equal", "quarter-meantone", "one-sixth-meantone", and "werckmeister". Defaults to equal temperament.
To use other temperaments that are not predefined in this program, edit `cent_chart.json` or specify alternative JSON file containing temperament definitions with `-r`.
```
$ python3 index.py -h
usage: index.py [-h] [-i] [-n NAME] [-b B] [-f FREQ] [-r REF] [--rotate ROTATE] filename

A script that generates frequency table for MIDI players like Timidity++.

positional arguments:
  filename              Path to the file to write the output

options:
  -h, --help            show this help message and exit
  -i, --interactive
  -n NAME, --name NAME  The name of the temperament to use
  -b B                  The note name or note number whose frequency you know
  -f FREQ, --freq FREQ  The frequency of the note given with -b
  -r REF, --ref REF     JSON file containing temperament definitions (interval sizes in cents relative to C)
  --rotate ROTATE       Rotate tuning by...
```
The output file can be used in Timidity++. You can use this file with option `-Z`:
```
$ python3 index.py sample.mfreq
$ timidity input.mid -Ow -o output.wav -Z sample.mfreq
```

# Credits
Cent table for quarter meantone was taken from [List of meantone intervals](https://en.wikipedia.org/w/index.php?title=List_of_meantone_intervals&oldid=1272560170) (accessed Feb 12 2026)

Cent table for one sixth meantone was taken from [Baroque Ensemble Tuning Introduction](https://casfaculty.case.edu/ross-duffin/baroque-ensemble-tuning/) (accessed Feb 12 2026)

Cent table for Werckmeister temperament was taken from [Werckmeister temperament](https://en.wikipedia.org/w/index.php?title=Werckmeister_temperament&oldid=1317500058)
