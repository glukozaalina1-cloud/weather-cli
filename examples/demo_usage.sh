#!/usr/bin/env sh
set -eu
python main.py --help
python main.py -i data/input.txt --to-fahrenheit -v
python main.py -i data/input.txt --min-mm 5
python main.py -i data/input.txt -m analyze --reference 760
python main.py -i data/input.txt --min-mm 750 --reference 760 -v
python main.py -i data/input.txt -o data/output/all.txt
