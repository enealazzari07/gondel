#!/bin/bash
# Build cabin and both stations incl. FBX export. Usage: bash run_modern.sh [gondel] [stuetzen] [tal] [berg]
B=/d/eneal/Blender/blender-5.3.1-windows-x64/blender.exe
for s in ${@:-gondel stuetzen tal berg}; do $B -b --factory-startup -P moderne_stationen.py -- $s 2>&1 | grep -E "Error|line [0-9]+, in|WEG|^     \(|ERGEB"; done
