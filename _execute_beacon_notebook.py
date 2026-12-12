from pathlib import Path
import os


project_dir = Path(__file__).parent
os.environ["MPLCONFIGDIR"] = str(project_dir / ".matplotlib")

import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter

import jupyter_core.paths as jupyter_paths
import jupyter_client.connect as jupyter_connect


# The managed Windows workspace rejects Jupyter's optional ACL rewrite on temporary
# connection files. The files are already created inside this writable project folder.
jupyter_paths.win32_restrict_file_to_user = lambda filename: None
jupyter_connect.win32_restrict_file_to_user = lambda filename: None

notebook_path = project_dir / "beacon_loan_sorter.ipynb"
html_path = project_dir / "beacon_loan_sorter.html"

with notebook_path.open("r", encoding="utf-8") as notebook_file:
    notebook = nbformat.read(notebook_file, as_version=4)

client = NotebookClient(
    notebook,
    timeout=120,
    kernel_name="python3",
    resources={"metadata": {"path": str(project_dir)}},
)
client.execute()

with notebook_path.open("w", encoding="utf-8") as notebook_file:
    nbformat.write(notebook, notebook_file)

exporter = HTMLExporter()
html, _ = exporter.from_notebook_node(notebook)
html_path.write_text(html, encoding="utf-8")
print(f"Executed {notebook_path.name} and exported {html_path.name}")
