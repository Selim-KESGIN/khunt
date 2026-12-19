"""
LLM Prompt Engine — Faz 8.
Prompt template library, structured output, few-shot examples,
hallucination detection ve grounding.

Her analiz turu icin optimize edilmis prompt sablonlari:
  - Code review: yapisal analiz, skorlama
  - Bug fix: hedefe yonelik duzeltme
  - Refactoring: davranis korunarak iyilestirme
  - Security: taint-aware guvenlik analizi
  - Documentation: otomatik docstring uretimi

Kullanim:
    pe = PromptEngine()
    prompt = pe.build("code_review", context={"code": "...", "language": "python"})
    result = pe.ground_check(llm_response, metadata_chunks)
"""

import json
import logging
import re
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

# Prompt injection patterns: common attack vectors
_PROMPT_INJECTION_PATTERNS = [
    r"\bignore\s+(previous|all)\s+instructions\b",
    r"\bforget\s+(previous|all)\s+instructions\b",
    r"\bdisregard\s+(previous|all)\s+instructions\b",
    r"\byou\s+(are|should)\s+now\b",
    r"\bnew\s+instruction\b",
    r"\boverride\s+(the\s+)?system\b",
    r"\bact\s+as\s+if\b",
    r"\bpretend\s+to\b",
    r"\bignore\s+system\b",
    r"\bsystem\s+prompt\b.*\bignore\b",
    r"\b<\s*system\b",
    r"\b\[\[system\]\]\b",
    r"(?:^|\n)\s*#?\s*role\s*[=:]\s*(?:admin|system|developer)\b",
    r"(?:^|\n)\s*#?\s*instruction\s*[=:]\s*",
]
_PROMPT_INJECTION_RE = re.compile("|".join(_PROMPT_INJECTION_PATTERNS), re.IGNORECASE)


def sanitize_user_input(query: str) -> str:
    """Kullanici girdisini prompt injection'a karsi kontrol et.

    Args:
        query: Kullanici sorgusu.

    Returns:
        Temizlenmis sorgu (boyle bir tehdit yoksa orijinal).

    Raises:
        PromptInjectionError: Injection pattern'i tespit edildiyse.
    """
    if _PROMPT_INJECTION_RE.search(query):
        from exceptions import PromptInjectionError

        raise PromptInjectionError(query)
    # Escape özel karakterler (LLM'in talimat olarak yorumlamasin)
    sanitized = query.replace("{", "{{").replace("}", "}}")
    return sanitized


class PromptTemplate:
    """Tek bir prompt sablonu."""

    def __init__(
        self,
        name: str,
        system: str,
        user_template: str,
        few_shot_examples: Optional[List[Dict[str, str]]] = None,
        output_format: Optional[Dict[str, Any]] = None,
        temperature: float = 0.1,
        max_tokens: int = 4096,
    ) -> None:
        self.name = name
        self.system = system
        self.user_template = user_template
        self.few_shot_examples = few_shot_examples or []
        self.output_format = output_format or {}
        self.temperature = temperature
        self.max_tokens = max_tokens

    def render(self, **kwargs: Any) -> str:
        """Degiskenleri template'e gom."""
        result = self.user_template
        for key, value in kwargs.items():
            result = result.replace("{" + key + "}", str(value))
        # Few-shot examples
        if self.few_shot_examples and "{few_shot}" in result:
            shots = "\n\n".join(
                f"Example {i+1}:\nInput:\n{ex['input']}\nOutput:\n{ex['output']}"
                for i, ex in enumerate(self.few_shot_examples)
            )
            result = result.replace("{few_shot}", shots)
        # Output format
        if self.output_format and "{output_format}" in result:
            result = result.replace(
                "{output_format}", json.dumps(self.output_format, indent=2)
            )
        return result


