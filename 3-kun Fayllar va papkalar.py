#1 Platformaga mos yol yaratish
from pathlib import Path
# p= Path("data") /"sub" / "file.txt"
print(p)
from idlelib.pathbrowser import PathBrowser
from msilib.schema import Patch

#2
# Path("data/sub/logs/").mkdir(parents=True,exist_ok=True)

#3
f= Path("data/sub/logs/info.txt")
f.write_text("Hello\nLine2",encoding="utf-8")
print( )