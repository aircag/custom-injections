def read_shellcode(file_path):
    """Read raw shellcode bytes from disk."""
    try:
        with open(file_path, 'rb') as f:
            return f.read()
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Shellcode file not found: {file_path}") from exc
    except OSError as exc:
        raise OSError(f"Failed to read shellcode '{file_path}': {exc}") from exc


def bytes_to_cpp_array(data):
    """Convert bytes into a C-style unsigned char array literal."""
    hex_bytes = [f'0x{b:02X}' for b in data]
    return '{ ' + ', '.join(hex_bytes) + ' }'


def load_shellcode(file_path):
    """
    Load raw shellcode from disk and convert it to a C++ array literal string.

    Example output:
    { 0x90, 0x90, 0xCC }
    """
    data = read_shellcode(file_path)
    return bytes_to_cpp_array(data)
