# custom-injections
Turn raw shellcode into ready-to-run Windows injectors. The CLI renders C++ templates for local and remote techniques, then cross-compiles them into compact EXE or DLL payloads using MinGW or MSVC.

## Setup
- Install Python 3.10+.
- Create and activate a virtual environment (`python3 -m venv .venv` followed by `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\activate` on Windows).
- Install the project dependencies: `pip install -r requirements.txt`.
- macOS: install Homebrew (`/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`), then `brew install mingw-w64`, and add `/usr/local/opt/mingw-w64/bin` to the front of your `PATH`.
- Windows: install Visual Studio Build Tools with the C++ workload (or full Visual Studio), launch the “x64 Native Tools Command Prompt for VS” so `cl.exe` and the Windows SDK are available, or install MSYS2 and run `pacman -S mingw-w64-x86_64-gcc` if you prefer MinGW.
- Linux: install the MinGW cross-compiler (`sudo apt-get install mingw-w64` on Debian/Ubuntu, `sudo dnf install mingw64-gcc` on Fedora) and ensure the `x86_64-w64-mingw32-g++` binary is on your `PATH`.

## Usage
- Convert shellcode into a Windows injector. Basic example: `python cli.py --technique classic --shellcode-file ./path/to/shellcode.bin --output injector.exe`.
- If multiple compilers are installed, select one explicitly with `--compiler x86_64-w64-mingw32-g++` (or `--compiler cl.exe` on Windows) and choose the architecture with `--arch x64` or `--arch x86`.
- MinGW builds should include the runtime statically to avoid missing `libstdc++-6.dll`; pass `--static-runtime` (enabled automatically when a MinGW compiler is detected) or ship the DLL alongside the binary.
- Save the generated C++ source with `--emit-source out.cpp` if you want to inspect or compile it manually.
- Remote techniques require a PID; you can supply one with `--remote-pid 1234` or let the tool pick with `--random-pid`.
- Build DLL payloads instead of EXE by adding `--format dll`. When doing so, choose the export style with `--dll-entry dllmain` (default) or `--dll-entry regsvr32`.
- After running the CLI, the tool prints the path to the generated binary; execute or distribute it according to your workflow.

### Example 

```bash
python3 cli.py \
  --technique classic \
  --shellcode-file shellcode/shellcode.bin \
  --arch x64 \
  --no-static-runtime \
  --output output/injector.dll --format dll --dll-entry dllmain \
  --emit-source output/code_dll.cpp
```
