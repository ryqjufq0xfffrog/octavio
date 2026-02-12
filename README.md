# octavio
This program generates frequency tables for MIDI players like Timidity++.

# Usage
```
$ python index.py <path/to/output> -i # for interactive generation
$ 
$ python index.py <path/to/output> -n <temperament name> -b A4 -f 440 --rotate 4
```
-b option accepts both string representation (e.g. A4, C3) and number representation (e.g. 69, 48) of a MIDI note.

Available temperaments are "equal", "quarter meantone", and "one sixth meantone". Defaults to equal temperament.
You can add other temperaments by editing `cent_chart.json`.
```
$ python index.py -h
positional arguments:
  filename           The name of the file to write the output

options:
  -h, --help         show this help message and exit
  -i, --interactive
  -n, --name NAME    The name of the temperament to use
  -b B               The note name or note number whose frequency you know
  -f, --freq FREQ    The frequency of the note given with -b
  --rotate ROTATE    Rotate tuning by...
  ```
For Timidity++, you can use the output file with option `-Z`:
```
$ python index.py sample.mfreq
$ timidity input.mid -Ow -o output.wav -Z sample.mfreq
```

# Credits
Cent table for quarter meantone was taken from [List of meantone intervals](https://en.wikipedia.org/w/index.php?title=List_of_meantone_intervals&oldid=1272560170) (accessed Feb 12 2026)

Cent table for one sixth meantone was taken from [Baroque Ensemble Tuning Introduction](https://casfaculty.case.edu/ross-duffin/baroque-ensemble-tuning/) (accessed Feb 12 2026)
