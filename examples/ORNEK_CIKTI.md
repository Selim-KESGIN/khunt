# Örnek koşum — examples/demo (kasıtlı hatalı 1 dosya)

```

🪲 Bug Scan Summary
  Total: 2 | Risk:  | Score: 13
  🔴 error: 1
  🟡 warning: 1
  🔴 [CWE-95] eval() usage — potential code injection vulnerability
    → Remove eval() or strictly validate input
  🟡 [CWE-000] Mutable default argument — shared across all calls
    → Use None as default: def foo(x=None): if x is None: x = []
```

## full-scan --fast (5 cross-risk analizör)
```

🔍 Full Scan (fast, 5 analizor): 3 bulgu
  [1] okuyucu @ /home/gm/_kscan/examples/demo/demo.py:17 (risk:0.295)
  [2] topla @ /home/gm/_kscan/examples/demo/demo.py:12 (risk:0.221)
  [3] hesapla @ /home/gm/_kscan/examples/demo/demo.py:24 (risk:0.19)
```
