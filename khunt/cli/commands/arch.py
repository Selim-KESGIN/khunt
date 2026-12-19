"""arch — Architecture analysis command."""

import argparse

from architect import ArchitectureAnalyzer
from output_formatter import OutputFormatter


def cmd_arch(args: "argparse.Namespace") -> int:
    """Architecture analysis."""

    fmt = OutputFormatter()

    aa = ArchitectureAnalyzer()
    if not aa.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    if args.action == "diagram":
        fmt.console.print(aa.diagram())
    elif args.action == "layers":
        ls = aa.layer_summary()
        for layer, count in ls["layers"].items():
            fmt.console.print(f"\n[bold]{layer}[/bold] ({count} files):")
            for f in ls["files_by_layer"].get(layer, []):
                fmt.console.print(f"  • {f}")
    elif args.action == "dot":
        path = aa.export_dot(f"{args.output}.dot")
        fmt.print_success(f"DOT: {path}  (graphviz: dot -Tpng {path} -o arch.png)")
    elif args.action == "cypher":
        path = aa.export_neo4j(f"{args.output}.cypher")
        fmt.print_success(f"Cypher: {path}")
    return 0
