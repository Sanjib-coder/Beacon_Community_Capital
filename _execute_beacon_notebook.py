from pathlib import Path  # Import the path type used to locate project files.
import os  # Import operating-system helpers for the notebook environment.


project_dir = Path(__file__).parent  # Resolve the directory containing this runner.
os.environ["MPLCONFIGDIR"] = str(project_dir / ".matplotlib")  # Keep Matplotlib settings inside the project.

import nbformat  # Read and write the notebook in standard Jupyter format.
from nbclient import NotebookClient  # Execute notebook cells with a Jupyter kernel.
from nbconvert import HTMLExporter  # Convert the executed notebook to HTML.

import jupyter_core.paths as jupyter_paths  # Access Jupyter's path restrictions.
import jupyter_client.connect as jupyter_connect  # Access Jupyter connection-file restrictions.


# The managed Windows workspace rejects Jupyter's optional ACL rewrite on temporary
# connection files. The files are already created inside this writable project folder.
jupyter_paths.win32_restrict_file_to_user = lambda filename: None  # Disable the incompatible optional ACL rewrite.
jupyter_connect.win32_restrict_file_to_user = lambda filename: None  # Apply the same workaround to connections.

notebook_path = project_dir / "beacon_loan_sorter.ipynb"  # Select the source notebook.
html_path = project_dir / "beacon_loan_sorter.html"  # Select the HTML export destination.

with notebook_path.open("r", encoding="utf-8") as notebook_file:  # Open the notebook for reading.
    notebook = nbformat.read(notebook_file, as_version=4)  # Parse it as notebook format version 4.

client = NotebookClient(  # Create an executor for the notebook.
    notebook,  # Provide the notebook object to execute.
    timeout=120,  # Allow each cell up to two minutes.
    kernel_name="python3",  # Use the project's Python kernel.
    resources={"metadata": {"path": str(project_dir)}},  # Run with the project as the working directory.
)
client.execute()  # Execute all notebook cells and capture their outputs.

with notebook_path.open("w", encoding="utf-8") as notebook_file:  # Reopen the notebook for updated outputs.
    nbformat.write(notebook, notebook_file)  # Save execution counts and outputs in place.

exporter = HTMLExporter()  # Create the HTML conversion tool.
html, _ = exporter.from_notebook_node(notebook)  # Render the executed notebook as HTML.
html_path.write_text(html, encoding="utf-8")  # Write the rendered report.
print(f"Executed {notebook_path.name} and exported {html_path.name}")  # Confirm completion to the caller.
