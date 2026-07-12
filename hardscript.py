import os
import sys
import re
import shutil

class HardScriptEngine:
    def __init__(self):
        self.memory = {f"0x{i:02X}": 0 for i in range(256)}
        self.terminal_out = {}
        self.current_lang = "default"

    def panic_mode(self, line_num, message):
        print(f"\n[HardScript Compilation Panic] Line {line_num}: {message}", file=sys.stderr)
        sys.exit(1)

    def compile_and_run(self, file_path):
        if not file_path.endswith('.hrds'):
            print("Extension Error: HardScript CLI only accepts *.hrds files.")
            sys.exit(1)

        if not os.path.exists(file_path):
            print(f"File Error: Source file '{file_path}' not found.")
            sys.exit(1)

        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        if not lines or lines[0].strip() != "#HARDSCRIPT FILE":
            self.panic_mode(1, "Missing Signature: File must start with '#HARDSCRIPT FILE' on Line 1.")

        if len(lines) < 2 or not lines[1].strip().startswith("[lang:"):
            self.panic_mode(2, "Syntax Error: Language descriptor missing on Line 2.")
        
        lang_match = re.match(r"\[lang:\s*([^\]]+)\]", lines[1].strip())
        if lang_match and lang_match.group(1) == "98101":
            self.current_lang = "ru"

        if len(lines) < 3 or lines[2].strip() != "":
            self.panic_mode(3, "Strict Layout Violation: Line 3 must be an absolute empty line spacing.")

        for idx, line in enumerate(lines, start=1):
            line = line.strip()
            if idx in (1, 2, 3) or not line:
                continue

            if "//" in line or "/*" in line or "*/" in line:
                self.panic_mode(idx, "Syntax Error: Comments are strictly prohibited.")

            if not line.endswith("[;]"):
                self.panic_mode(idx, "Syntax Error: Missing strict terminator '[;]' at the end of statement.")

            clean_statement = line[:-3].strip()
            
            token_pattern = r'(&.*?&)'
            segments = re.split(token_pattern, clean_statement)
            
            for segment in segments:
                if segment.startswith('&') and segment.endswith('&'):
                    inner = segment[1:-1]
                    
                    if '_' not in inner:
                        self.panic_mode(idx, f"Token Segmentation Fault in '{segment}'")
                    
                    addr, data_payload = inner.split('_', 1)
                    
                    if not addr.startswith("0x") or addr not in self.memory:
                        self.panic_mode(idx, f"Memory Access Violation: Invalid RAM address '{addr}'")
                    
                    if not data_payload.startswith('L'):
                        self.panic_mode(idx, f"Typing Syntax Error: Type descriptor 'L' must precede the value in '{segment}'")
                    
                    raw_value = data_payload[1:]
                    try:
                        ascii_code = int(raw_value)
                    except ValueError:
                        self.panic_mode(idx, f"Literal Conversion Error in '{raw_value}'")
                    
                    if ascii_code < 0 or ascii_code > 255:
                        self.panic_mode(idx, f"Byte Overflow: Value '{ascii_code}' out of bounds.")
                    
                    self.memory[addr] = ascii_code
                    # Сохраняем именно число (байт), а не символ chr()
                    self.terminal_out[addr] = ascii_code
                else:
                    if segment:
                        self.panic_mode(idx, f"Syntax Error: Unrecognized raw syntax character sequence outside token boundaries.")

        # Собираем массив байт по отсортированным адресам памяти
        raw_bytes = bytes([self.terminal_out[addr] for addr in sorted(self.terminal_out.keys())])
        
        # Декодируем байты в текст на основе выбранного в файле языка
        if self.current_lang == "ru":
            output_string = raw_bytes.decode('cp1251', errors='replace')
        else:
            output_string = raw_bytes.decode('utf-8', errors='replace')

        print(output_string)

def install_to_path():
    script_path = os.path.abspath(__file__)
    install_dir = os.path.expanduser("~/.hardscript")
    
    if not os.path.exists(install_dir):
        os.makedirs(install_dir)
        
    target_script = os.path.join(install_dir, "hardscript.py")
    shutil.copyfile(script_path, target_script)
    
    if sys.platform == "win32":
        bat_path = os.path.join(install_dir, "hardscript.bat")
        with open(bat_path, "w") as f:
            f.write(f'@echo off\npython "{target_script}" %*')
        
        path_var = os.environ.get("PATH", "")
        if install_dir not in path_var:
            os.system(f'setx PATH "{install_dir};%PATH%"')
            print(f"[HardScript Installer]: System PATH updated. Restart your terminal.")
    else:
        bin_path = os.path.join(install_dir, "hardscript")
        with open(bin_path, "w") as f:
            f.write(f'#!/bin/bash\npython3 "{target_script}" "$@"')
        os.chmod(bin_path, 0o755)
        print(f"[HardScript Installer]: Setup complete. Ensure '{install_dir}' is in your PATH.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "install":
        install_to_path()
        sys.exit(0)
        
    if len(sys.argv) < 2:
        print("HardScript CLI Usage: hardscript <filename.hrds> | hardscript install")
        sys.exit(1)
        
    target_file = sys.argv[1]
    engine = HardScriptEngine()
    engine.compile_and_run(target_file)