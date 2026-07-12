# ⚡ HardScript

An esoteric, low-level interpreted programming language designed for those who despise high-level abstractions. Forget `print("Hello World")` — welcome to the brutal reality of manually packing raw ASCII bytes into simulated 256-byte RAM slots via strict tokenized statements.

HardScript compiles and executes your code based on explicit memory locations, utilizing a deterministic runtime environment written entirely in Python.

## 🚀 Features

* **Explicit RAM Allocation:** Direct injection of ASCII values into fixed HEX addresses (`0x00` - `0xFF`).
* **Zero-Overhead Memory Output:** The final terminal output is strictly derived from sorting populated RAM addresses.
* **Strict Layout Validation:** Requires exact signature matching and file structure (down to absolute empty lines).
* **No Comments Allowed:** Real developers read raw code. Comments trigger an automatic `Compilation Panic`.
* **Multi-language Encoding Support:** Built-in byte-stream decoding matching your structural descriptors.
* **Global CLI Installer:** Installs right into your system `PATH` instantly.

---

## 🛠️ Language Specification

Every valid HardScript file must respect a highly rigid layout rulebook:

1.  **Line 1:** Must contain the exact file signature: `#HARDSCRIPT FILE`
2.  **Line 2:** Language descriptor tag, e.g., `[lang:/]` for standard/English or `[lang:98101]` for custom encodings.
3.  **Line 3:** A strictly required, absolute empty line.
4.  **Statements:** Every instruction block must follow the token structure `&<Address>_L<ASCII_Value>&` and terminate strictly with `[;]`.

---

## 📝 Code Examples

### Standard "Hello World!" (`index.hrds`)

```HardScript
#HARDSCRIPT FILE
[lang:/]

&0x01_L72&[;]
&0x02_L101&[;]
&0x03_L108&[;]
&0x04_L108&[;]
&0x05_L111&[;]
&0x06_L32&[;]
&0x07_L87&[;]
&0x08_L111&[;]
&0x09_L114&[;]
&0x0A_L108&[;]
&0x0B_L100&[;]
&0x0C_L33&[;]
```