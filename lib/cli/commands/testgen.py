"""testgen — Test generation command."""

import argparse

from output_formatter import OutputFormatter
from testgen import TestGenerator


def cmd_testgen(args: "argparse.Namespace") -> int:
    """Test sablonu uretir."""

    fmt = OutputFormatter()

    tg = TestGenerator()
    if not tg.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    if args.target == "all":
        saved = tg.generate_all(args.output)
        fmt.print_success(f"Test sablonlari: {args.output}/ ({len(saved)} file)")
        for name, size in sorted(saved.items()):
            fmt.print_info(f"  {name} ({size} chars)")
    elif args.function:
        code = tg.generate(args.function)
        if "not found" in code:
            fmt.print_error(code.strip())
            return 1
        fmt.console.print(code)
    elif args.file:
        code = tg.generate_file(args.file)
        fmt.console.print(code)
    elif args.target:
        code = tg.generate(args.target)
        if "not found" in code:
            fmt.print_error(code.strip())
            return 1
        fmt.console.print(code)
    else:
        fmt.print_error("--function, --file veya target belirtilmelidir.")
        return 1
    return 0
