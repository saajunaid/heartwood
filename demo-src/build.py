"""Build the single-file demo: python demo-src/build.py  ->  docs/index.html

template.html holds the whole app (HTML, CSS, JS). The build step only inlines
the rendered fallback aerial (aerial.jpg), its tree positions (trees.json)
and the pre-test survey (survey.html).
To re-render the fallback aerial: python demo-src/aerial.py demo-src/aerial.jpg demo-src/trees.json
"""
import base64, json, pathlib
here = pathlib.Path(__file__).parent
tpl = (here / "template.html").read_text()
img = base64.b64encode((here / "aerial.jpg").read_bytes()).decode()
trees = json.dumps(json.loads((here / "trees.json").read_text()))
survey = (here / "survey.html").read_text()
out = here.parent / "docs" / "index.html"
out.write_text(tpl.replace("__AERIAL__", img).replace("__TREES__", trees).replace("__SURVEY__", survey))
print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
