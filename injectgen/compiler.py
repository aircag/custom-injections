import subprocess
import os
import tempfile
import shutil

def compile_cpp(
    source_code,
    output_path,
    format='exe',
    compiler='g++',
    arch='x64',
    static_runtime=False
):
    """
    Compile C++ source code to an executable or DLL.
    
    Parameters:
    - source_code (str): rendered C++ code
    - output_path (str): final output path
    - format (str): 'exe' or 'dll'
    - compiler (str): 'g++' or path to cross-compiler
    - arch (str): 'x64' or 'x86'
    - static_runtime (bool): link libgcc/libstdc++ statically (helpful for MinGW builds)
    """
    # 1. Create a temporary directory
    with tempfile.TemporaryDirectory() as tmpdir:
        cpp_path = os.path.join(tmpdir, "temp.cpp")
        bin_path = os.path.join(tmpdir, "output.exe" if format == 'exe' else "output.dll")

        # 2. Write source code to file
        with open(cpp_path, "w") as f:
            f.write(source_code)

        # 3. Build compilation command
        cmd = []

        compiler_name = os.path.basename(compiler)
        if compiler == 'g++' or compiler_name.endswith('g++'):
            cmd = [
                compiler,
                cpp_path,
                '-o', bin_path,
                '-std=c++17',
                '-Wall',
                '-Os',
                '-s'
            ]
            if format == 'dll':
                cmd += ['-shared']
            if arch == 'x86':
                cmd += ['-m32']
            elif arch == 'x64':
                cmd += ['-m64']
            if format == 'exe':
                cmd += ['-mwindows']
            if static_runtime:
                cmd += [
                    '-static',
                    '-static-libgcc',
                    '-static-libstdc++',
                    '-Wl,-Bstatic',
                    '-lstdc++',
                    '-lwinpthread',
                    '-Wl,-Bdynamic'
                ]
        elif compiler_name.lower() == 'cl.exe':
            # Windows MSVC example (requires Visual Studio environment)
            cmd = [compiler, '/nologo', cpp_path, '/Fe:' + bin_path]
            if format == 'dll':
                cmd += ['/LD']
        else:
            raise RuntimeError(f"Unsupported compiler: {compiler}")

        # 4. Run compilation
        try:
            result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        except FileNotFoundError:
            raise RuntimeError(f"Compiler '{compiler}' not found in PATH")

        # 5. Check for errors
        if result.returncode != 0:
            raise RuntimeError(f"Compilation failed:\n{result.stderr}")

        # 6. Copy binary to final location
        shutil.copyfile(bin_path, output_path)
        return output_path
