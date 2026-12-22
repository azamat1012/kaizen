from pathlib import Path
from PIL import Image
from rembg import new_session, remove

dst = Path("frames-cut")
dst.mkdir(exist_ok=True)
session = new_session("isnet-general-use")
files = sorted(Path("frames").glob("frame-*.webp"))

for i, path in enumerate(files, 1):
    image = Image.open(path).convert("RGB")
    cut = remove(image, session=session, post_process_mask=True)
    cut.save(dst / path.name, "WEBP", quality=90, method=6)
    print(f"{i}/{len(files)} {path.name}")
