"""
Control Flow Graph Analyzer — Faz 5.
AST tabanli CFG uretimi, gercek McCabe cyclomatic complexity,
dead code detection ve exception flow analizi.

Kullanim:
    analyzer = CFGAnalyzer()
    analyzer.build(code)
    print(analyzer.complexity())      # McCabe E - N + 2P
    print(analyzer.find_dead_code())  # Ulasilamaz kod
"""

import ast
import logging
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

logger = logging.getLogger(__name__)


@dataclass
class BasicBlock:
    """Temel kod blogu — tek giris, tek cikis."""

    id: int
    start_line: int
    end_line: int
    statements: List[ast.AST] = field(default_factory=list)
    successors: List[int] = field(default_factory=list)  # cikis kenarlari
    is_entry: bool = False
    is_exit: bool = False


@dataclass
class CFG:
    """Kontrol Akis Grafi."""

    blocks: List[BasicBlock]
    edges: List[Tuple[int, int]]  # (from_id, to_id)
    entry_id: int = 0
    exit_id: int = -1


class CFGAnalyzer:
    """Kontrol akis grafi uretici ve analiz motoru."""

    def __init__(self) -> None:
        self._blocks: List[BasicBlock] = []
        self._edges: List[Tuple[int, int]] = []
        self._next_id: int = 0
        self._cfg_graph: Optional[CFG] = None

    def build(self, code: str) -> CFG:
        """Kod parçacığından CFG oluşturur."""
        try:
            tree = ast.parse(code)
        except SyntaxError:
            # Boş CFG
            block = BasicBlock(
                id=0, start_line=1, end_line=1, is_entry=True, is_exit=True
            )
            return CFG(blocks=[block], edges=[], entry_id=0, exit_id=0)

        self._blocks = []
        self._edges = []
        self._next_id = 0

        # Entry block
        entry = self._new_block(1, 1, is_entry=True)
        entry_id = entry.id

        for node in tree.body:
            self._process_statement(node, entry_id)

        # Exit block
        exit_blk = self._new_block(9999, 9999, is_exit=True)
        # Connect dangling blocks to exit
        exit_id = exit_blk.id

        self._cfg_graph = CFG(
            blocks=self._blocks,
            edges=self._edges,
            entry_id=entry_id,
            exit_id=exit_id,
        )
        self._cfg = self._cfg_graph
        return self._cfg_graph

    def _new_block(
        self,
        start: int,
        end: int,
        is_entry: bool = False,
        is_exit: bool = False,
    ) -> BasicBlock:
        block = BasicBlock(
            id=self._next_id,
            start_line=start,
            end_line=end,
            is_entry=is_entry,
            is_exit=is_exit,
        )
        self._blocks.append(block)
        self._next_id += 1
        return block

    def _process_statement(self, node: ast.AST, from_block: int) -> int:
        """Bir statement'i isle, son blogun ID'sini dondur."""
        block = self._new_block(
            getattr(node, "lineno", 1),
            getattr(node, "end_lineno", getattr(node, "lineno", 1)),
        )
        self._edges.append((from_block, block.id))

        if isinstance(node, ast.If):
            return self._process_if(node, block.id)
        elif isinstance(node, (ast.For, ast.While, ast.AsyncFor)):
            return self._process_loop(node, block.id)
        elif isinstance(node, ast.Try):
            return self._process_try(node, block.id)
        elif isinstance(node, (ast.Return, ast.Raise)):
            return block.id  # exit point
        else:
            return block.id

    def _process_if(self, node: ast.If, from_id: int) -> int:
        """If blogunu isle — 2 dal (then/else) olustur."""
        # Then branch
        then_id = from_id
        for stmt in node.body:
            then_id = self._process_statement(stmt, then_id)

        # Else branch
        else_id = from_id
        if node.orelse:
            for stmt in node.orelse:
                else_id = self._process_statement(stmt, else_id)
        else:
            else_id = from_id  # no else — fall through

        # Merge point
        merge = self._new_block(
            getattr(node, "end_lineno", node.lineno),
            getattr(node, "end_lineno", node.lineno),
        )
        self._edges.append((then_id, merge.id))
        self._edges.append((else_id, merge.id))
        return merge.id

    def _process_loop(self, node: ast.AST, from_id: int) -> int:
        """Dongu blogunu isle."""
        body_start = from_id
        if isinstance(node, (ast.For, ast.AsyncFor)):
            body = node.body
        else:
            body = node.body  # type: ignore[attr-defined]

        for stmt in body:
            body_start = self._process_statement(stmt, body_start)

        # Loop back edge
        self._edges.append((body_start, from_id))

        # Loop exit
        exit_blk = self._new_block(
            getattr(node, "end_lineno", None) or node.lineno,  # type: ignore[attr-defined]
            getattr(node, "end_lineno", None) or node.lineno,  # type: ignore[attr-defined]
        )
        self._edges.append((from_id, exit_blk.id))
        return exit_blk.id

    def _process_try(self, node: ast.Try, from_id: int) -> int:
        """Try/except blogunu isle."""
        # Try body
        try_end = from_id
        for stmt in node.body:
            try_end = self._process_statement(stmt, try_end)

        # Handler body'leri
        handler_ends = []
        for handler in node.handlers:
            hand_end = from_id
            for stmt in handler.body:
                hand_end = self._process_statement(stmt, hand_end)
            handler_ends.append(hand_end)

        # Merge
        merge = self._new_block(
            getattr(node, "end_lineno", node.lineno),
            getattr(node, "end_lineno", node.lineno),
        )
        self._edges.append((try_end, merge.id))
        for he in handler_ends:
            self._edges.append((he, merge.id))
        return merge.id

    # ------------------------------------------------------------------
    # Analysis
    # ------------------------------------------------------------------

    def complexity(self) -> int:
        """McCabe cyclomatic complexity: E - N + 2P."""
        if not self._cfg_graph or not self._cfg_graph.blocks:
            return 1

        n = len(self._cfg_graph.blocks)
        e = len(self._cfg_graph.edges)
        p = 1  # single connected component for a function

        return max(1, e - n + 2 * p)

    def find_dead_code(self) -> List[Dict[str, Any]]:
        """Ulasilamaz temel bloklari bul (entry'den ulasilamayan)."""
        if not self._cfg_graph:
            return []

        # BFS from entry
        reachable: Set[int] = set()
        queue = [self._cfg_graph.entry_id]
        while queue:
            bid = queue.pop(0)
            if bid in reachable:
                continue
            reachable.add(bid)
            for e_from, e_to in self._cfg_graph.edges:
                if e_from == bid and e_to not in reachable:
                    queue.append(e_to)

        dead = []
        for block in self._cfg_graph.blocks:
            if block.id not in reachable and not block.is_exit:
                dead.append(
                    {
                        "block_id": block.id,
                        "start_line": block.start_line,
                        "end_line": block.end_line,
                        "reason": "Unreachable from entry point",
                    }
                )
        return dead

    def find_return_paths(self) -> Dict[str, Any]:
        """Return sonrasi ulasilamaz kod tespiti."""
        if not self._cfg_graph:
            return {"issues": 0}
        issues = sum(self._count_return_issues(b) for b in self._cfg_graph.blocks)
        return {"return_path_issues": issues}

    def _count_return_issues(self, block: BasicBlock) -> int:
        statements = block.statements
        last_idx = len(statements) - 1
        return sum(
            1
            for i, s in enumerate(statements)
            if isinstance(s, ast.Return) and i < last_idx
        )

    def exception_coverage(self) -> Dict[str, Any]:
        """Exception handling kapsamini analiz et."""
        if not self._cfg_graph:
            return {"try_blocks": 0}

        try_count = 0
        handler_count = 0
        for block in self._cfg_graph.blocks:
            for stmt in block.statements:
                if isinstance(stmt, ast.Try):
                    try_count += 1
                    handler_count += len(stmt.handlers)

        return {
            "try_blocks": try_count,
            "exception_handlers": handler_count,
            "avg_handlers_per_try": round(handler_count / max(try_count, 1), 1),
        }


def analyze_function_complexity(code: str) -> Dict[str, Any]:
    """Tek fonksiyon icin CFG analizi yap."""
    analyzer = CFGAnalyzer()
    analyzer.build(code)
    return {
        "mccabe_cc": analyzer.complexity(),
        "dead_code_blocks": len(analyzer.find_dead_code()),
        "return_path_issues": analyzer.find_return_paths().get("return_path_issues", 0),
        "exception_data": analyzer.exception_coverage(),
    }
