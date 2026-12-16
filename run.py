"""Запуск 07_submission.ipynb из командной строки."""

import asyncio
import os
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.platform == "win32" and sys.version_info < (3, 16):
        # На Windows для обмена с ядром через ZeroMQ нужен add_reader.
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    root = Path(__file__).resolve().parent
    notebook = nbformat.read(root / "07_submission.ipynb", as_version=4)
    client = NotebookClient(notebook, kernel_name="python3", timeout=None)

    def progress(cell, cell_index):
        if cell.cell_type == "code":
            print(f"Ячейка {cell_index + 1} из {len(notebook.cells)}", flush=True)

    client.on_cell_start = progress
    client.execute(cwd=str(root), env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    nbformat.write(notebook, root / "07_submission.executed.ipynb")
    print(root / "submission-top10.txt")


if __name__ == "__main__":
    main()
