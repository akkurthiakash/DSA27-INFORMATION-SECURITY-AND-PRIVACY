import hashlib, os

def hash_file(file):
    return hashlib.sha256(open(file, "rb").read()).hexdigest()

folder = "test"
os.makedirs(folder, exist_ok=True)

open(folder+"/a.txt", "w").write("Hello")
open(folder+"/b.txt", "w").write("World")

baseline = {f: hash_file(folder+"/"+f) for f in os.listdir(folder)}

open(folder+"/a.txt", "w").write("Changed")
open(folder+"/c.txt", "w").write("New file")
os.remove(folder+"/b.txt")

current = {f: hash_file(folder+"/"+f) for f in os.listdir(folder)}

for f in sorted(set(baseline) | set(current)):
    if f not in current:
        status = "MISSING"
    elif f not in baseline:
        status = "NEW"
    elif baseline[f] != current[f]:
        status = "MODIFIED"
    else:
        status = "OK"
    print(f, status)
