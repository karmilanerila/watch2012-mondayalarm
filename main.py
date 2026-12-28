import os
LINE = "I didn't oversleep — my 6:58 alarm rang, judged Monday unsafe, and put me back to sleep for my own protection."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(LINE)
print(LINE)
