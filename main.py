#!/usr/bin/env python3
import os,shutil
from pathlib import Path
def main():
 out=Path(os.environ.get("ENTRY_OUT_DIR","/output")); out.mkdir(parents=True,exist_ok=True)
 shutil.copy(Path(__file__).with_name("entry.png"),out/"entry.png"); print("entry.png"); return 0
if __name__=="__main__": raise SystemExit(main())
