import sys, subprocess, os, glob
from rapidocr_onnxruntime import RapidOCR
pdf = sys.argv[1]; out = sys.argv[2]
tmp = out + "_pages"
os.makedirs(tmp, exist_ok=True)
subprocess.run(["pdftoppm","-r","300","-png",pdf,os.path.join(tmp,"p")],check=True)
engine = RapidOCR()
with open(out,"w") as fh:
    for p in sorted(glob.glob(os.path.join(tmp,"p*.png"))):
        res,_ = engine(p)
        if res:
            fh.write(f"\n\n=== PAGE {os.path.basename(p)} ===\n")
            for line in res:
                fh.write(line[1]+"\n")
        os.remove(p)
print("done", out)
