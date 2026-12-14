import os
import shutil

OUT = os.environ.get('MAKEFUN_OUT', '/output')
os.makedirs(OUT, exist_ok=True)
for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

text = "Sorry, Mrs Bello locked herself out at 6:45, phone inside, and the locksmith will only deal with me — she told him I'm her husband."
assert 1 <= len(text) <= 140
with open(os.path.join(OUT, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
    f.write(text)
