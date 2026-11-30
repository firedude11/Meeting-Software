
## Running in VS Code

1. Open the project root folder (`Meeting-Software`) in VS Code (**File > Open Folder...**).
2. Select your Python 3.10+ interpreter (**Ctrl+Shift+P** > **Python: Select Interpreter**).
3. Open the VS Code terminal (**Ctrl+`**) and run:
   ```powershell
   $env:PYTHONPATH = "."
   python -m main
   ```
   *(On macOS/Linux: `PYTHONPATH=. python3 -m main`)*
````[cite: 1, 6]