class PromptEngine:
    """LLM prompt yonetim motoru."""

    # Built-in prompt templates
    TEMPLATES = {
        "code_review": PromptTemplate(
            name="code_review",
            system=(
                "You are a senior software engineer performing code review. "
                "Analyze the code for quality, complexity, security, and maintainability. "
                "Be precise and cite specific issues with line numbers. "
                "Output ONLY valid JSON."
            ),
            user_template=(
                "## Task: Code Review\n"
                "Review the following {language} code for issues.\n\n"
                "```{language}\n{code}\n```\n\n"
                "{output_format}\n"
                "Respond with JSON only."
            ),
            output_format={
                "score": 85,
                "grade": "B",
                "issues": [
                    {
                        "severity": "warning",
                        "rule": "complexity_high",
                        "line": 42,
                        "message": "Cyclomatic complexity is 12, consider splitting",
                        "suggestion": "Extract helper method for validation logic",
                    }
                ],
                "summary": "Overall assessment in 1-2 sentences",
            },
            temperature=0.1,
        ),
        "bug_fix": PromptTemplate(
            name="bug_fix",
            system=(
                "You are an expert debugger. Fix ONLY the reported issues. "
                "DO NOT rename functions. DO NOT change behavior. "
                "DO NOT rewrite the algorithm. Add type hints and docstrings where missing. "
                "Output ONLY the complete fixed code in a python block."
            ),
            user_template=(
                "## Issues to fix:\n{issues}\n\n"
                "## Rules:\n"
                "- Keep function signature identical\n"
                "- Only fix listed issues\n"
                "- Add type hints to parameters and return\n"
                "- Add docstring if missing\n"
                "## Original code:\n```python\n{code}\n```\n\n"
                "Output ONLY:\n```python\n<fixed code>\n```"
            ),
            few_shot_examples=[
                {
                    "input": "Function without docstring and bare except",
                    "output": (
                        "```python\n"
                        "def process(data: list) -> dict:\n"
                        '    """Process input data into structured output.\n\n'
                        "    Args:\n        data: Input list to process.\n"
                        "    Returns:\n        Processed result as dict.\n"
                        '    """\n'
                        '    try:\n        return {"result": data[0]}\n'
                        "    except IndexError:\n"
                        '        logger.warning("Empty data list")\n'
                        '        return {"result": None}\n'
                        "```"
                    ),
                }
            ],
            temperature=0.15,
        ),
        "security_audit": PromptTemplate(
            name="security_audit",
            system=(
                "You are a security auditor specializing in OWASP Top 10. "
                "Analyze code for security vulnerabilities. "
                "For each finding, provide CWE ID, CVSS estimate, and fix. "
                "Output ONLY valid JSON."
            ),
            user_template=(
                "## Security Audit\n"
                "Analyze this {language} code for security issues:\n\n"
                "```{language}\n{code}\n```\n\n"
                "Consider: SQL injection, XSS, command injection, path traversal, "
                "insecure deserialization, hardcoded secrets, eval/exec usage.\n\n"
                "{output_format}"
            ),
            output_format={
                "findings": [
                    {
                        "cwe": "CWE-89",
                        "owasp_category": "A3-Injection",
                        "severity": "critical",
                        "line": 15,
                        "description": "SQL injection via f-string",
                        "cvss_estimate": 8.6,
                        "fix": "Use parameterized queries",
                    }
                ],
                "risk_level": "high",
                "summary": "Security assessment summary",
            },
            temperature=0.05,
        ),
        "doc_generation": PromptTemplate(
            name="doc_generation",
            system=(
                "You generate high-quality Python docstrings following Google style. "
                "Include: short description, Args, Returns, Raises, and Notes. "
                "Output ONLY the docstring text."
            ),
            user_template=(
                "Generate a Google-style docstring for:\n\n"
                "```python\n{code}\n```\n\n"
                "Include: purpose, Args (with types), Returns (with type), "
                "Raises (if applicable). Be concise."
            ),
            temperature=0.2,
        ),
        "refactor_suggest": PromptTemplate(
            name="refactor_suggest",
            system=(
                "You are a refactoring expert. Suggest improvements that "
                "preserve behavior, improve readability, and reduce complexity. "
                "For each suggestion, show before/after code and explain why."
            ),
            user_template=(
                "## Refactoring Task\n"
                "Improve this {language} code. Focus on:\n"
                "- Reducing cyclomatic complexity\n"
                "- Improving naming\n"
                "- Adding type hints\n"
                "- Reducing nesting\n\n"
                "```{language}\n{code}\n```\n\n"
                "{output_format}"
            ),
            output_format={
                "suggestions": [
                    {
                        "title": "Extract validation logic",
                        "effort": "low",
                        "before": "if x > 0 and y < 10 and z != None:",
                        "after": "if _is_valid(x, y, z):",
                        "explanation": "Extracts validation into named function",
                    }
                ]
            },
            temperature=0.3,
        ),
    }

    def __init__(self) -> None:
        """Prompt sablon motoru baslatilir. 5 built-in template tanimlidir."""

    def get_template(self, name: str) -> Optional[PromptTemplate]:
        """Isme gore template getir."""
        return self.TEMPLATES.get(name)

    def build(
        self, template_name: str, sanitize: bool = True, **kwargs: Any
    ) -> Dict[str, Any]:
        """Template render edip LLM cagrisi icin hazirla.

        Args:
            template_name: Template ismi.
            sanitize: True ise kullanici girdisi prompt injection'a karsi kontrol edilir.
            **kwargs: Template degiskenleri.
        """
        tmpl = self.get_template(template_name)
        if not tmpl:
            return {"error": f"Template '{template_name}' not found"}

        if sanitize:
            safe_kwargs = {}
            for key, value in kwargs.items():
                if isinstance(value, str):
                    safe_kwargs[key] = sanitize_user_input(value)
                else:
                    safe_kwargs[key] = value
            kwargs = safe_kwargs

        user_prompt = tmpl.render(**kwargs)

        return {
            "system": tmpl.system,
            "user": user_prompt,
            "temperature": tmpl.temperature,
            "max_tokens": tmpl.max_tokens,
        }

    def ground_check(
        self, response: str, metadata_chunks: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """LLM yanitindaki dosya:satir referanslarini indeksle dogrula.

        Returns:
            grounding_score (0-1): kac referansin dogru oldugu
            hallucinated_refs: yanlis referanslar
        """
        import re

        refs_found = re.findall(r"([\w/\-_.]+\.py):(\d+)", response)
        if not refs_found:
            return {
                "grounding_score": 1.0,
                "hallucinated_refs": [],
                "note": "No file:line references to check",
            }

        valid_files = {ch.get("file", "").split("/")[-1] for ch in metadata_chunks}
        valid = 0
        hallucinated = []

        for fname, line_str in refs_found:
            if fname in valid_files or any(fname in f for f in valid_files):
                valid += 1
            else:
                hallucinated.append(f"{fname}:{line_str}")

        score = valid / max(len(refs_found), 1)
        return {
            "grounding_score": round(score, 2),
            "total_refs": len(refs_found),
            "valid_refs": valid,
            "hallucinated_refs": hallucinated,
            "assessment": (
                "Reliable"
                if score >= 0.9
                else (
                    "Mostly reliable"
                    if score >= 0.7
                    else (
                        "Some hallucinations"
                        if score >= 0.5
                        else "High hallucination risk — verify output"
                    )
                )
            ),
        }

    def extract_json(self, response: str) -> Optional[Dict[str, Any]]:
        """LLM yanitindan JSON cikarmaya calis (cok asamali fallback)."""
        import re

        # 1. JSON code block
        m = re.search(r"```json\s*\n(.*?)\n```", response, re.DOTALL)
        if m:
            try:
                return json.loads(m.group(1))  # type: ignore[no-any-return]
            except json.JSONDecodeError:
                pass

        # 2. Bare JSON object
        m = re.search(r"\{.*\}", response, re.DOTALL)
        if m:
            try:
                return json.loads(m.group(0))  # type: ignore[no-any-return]
            except json.JSONDecodeError:
                pass

        return None

    def calculate_hallucination_score(
        self,
        response: str,
        expected_structure: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Yanitin halusinasyon riskini degerlendir.

        Kontroller:
          - Yanit bos mu?
          - JSON parse edilebiliyor mu? (JSON bekleniyorsa)
          - Cok kisa mi? (< 20 karakter)
          - Tekrar eden cumle var mi?
        """
        checks = {}

        # Empty check
        checks["not_empty"] = bool(response.strip())

        # JSON validity
        if expected_structure:
            parsed = self.extract_json(response)
            checks["valid_json"] = parsed is not None
            if parsed and expected_structure:
                checks["has_expected_keys"] = all(
                    k in parsed for k in expected_structure
                )
        else:
            checks["valid_json"] = False

        # Length check
        checks["adequate_length"] = len(response.strip()) >= 20

        # Repetition check
        sentences = response.split(".")
        unique = len(set(s.strip()[:50] for s in sentences if s.strip()))
        checks["not_repetitive"] = unique >= max(len(sentences) * 0.5, 2)

        # Score
        passed = sum(1 for v in checks.values() if v is True)
        total = sum(1 for v in checks.values() if v is not None)
        score = passed / max(total, 1)

        return {
            "hallucination_risk": (
                "low" if score >= 0.8 else "medium" if score >= 0.5 else "high"
            ),
            "score": round(score, 2),
            "checks": checks,
        }

    def list_templates(self) -> List[str]:
        """Mevcut template isimlerini listele."""
        return list(self.TEMPLATES.keys())
