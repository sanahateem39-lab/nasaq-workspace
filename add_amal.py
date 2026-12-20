import pathlib
p = pathlib.Path("src/App.vue")
t = p.read_text()
print("FOUND" if "amal-fab" in t else "NOTFOUND")
