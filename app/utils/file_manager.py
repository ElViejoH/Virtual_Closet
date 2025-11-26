from pathlib import Path


DATA_DIR = Path('app/data/clothes')




def ensure_dirs():
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def save_image_bytes(image_bytes, filename):
    ensure_dirs()
    p = DATA_DIR / filename
    with open(p, 'wb') as f:
        f.write(image_bytes)
    return str(p)