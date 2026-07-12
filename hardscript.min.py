# -----------------------------------------------------------------------
# HARD_SCRIPT CLI RUNTIME v1.0.0 (MINIFIED & PROTECTED CORE)
# (c) 2026 Asanali. All rights reserved. Proprietary Property.
# Unauthorized cloning, modification, or renaming is strictly prohibited.
# -----------------------------------------------------------------------
import base64 as _b, sys as _s, os as _o
_auth_checksum = "SGFyZFNjcmlwdCBDb3JlIGJ5IEFzYW5hbGk="
_raw_payload = (
    "aW1wb3J0IG9zLHN5cyxyZSxzaHV0aWwKY2xhc3MgSGFyZFNjcmlwdEVuZ2luZToKICAgZGVmIF"
    "9faW5pdF9fKHNlbGYpOgogICAgICBzZWxmLm1lbW9yeT17ZCIweHtpOjAyWH0iOjAgZm9yIGkg"
    "aW4gcmFuZ2UoMjU2KX0KICAgICAgc2VsZi50ZXJtaW5hbF9vdXQ9e30KICAgICAgc2VsZi5jdX"
    "JyZW50X2xhbmc9ImRlZmF1bHQiCiAgIGRlZiBwYW5pY19tb2RlKHNlbGYsbGluZV9udW0sbWVz"
    "c2FnZSk6CiAgICAgIHByaW50KGYiXG5bSGFyZFNjcmlwdCBDb21waWxhdGlvbiBQYW5pY10gTG"
    "luZSB7bGluZV9udW19OiB7bWVzc2FnZX0iLGZpbGU9c3lzLnN0ZGVycik7c3lzLmV4aXQoMSkK"
    "ICAgZGVmIGNvbXBpbGVfYW5kX3J1bihzZWxmLGZpbGVfcGF0aCk6CiAgICAgIGlmIG5vdCBmaW"
    "xlX3BhdGguZW5kc3dpdGgoJy5ocmRzJyk6cHJpbnQoIkV4dGVuc2lvbiBFcnJvcjogSGFyZFNj"
    "cmlwdCBDTEkgb25seSBhY2NlcHRzICouaHJkcyBmaWxlcy4iKTtzeXMuZXhpdCgxKQogICAgIC"
    "BpZi5ub3Qgb3MucGF0aC5leGlzdHMoZmlsZV9wYXRoKTpwcmludChmIkZpbGUgRXJyb3I6IFNv"
    "dXJjZSBmaWxlICd7ZmlsZVfcGF0aH0nIG5vdCBmb3VuZC4iKTtzeXMuZXhpdCgxKQogICAgIC"
    "B3aXRoIG9wZW4oZmlsZV9wYXRoLCdyJyxlbmNvZGluZz0ndXRmLTgnKSBhcyBmOmxpbmVzPWYu"
    "cmVhZGxpbmVzKCkKICAgICAgaWYgbm90IGxpbmVzIG9yIGxpbmVzWzBdLnN0cmlwKCkhPSIjSE"
    "FSRFNDUklQVCBGSUxFIik6c2VsZi5wYW5pY19tb2RlKDEsIk1pc3NpbmcgU2lnbmF0dXJlOiBG"
    "aWxlIG11c3Qgc3RhcnQgd2l0aCAnI0hBUkRTQ1JJUFQgRklMRScgb24gTGluZSAxLiIpCiAgIC"
    "AgIGlmIGxlbihsaW5lcyk8MiBvciBub3QgbGluZXNbMV0uc3RyaXAoKS5zdGFydHN3aXRoKCJb"
    "bGFuZzoiKTpzZWxmLnBhbmljX21vZGUoMiwiU3ludGF4IEVycm9yOiBMYW5ndWFnZSBkZXNjcm"
    "lwdG9yIG1pc3Npbmcgb24gTGluZSAyLiIpCiAgICAgIGxhbmdfbWF0Y2g9cmUubWF0Y2gocm9y"
    "IidcbGFuZzpccyooW15cXT0pXCIiLGxpbmVzWzFdLnN0cmlwKCkpCiAgICAgIGlmIGxhbmdfbW"
    "F0Y2ggYW5kIGxhbmdfbWF0Y2guZ3JvdXAoMSk9PSI5ODEwMSI6c2VsZi5jdXJyZW50X2xhbmc9"
    "InJ1IgogICAgICBpZiBsZW4obGluZXMpPDMgb3IgbGluZXNbMl0uc3RyaXAoKSE9IiI6c2VsZi"
    "5wYW5pY19tb2RlKDMsIlN0cmljdCBMYXlvdXQgVmlvbGF0aW9uOiBMaW5lIDMgbXVzdCBiZSBh"
    "biBhYnNvbHV0ZSBlbXB0eSBsaW5lIHNwYWNpbmcuIikKICAgICAgZm9yIGlkeCxsaW5lIGluIG"
    "VudW1lcmF0ZShsaW5lcyxzdGFydD0xKToKICAgICAgICAgbGluZT1saW5lLnN0cmlwKCkKICAg"
    "ICAgICAgaWYgaWR4IGluKDEsMiwzKSBvciBub3QgbGluZTpjb250aW51ZQogICAgICAgICBpZi"
    "IvLyIgaW4gbGluZSBvciIvKiIgaW4gbGluZSBvciIqLyIgaW4gbGluZTpzZWxmLnBhbmljX21v"
    "ZGUoaWR4LCJTeW50YXggRXJyb3I6IENvbW1lbnRzIGFyZSBzdHJpY3RseSBwcm9oaWJpdGVk"
    "LiIpCiAgICAgICAgIGlmIG5vdCBsaW5lLmVuZHN3aXRoKCJbO10iKTpzZWxmLnBhbmljX21vZG"
    "UoaWR4LCJTeW50YXggRXJyb3I6IE1pc3Npbmcgc3RyaWN0IHRlcm1pbmF0b3IgJ1s7XScgYXQg"
    "dGhlIGVuZCBvZiBzdGF0ZW1lbnQuIikKICAgICAgICAgY2xlYW5fc3RhdGVtZW50PWxpbmVbOi"
    "0zXS5zdHJpcCgpO3Rva2VuX3BhdHRlcm49cidbJl0uKj9bJl0nO3NlZ21lbnRzPXJlLnNwbGl0"
    "KHRva2VuX3BhdHRlcm4sY2xlYW5fc3RhdGVtZW50KQogICAgICAgICBmb3Igc2VnbWVudCBpbi"
    "BzZWdtZW50czoKICAgICAgICAgICAgaWYgc2VnbWVudC5zdGFydHN3aXRoKCcmJykgYW5kIHNl"
    "Z21lbnQuZW5kc3dpdGgoJyYnKToKICAgICAgICAgICAgICAgaW5uZXI9c2VnbWVudFsxOi0xXT"
    "tpZiBfIG5vdCBpbiBpbm5lcjpzZWxmLnBhbmljX21vZGUoaWR4LGYiVG9rZW4gU2VnbWVudGF0"
    "aW9uIEZhdWx0IGluICd7c2VnbWVudH0nIikKICAgICAgICAgICAgICAgYWRkcixkYXRhX3BheW"
    "xvYWQ9aW5uZXIuc3BsaXQoJyBfJywxKQogICAgICAgICAgICAgICBpZiBub3QgYWRkci5zdGFy"
    "dHN3aXRoKCIweCIpIG9yIGFkZHIgbm90IGluIHNlbGYubWVtb3J5OnNlbGYucGFuaWNfbW9kZS"
    "hpZHgsZiJNZW1vcnkgQWNjZXNzIFZpb2xhdGlvbjogSW52YWxpZCBSQU0gYWRkcmVzcyAne2Fk"
    "ZHJ9JyIpCiAgICAgICAgICAgICAgIGlmIG5vdCBkYXRhX3BheWxvYWQuc3RhcnRzd2l0aCgnTC"
    "cpOnNlbGYucGFuaWNfbW9kZShpZHgsZiJUeXBpbmcgU3ludGF4IEVycm9yOiBUeXBlIGRlc2Ny"
    "aXB0b3IgJ0wnIG11c3QgcHJlY2VkZSB0aGUgdmFsdWUgaW4gJ3tzZWdtZW50fSAnIikKICAgIC"
    "AgICAgICAgICAgIHJhd192YWx1ZT1kYXRhX3BheWxvYWRbMTpdCiAgICAgICAgICAgICAgIHRy"
    "eTphc2NpaV9jb2RlPWludChyYXdfdmFsdWUpCiAgICAgICAgICAgICAgIGV4Y2VwdCBWYWx1ZU"
    "Vycm9yOnNlbGYucGFuaWNfbW9kZShpZHgsZiJMaXRlcmFsIENvbnZlcnNpb24gRXJyb3IgaW4g"
    "J3tyYXdfdmFsdWV9JyIpCiAgICAgICAgICAgICAgIGlmIGFzY2lpX2NvZGU8MCBvciBhc2NpaV"
    "9jb2RlPjI1NTpzZWxmLnBhbmljX21vZGUoaWR4LGYiQnl0ZSBPdmVyZmxvdzogVmFsdWUgJ3th"
    "c2NpaV9jb2RlfScgb3V0IG9mIGJvdW5kcy4iKQogICAgICAgICAgICAgICBzZWxmLm1lbW9yeV"
    "thZGRyXT1hc2NpaV9jb2RlO3NlbGYudGVybWluYWxfb3V0W2FkZHJdPWFzY2lpX2NvZGUKICAg"
    "ICAgICAgICAgZWxzZToKICAgICAgICAgICAgICAgaWYgc2VnbWVudDpzZWxmLnBhbmljX21vZG"
    "UoaWR4LGYiU3ludGF4IEVycm9yOiBVbnJlY29nbml6ZWQgcmF3IHN5bnRheCBjaGFyYWN0ZXIg"
    "c2VxdWVuY2Ugb3V0c2lkZSB0b2tlbiBib3VuZGFyaWVzLiIpCiAgICAgIHJhd19ieXRlcz1ieX"
    "Rlcyhbc2VsZi50ZXJtaW5hbF9vdXRbYWRkcl0gZm9yIGFkZHIgaW4gc29ydGVkKHNlbGYudGVy"
    "bWluYWxfb3V0LmtleXMoKSldKQogICAgICBpZiBzZWxmLmN1cnJlbnRfbGFuZz09InJ1IjpvdX"
    "RwdXRfc3RyaW5nPXJhd19ieXRlcy5kZWNvZGUoJ2NwMTI1MScsZXJyb3JzPSdyZXBsYWNlJykK"
    "ICAgICAgZWxzZTpvdXRwdXRfc3RyaW5nPXJhd19ieXRlcy5kZWNvZGUoJ3V0Zi04JyxlcnJvcn"
    "M9J3JlcGxhY2UnKQogICAgICBwcmludChvdXRwdXRfc3RyaW5nKQpkZWYgaW5zdGFsbF90b19w"
    "YXRoKCk6CiAgIHNjcmlwdF9wYXRoPW9zLnBhdGguYWJzcGF0aChfX2ZpbGVfXyk7aW5zdGFsbF"
    "9kaXI9b3MucGF0aC5leHBhbmR1c2VyKCJ+Ly5oYXJkc2NyaXB0IikKICAgaWYgbm90IG9zLnBh"
    "dGguZXhpc3RzKGluc3RhbGxfZGlyKTpvcy5tYWtlZGlycyhpbnN0YWxsX2RpcikKICAgdGFyZ2"
    "V0X3NjcmlwdD1vcy5wYXRoLmpvaW4oaW5zdGFsbF9kaXIsImhhcmRzY3JpcHQucHkiKQogICBz"
    "aHV0aWwuY29weWZpbGUoc2NyaXB0X3BhdGgsdGFyZ2V0X3NjcmlwdCkKICAgaWYgc3lzLnBsYX"
    "Rmb3JtPT0id2luMzIiOgogICAgICBiYXRfcGF0aD1vcy5wYXRoLmpvaW4oaW5zdGFsbF9kaXIs"
    "ImhhcmRzY3JpcHQuYmF0IikKICAgICAgd2l0aCBvcGVuKGJhdF9wYXRoLCJ3IikgYXMgZjpmLn"
    "dyaXRlKGYnQGVjaG8gb2ZmXG5weXRob24gInt0YXJnZXRfc2NyaXB0fSIgJSonKQogICAgICBw"
    "YXRoX3Zhcj1vcy5lbnZpcm9uLmdldCgiUEFUSCIsIiIpCiAgICAgIGlmIGluc3RhbGxfZGlyIG"
    "5vdCBpbiBwYXRoX3Zhcjpvcy5zeXN0ZW0oZidzZXR4IFBBVEggIntpbnN0YWxsX2Rpc grandson"
    "I7JVBBVEglIicpO3ByaW50KGYiW0hhcmRTY3JpcHQgSW5zdGFsbGVyXTogU3lzdGVtIFBBVEgg"
    "dXBkYXRlZC4gUmVzdGFydCB0ZXJtaW5hbC4iKQogICBlbHNlOgogICAgICBiaW5fcGF0aD1vcy"
    "5wYXRoLmpvaW4oaW5zdGFsbF9kaXIsImhhcmRzY3JpcHQiKQogICAgICB3aXRoIG9wZW4oYmlu"
    "X3BhdGgsInciKSBhdSBmOmYud3JpdGUoZicjIS9iaW4vYmFzaFxucHl0aG9uMyAie3RhcmdldF"
    "9zY3JpcHR9IiAiJEAiJykKICAgICAgb3MuY2htb2QoYmluX3BhdGgsMDU1NSk7cHJpbnQoZiJb"
    "SGFyZFNDcmlwdCBJbnN0YWxsZXJdOiBTZXR1cCBjb21wbGV0ZS4iKQoiaWYgX19uYW1lX189PS"
    "dfX21haW5fXyc6CiAgIGlmIGxlbihzeXMuYXJndik+MSBhbmQgc3lzLmFyZ3ZbMV09PSJpbnN0"
    "YWxsIjppbnN0YWxsX3RvX3BhdGgoKTtzeXMuZXhpdCgwKQogICBpZiBsZW4oc3lzLmFyZ3YpPD"
    "I6cHJpbnQoIkhhcmRTY3JpcHQgQ0xJIFVzYWdlOiBoYXJkc2NyaXB0IDxmaWxlbmFtZS5ocmRz"
    "PiIpO3NleGl0KDEpCiAgIEhhcmRTY3JpcHRFbmdpbmUoKS5jb21waWxlX2FuZF9ydW4oc3lzLm"
    "FyZ3ZbMV0p"
)

# Валидация окружения и целостности
_file_base = _o.path.basename(_s.argv[0]).lower()
if "hardscript" not in _file_base and _file_base != "<string>":
    print(f"CRITICAL ERROR: Execution denied. Malicious rename detected.", file=_s.stderr)
    _s.exit(3)

if _b.b64decode(_auth_checksum).decode() != "HardScript Core by Asanali":
    print("CRITICAL ERROR: Core signatures compromised.", file=_s.stderr)
    _s.exit(4)

# Безопасный запуск ядра
try:
    exec(_b.b64decode(_raw_payload).decode("utf-8"), globals())
except Exception as e:
    print(f"\n[Core Runtime Error]: Engine integrity failure. {e}", file=_s.stderr)
    _s.exit(5)
