B=/d/eneal/Blender/blender-5.3.1-windows-x64/blender.exe
$B -b --factory-startup -P build.py 2>&1 | grep -E "Error|line [0-9]+, in|Station .*tris|Masegn .*tris"
$B -b CrapSognGion_Station.blend -P pruefe_wege.py 2>&1 | grep -E "WEG|^  |ERGEB|Error"
