"""Chuyển file .py dạng '# %%' thành Jupyter Notebook (.ipynb).
Cách dùng: python tools/py2nb.py nguon.py dich.ipynb"""
import sys, re, nbformat as nbf
src = open(sys.argv[1], encoding="utf-8").read()
cells = []
for block in re.split(r"^# %%", src, flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    if "[markdown]" in head:
        text = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.strip("\n").splitlines())
        cells.append(nbf.v4.new_markdown_cell(text))
    else:
        cells.append(nbf.v4.new_code_cell(body.strip("\n")))
nb = nbf.v4.new_notebook(cells=cells)
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, sys.argv[2])
