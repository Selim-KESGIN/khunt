#!/usr/bin/env python3
"""i18n: lib/ icindeki Turkce metinleri (docstring/yorum/string) Ingilizceye cevirir.

Kullanim: /home/gm/_python_venv/bin/python tmp/i18n_lib.py
Eslesme: satirin strip() hali sozlukte varsa ayni girintiyle degistirilir.
Kasitli KALANLAR: hukuk analizorunun Turkce iktibas regex'leri (Kanun/Yargitay...)
islevseldir, cevrilmez; cevrilmeyen kalan Turkce satirlar sonda raporlanir.
"""

from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "lib"

CEVIRI: dict[str, str] = {
    '"""0-100 arası uygunluk skoru hesaplar (kural-bazlı)."""':
        '"""Compute a 0-100 compliance score (rule-based)."""',
    "14 kural kontrolü (CODING-001 manuel, CODING-002-014 otomatik).":
        "14 rule checks (CODING-001 manual, CODING-002-014 automatic).",
    '"""26 analizorlu gerçek tam tarama orkestratörü."""':
        '"""Real full-scan orchestrator with 26 analyzers."""',
    "- 5 ardışık hata → circuit open (30s cooldown)":
        "- 5 consecutive failures -> circuit open (30s cooldown)",
    "- 5 ardışık hata → open (30s cooldown)":
        "- 5 consecutive failures -> open (30s cooldown)",
    '"""AAA şablonu kontrolü (TEST-003)."""':
        '"""AAA pattern check (TEST-003)."""',
    "action: İşlem türü (auth_failure, auth_success, token_blacklist, config_change, v.b.).":
        "action: operation type (auth_failure, auth_success, token_blacklist, config_change, etc.).",
    'advice = f"Hata analizi alınamadı: {e}"':
        'advice = f"Could not analyze the error: {e}"',
    "AI kodlama standartlarına uygunluğu tarar, ihlalleri ID'li raporlar.":
        "Scans compliance with AI coding standards; reports violations with IDs.",
    "# AI Standards — dosya bazlı tarama":
        "# AI Standards — per-file scan",
    '"""ai-coding-standards.md kurallarına uygunluk denetleyicisi.':
        '"""Compliance checker for ai-coding-standards.md.',
    '"""Aktif tracer\'ı döner (None ise tracing devre dışı)."""':
        '"""Return the active tracer (None when tracing is disabled)."""',
    "API Authentication — Faz 16 (Güçlendirilmiş) + Token Blacklist.":
        "API Authentication — Phase 16 (hardened) + token blacklist.",
    '"""API key doğrulama + rate limiting middleware\'i.':
        '"""API key validation + rate limiting middleware.',
    "API key tabanlı kimlik doğrulama + JWT + rate limiting + token blacklist.":
        "API-key authentication + JWT + rate limiting + token blacklist.",
    '"""API rate limit aşıldığında."""':
        '"""Raised when the API rate limit is exceeded."""',
    "# Arama Hataları": "# Search errors",
    '"""Arama sonuçlarını okunabilir metne dönüştür."""':
        '"""Convert search results into readable text."""',
    '"""Arama sorguları sırasında oluşan hatalar."""':
        '"""Errors raised during search queries."""',
    "*args: Pozisyonel argümanlar": "*args: positional arguments",
    "# *args veya **kwargs gibi önekleri temizle ve sadece gecerli degisken adlarini al":
        "# strip prefixes like *args/**kwargs and keep only valid variable names",
    '"# ARRANGE / # ACT / # ASSERT yorumlarını ekleyin.",':
        '"add # ARRANGE / # ACT / # ASSERT comments.",',
    "assign_nodes: Set[int] = set()  # id() bazlı":
        "assign_nodes: Set[int] = set()  # keyed by id()",
    "# AST'deki sadece-string-satırları topla (false positive önleme: RULES tanımları)":
        "# collect string-only lines in the AST (avoid false positives: RULES definitions)",
    "# AST ile yorum/docstring içindeki metni filtrele":
        "# filter text inside comments/docstrings via the AST",
    '"Async fonksiyon içinde senkron time.sleep() kullanıldı",':
        '"synchronous time.sleep() used inside an async function",',
    '"""Async fonksiyon içinde senkron time.sleep() tespiti (CODING-013)."""':
        '"""Detect sync time.sleep() inside async functions (CODING-013)."""',
    '"asyncio.sleep() kullanın.",': '"use asyncio.sleep().",',
    '"""Audit logger döner — kritik işlemler için ayrı format kullanır.':
        '"""Return the audit logger — uses a separate format for critical operations.',
    "Audit logger (seviye INFO, özel format).":
        "Audit logger (INFO level, custom format).",
    '"""Bare except kullanımı tespiti (CODING-012)."""':
        '"""Detect bare except usage (CODING-012)."""',
    '"""Basarisiz islem kaydet — eşiği asarsa open yap."""':
        '"""Record a failed operation — open the circuit when the threshold is crossed."""',
    "# Basit yapısal regex'ler (fonksiyon, sınıf vb. başlangıçları)":
        "# simple structural regexes (function, class and similar starts)",
    "Başarılı ise True, başarısız ise False":
        "True on success, False on failure",
    "# Başlangıçta bir kez:": "# once at startup:",
    '"Belirli bir Exception sınıfı belirtin (örn: except Exception:)",':
        '"specify a concrete Exception class (e.g. except Exception:)",',
    '"""Belirli bir hedef fonksiyon/modül için LLM\'li veya normal analizi yürütür."""':
        '"""Run LLM-assisted or plain analysis for a specific target function/module."""',
    "# Belirtilen alt komutlar (search, bugs vb.) veya doğrudan hedef isimleri default işleyiciye yönlendirilir":
        "# listed subcommands (search, bugs, etc.) or direct target names route to the default handler",
    "# Bilinen non-secret değerleri atla":
        "# skip known non-secret values",
    "- blackit_token() ile token'ı kara listeye al":
        "- blacklist the token via blackit_token()",
    "bool: Başarılı ise True.": "bool: True on success.",
    "# Boş CFG": "# empty CFG",
    "bug_scanner, owasp_scanner (bugs çıktısını tüketir), standards_checker,":
        "bug_scanner, owasp_scanner (consumes bugs output), standards_checker,",
    '"""Bug taraması."""': '"""Bug scan."""',
    '"""Cache\'den değer oku, TTL kontrolü yap."""':
        '"""Read a value from the cache with a TTL check."""',
    '"""Cache\'e değer yaz, kapasite aşımında en eskiyi at."""':
        '"""Write a value to the cache; drop the oldest on overflow."""',
    'callers: List[str] = Field(default_factory=list, description="Çağıran fonksiyonlar")':
        'callers: List[str] = Field(default_factory=list, description="Calling functions")',
    "cfg: Yapılandırma objesi": "cfg: configuration object",
    'check_node(node, "NotImplementedError", "NotImplementedError fırlatılıyor")':
        'check_node(node, "NotImplementedError", "NotImplementedError raised")',
    'class_name: str = Field(default="", description="Sınıf adı")':
        'class_name: str = Field(default="", description="Class name")',
    "code_metadata.json dosyasının yapısını Pydantic modelleri ile tanımlar.":
        "Defines the structure of code_metadata.json with Pydantic models.",
    '"""code_metadata.json\'u okuyup doğrular.':
        '"""Read and validate code_metadata.json.',
    '"""Code-RAG Pro — Araç komutlari (clones, dataflow, cfg, rules, owasp, resource, bug-scan)."""':
        '"""Code-RAG Pro — tool commands (clones, dataflow, cfg, rules, owasp, resource, bug-scan)."""',
    "Code-RAG Pro — Merkezi Konfigürasyon.": "Code-RAG Pro — central configuration.",
    "Code-RAG Pro — Merkezi Logging Yapılandırması.":
        "Code-RAG Pro — central logging configuration.",
    '"""code-review-protocol.md kurallarına uygunluk denetleyicisi."""':
        '"""Compliance checker for code-review-protocol.md."""',
    "CODING-001: Kod eksiltme        CODING-008: Fonksiyon uzunluğu":
        "CODING-001: code reduction        CODING-008: function length",
    "CODING-002: Magic number        CODING-009: Parametre sayısı":
        "CODING-002: magic number          CODING-009: parameter count",
    "CODING-004: Type hint eksik     CODING-011: Dosya uzunluğu":
        "CODING-004: missing type hint     CODING-011: file length",
    "CODING-005: Circular import     CODING-012: Çıplak except":
        "CODING-005: circular import       CODING-012: bare except",
    "CODING-007: CC aşımı            CODING-014: Docstring bölüm":
        "CODING-007: CC overflow           CODING-014: docstring sections",
    "Coding Rules Compliance Analyzer — 19. Analizör.":
        "Coding Rules Compliance Analyzer — analyzer 19.",
    '"Config\'de index_type=IVF yapın veya store.upgrade_to_ivf() çağırın."':
        '"set index_type=IVF in the config or call store.upgrade_to_ivf()."',
    '"""config.py\'deki dataclass alanlarını tarar, kullanımla karşılaştırır."""':
        '"""Scan dataclass fields in config.py and compare against usage."""',
    '"""config.py\'deki dataclass alanlarını tarar, kullanımla karşılaştırır (REVIEW-001)."""':
        '"""Scan dataclass fields in config.py and compare against usage (REVIEW-001)."""',
    '"Config sınıfını kontrol edin, doğru attribute adını kullanın.",':
        '"check the Config class and use the correct attribute name.",',
    '"""Context manager ile trace span oluşturur.':
        '"""Create a trace span as a context manager.',
    "[cyan]bugs[/cyan]                  - Bug taraması":
        "[cyan]bugs[/cyan]                  - Bug scan",
    '[cyan]exit[/cyan] / [cyan]q[/cyan]             - Çıkış""")':
        '[cyan]exit[/cyan] / [cyan]q[/cyan]             - Quit""")',
    "[cyan]help[/cyan]                  - Bu mesajı göster":
        "[cyan]help[/cyan]                  - show this message",
    "[cyan]legal[/cyan]                 - Hukuk/mevzuat taraması":
        "[cyan]legal[/cyan]                 - legal/regulatory scan",
    '"Çıklak except (bare except) tespit edildi",':
        '"bare except detected",',
    'default="function", description="Parça tipi: function, class, method, module"':
        'default="function", description="chunk type: function, class, method, module"',
    'dependencies: List[str] = Field(default_factory=list, description="Bağımlılıklar")':
        'dependencies: List[str] = Field(default_factory=list, description="Dependencies")',
    "description=\"Akıllı risk degerlendirme: rule chain + smart risk modeli. Path: func_name.\",":
        'description="Smart risk assessment: rule chain + smart risk model. Path: func_name.",',
    "description=\"LLM ile RAG tabanlı soru-cevap. Kod tabani uzerinden arama + LLM cevabi.\",":
        'description="RAG question answering with an LLM: codebase search + LLM answer.",',
    "description=\"OWASP tabanlı guvenlik taramasi: A1-A10 kategorileri.\",":
        'description="OWASP-based security scan: categories A1-A10.",',
    "description=\"Projeleri karsilastirir. Query: names (virgülle ayrilmis).\",":
        'description="Compare projects. Query: names (comma-separated).",',
    "detail: İşlem detayı.": "detail: operation details.",
    "# Detaylı çıktı": "# verbose output",
    "DEVIATION-001: Onaysız ihlal    DEVIATION-002: Eksik format":
        "DEVIATION-001: unapproved violation    DEVIATION-002: malformed",
    '"""DEVIATION yorum formatı ve onaysız ihlal kontrolü."""':
        '"""DEVIATION comment format and unapproved-violation check."""',
    '"""DEVIATION yorumlarının format geçerliliğini kontrol eder (DEVIATION-002)."""':
        '"""Validate the format of DEVIATION comments (DEVIATION-002)."""',
    "deviation: bool = False  # DEVIATION yorumu ile onaylanmış mı?":
        "deviation: bool = False  # approved via a DEVIATION comment?",
    "# DeviationChecker — code-review-protocol.md §8 İstisna Süreci":
        "# DeviationChecker — code-review-protocol.md section 8 (exception process)",
    '"Diff modu: degisen dosyalarda metadata parcası yok — tam tarama yapilacak"':
        '"diff mode: changed files have no metadata pieces — running a full scan"',
    '"[dim]  Örnek: search \'authentication\' veya ask \'bu kod ne yapıyor?\'[/dim]\\n"':
        '"[dim]  Example: search \'authentication\' or ask \'what does this code do?\'[/dim]\\n"',
    "# Dizindeki Python dosyalarını topla": "# collect Python files in the directory",
    "Dizine işleme sonucu": "Processing result for the directory",
    "Dizin istatistiklerini döndürür.": "Return index statistics.",
    "Dizin metriklerini içeren Dict": "Dict containing index metrics",
    '"""Docstring bölüm eksikliği tespiti için AST gezgini (CODING-014)."""':
        '"""AST visitor detecting missing docstring sections (CODING-014)."""',
    '"Docstring\'e eksik bölümleri ekleyin.",':
        '"add the missing sections to the docstring.",',
    '"Docstring ekleyin (Amaç, Args, Returns, Raises)."':
        '"add a docstring (Purpose, Args, Returns, Raises)."',
    '"Docstring ekleyin (Amaç, Args, Returns, Raises).",':
        '"add a docstring (Purpose, Args, Returns, Raises).",',
    "# Docstring içindeki pattern tariflerini atla":
        "# skip pattern descriptions inside docstrings",
    "Doğrulanmış CodeChunk listesi.": "List of validated CodeChunks.",
    '"domain komutları: list, scan <plugin>, enable <plugin>, disable <plugin>"':
        '"domain commands: list, scan <plugin>, enable <plugin>, disable <plugin>"',
    '"""Domain plugin yönetimi ve analizi."""':
        '"""Domain plugin management and analysis."""',
    '"""Dosya adına göre chunk\'ları grupla."""':
        '"""Group chunks by file name."""',
    "# Dosya kilitleme ile güvenli yazma": "# safe writes with file locking",
    '"""Dosya uzunluğu kontrolü (CODING-011)."""':
        '"""File length check (CODING-011)."""',
    '"""Dosyayı güvenli şekilde okur, hatada None döner."""':
        '"""Read a file safely, returning None on error."""',
    '"""Dosya yolu manipülasyonu tespit edildiğinde."""':
        '"""Raised when file-path manipulation is detected."""',
    "- elapsed_ms: İşlem süresi (ms)": "- elapsed_ms: operation duration (ms)",
    'else f"Detaylı İhlal Listesi (ilk {display_count} / {len(violations)})"':
        'else f"Detailed Violation List (first {display_count} / {len(violations)})"',
    'else "🟡 Orta" if risk >= 0.4 else "🟢 Düşük"':
        'else "🟡 Medium" if risk >= 0.4 else "🟢 Low"',
    '"""Embedder modelini bellekten kaldır."""':
        '"""Unload the embedder model from memory."""',
    "Embedding modülü — kod vektörleştirme.": "Embedding module — code vectorization.",
    'end_line: int = Field(..., ge=1, description="Bitiş satırı")':
        'end_line: int = Field(..., ge=1, description="End line")',
    "# Endpoint içinde:": "# inside the endpoint:",
    '"""EnrichedContext oluşturur."""': '"""Create an EnrichedContext."""',
    '"E-posta adresini kaldırın veya mock/test verisi kullanın.",':
        '"remove the e-mail address or use mock/test data.",',
    '"Erken return (guard clause) kullanarak girintiyi azaltın.",':
        '"reduce nesting using early returns (guard clauses).",',
    "# Escape özel karakterler (LLM'in talimat olarak yorumlamasin)":
        "# escape special characters (so the LLM does not read them as instructions)",
    'explanation="Public fonksiyonlarda docstring, kodun anlasilmasini ve IDE desteğini artirir.",':
        'explanation="Docstrings on public functions improve code understanding and IDE support.",',
    "# Exporter seçimi": "# exporter selection",
    'f"Adlandırılmış bir sabit tanımlayın (örn: MAX_RETRIES = {val})",':
        'f"define a named constant (e.g. MAX_RETRIES = {val})",',
    "Faz 2 — Cross-risk (5 analizör; en riskli top-N fonksiyon):":
        "Phase 2 — cross-risk (5 analyzers; top-N riskiest functions):",
    "Faz 3 — Hedef bazlı (hedefler Faz 2 top-N'den OTOMATİK alınır):":
        "Phase 3 — target-based (targets taken AUTOMATICALLY from Phase 2 top-N):",
    "Faz 4 — LLM katmanı (yalnızca KSCAN_LLM=1): ai_interpreter":
        "Phase 4 — LLM layer (only with KSCAN_LLM=1): ai_interpreter",
    'f"Bir önceki denemeniz testleri kirdi ve şu hata oluştu:\\n"':
        'f"Your previous attempt broke the tests with this error:\\n"',
    'f"cfg.{attr_name} — config.py\'de tanımlı değil",':
        'f"cfg.{attr_name} — not defined in config.py",',
    'f"Detaylı İhlal Listesi (toplam {len(violations)})"':
        'f"Detailed Violation List (total {len(violations)})"',
    'f"  [dim]Mahkeme referansları:[/dim] {result.get(\'court_references\', 0)}"':
        'f"  [dim]Court references:[/dim] {result.get(\'court_references\', 0)}"',
    'f"  [dim]Mevzuat atıfları:[/dim] {result.get(\'mevzuat_atif\', 0)}"':
        'f"  [dim]Regulatory citations:[/dim] {result.get(\'mevzuat_atif\', 0)}"',
    'f"  [dim]PII sorunları:[/dim] {result.get(\'pii_issues\', 0)} "':
        'f"  [dim]PII issues:[/dim] {result.get(\'pii_issues\', 0)} "',
    'f"Dosya uzunluğu limit aşımı: {line_count} satır (Max: 500)",':
        'f"file length limit exceeded: {line_count} lines (max: 500)",',
    'f"FAISS: {ntotal} vektor > {self._IVF_AUTO_THRESHOLD} eşiği, "':
        'f"FAISS: {ntotal} vectors > threshold {self._IVF_AUTO_THRESHOLD}, "',
    'f"Fonksiyon uzunluğu limit aşımı: {length} satır (Max: 50)",':
        'f"function length limit exceeded: {length} lines (max: 50)",',
    'f"Geri kalan tüm değişken isimlerini, metot çağrılarını ve çalışan mantığı AYNEN KORUYUN!"':
        'f"KEEP all remaining variable names, method calls and working logic EXACTLY as they are!"',
    'f"Index {self.store.count} vektor aştı, IVF önerilir. "':
        'f"index of {self.store.count} vectors exceeds the limit; IVF recommended. "',
    '"""Flat index\'i IVF\'ye dönüştür (rebuild gerekir).':
        '"""Convert the flat index to IVF (requires a rebuild).',
    'f"({len(findings) - 30} bulgu daha... --json ile hepsini görün)"':
        'f"({len(findings) - 30} more findings... use --json to see all)"',
    'f\'\'\'{mod}.py\' için test dosyası bulunamadı: tests/test_{mod}.py\',':
        'f\'\'\'no test file for {mod}.py: tests/test_{mod}.py\',',
    'fmt.console.print("[dim]Güle güle![/dim]")':
        'fmt.console.print("[dim]Goodbye![/dim]")',
    'fmt.console.print(f"  [green]✅ {tool_name} tamamlandı[/green]")':
        'fmt.console.print(f"  [green]✅ {tool_name} completed[/green]")',
    'fmt.console.print(f"  [red]❌ {error_count} mypy hatası[/red]")':
        'fmt.console.print(f"  [red]❌ {error_count} mypy errors[/red]")',
    'fmt.console.print(f"  [red]❌ {len(issues)} flake8 hatası[/red]")':
        'fmt.console.print(f"  [red]❌ {len(issues)} flake8 errors[/red]")',
    'fmt.console.print("      [green]✓ DEVIATION onaylı[/green]")':
        'fmt.console.print("      [green]✓ DEVIATION approved[/green]")',
    'fmt.console.print("[green]✅ Tüm kontroller başarılı[/green]")':
        'fmt.console.print("[green]✅ All checks passed[/green]")',
    'fmt.console.print("\\n[bold cyan]🔍 Domain Analiz Sonuçları[/bold cyan]")':
        'fmt.console.print("\\n[bold cyan]🔍 Domain Analysis Results[/bold cyan]")',
    'fmt.console.print("\\n[bold]━━ Lint Sonuçları ━━[/bold]")':
        'fmt.console.print("\\n[bold]━━ Lint Results ━━[/bold]")',
    'fmt.console.print("\\n[bold]🔧 Otomatik düzeltme (black + isort)[/bold]")':
        'fmt.console.print("\\n[bold]🔧 Auto-fix (black + isort)[/bold]")',
    'fmt.console.print("\\n[dim]Güle güle![/dim]")':
        'fmt.console.print("\\n[dim]Goodbye![/dim]")',
    'fmt.print_error(f"Analiz hatası: {e}")':
        'fmt.print_error(f"analysis error: {e}")',
    'fmt.print_error(f"Bilinmeyen komut: {cmd}. \'help\' yazın.")':
        'fmt.print_error(f"unknown command: {cmd}. type \'help\'.")',
    'fmt.print_error(f"Bug taraması hatası: {e}")':
        'fmt.print_error(f"bug scan error: {e}")',
    'fmt.print_error(f"Dizin bulunamadı: {args.dir}")':
        'fmt.print_error(f"directory not found: {args.dir}")',
    'fmt.print_error(f"Domain hatası: {e}")':
        'fmt.print_error(f"domain error: {e}")',
    'fmt.print_error(f"Dosya bulunamadı: {args.file}")':
        'fmt.print_error(f"file not found: {args.file}")',
    'fmt.print_error(f"Dosya/dizin bulunamadı: {args.scan}")':
        'fmt.print_error(f"file/directory not found: {args.scan}")',
    'fmt.print_error(f"Güvenlik: Dizin ev dizininiz disinda olamaz: {target_path}")':
        'fmt.print_error(f"security: directory must stay inside your home: {target_path}")',
    'fmt.print_error(f"Kaynak dizin bulunamadı: {source_dir}")':
        'fmt.print_error(f"source directory not found: {source_dir}")',
    'fmt.print_error(f"Legal hatası: {e}")':
        'fmt.print_error(f"legal error: {e}")',
    'fmt.print_error(f"Metadata okunamadı: {e}")':
        'fmt.print_error(f"could not read metadata: {e}")',
    'fmt.print_error(f"Modül yüklenemedi: {e}")':
        'fmt.print_error(f"could not load module: {e}")',
    'fmt.print_error("Fonksiyon adı gerekli: review <fonksiyon>")':
        'fmt.print_error("function name required: review <function>")',
    'fmt.print_error(f"Plugin bulunamadı: {args.plugin}")':
        'fmt.print_error(f"plugin not found: {args.plugin}")',
    'fmt.print_error(f"Predict hatası: {e}")':
        'fmt.print_error(f"predict error: {e}")',
    'fmt.print_error(f"RAGEngine başlatılamadı: {e}")':
        'fmt.print_error(f"could not start RAGEngine: {e}")',
    'fmt.print_error(f"Rapor oluşturulamadı: {e}")':
        'fmt.print_error(f"could not create report: {e}")',
    'fmt.print_error(f"Review hatası: {e}")':
        'fmt.print_error(f"review error: {e}")',
    'fmt.print_error(f"Stats hatası: {e}")':
        'fmt.print_error(f"stats error: {e}")',
    'fmt.print_error(f"Yedekleme sırasında hata oluştu: {e}")':
        'fmt.print_error(f"error during backup: {e}")',
    'fmt.print_error("Güvenlik: Sorgu reddedildi (prompt injection tespit edildi)")':
        'fmt.print_error("security: query rejected (prompt injection detected)")',
    'fmt.print_error("Metadata bulunamadı.")':
        'fmt.print_error("metadata not found.")',
    'fmt.print_error("Metadata bulunamadı. Önce indexleyin.")':
        'fmt.print_error("metadata not found — index first.")',
    'fmt.print_error("Plugin adı gerekli: domain disable <plugin>")':
        'fmt.print_error("plugin name required: domain disable <plugin>")',
    'fmt.print_error("Plugin adı gerekli: domain enable <plugin>")':
        'fmt.print_error("plugin name required: domain enable <plugin>")',
    'fmt.print_error("Plugin adı gerekli: domain scan <plugin>")':
        'fmt.print_error("plugin name required: domain scan <plugin>")',
    'fmt.print_info(f"🔍 Hukuk/Mevzuat taraması: {target_desc}")':
        'fmt.print_info(f"🔍 legal/regulatory scan: {target_desc}")',
    'fmt.print_info(f"📊 Rapor üretiliyor: type={args.type}, format={args.format}")':
        'fmt.print_info(f"📊 generating report: type={args.type}, format={args.format}")',
    'fmt.print_info(f"Yedekleme yapılıyor: {source_dir} -> {backup_file_path}")':
        'fmt.print_info(f"backing up: {source_dir} -> {backup_file_path}")',
    'fmt.print_info("Hiç plugin bulunamadı.")':
        'fmt.print_info("no plugins found.")',
    'fmt.print_info("Kaydetmek için --output bayrağını kullanın.")':
        'fmt.print_info("use the --output flag to save.")',
    'fmt.print_info("Plugin bulunamadı.")': 'fmt.print_info("plugin not found.")',
    'fmt.print_info("Risk verisi bulunamadı.")': 'fmt.print_info("no risk data found.")',
    'fmt.print_success("✅ Bug bulunamadı.")': 'fmt.print_success("✅ no bugs found.")',
    'fmt.print_success(f"✅ {count} plugin keşfedildi.")':
        'fmt.print_success(f"✅ discovered {count} plugins.")',
    'fmt.print_success(f"✅ Plugin devre dışı bırakıldı: {args.plugin}")':
        'fmt.print_success(f"✅ plugin disabled: {args.plugin}")',
    'fmt.print_success(f"✅ Plugin etkinleştirildi: {args.plugin}")':
        'fmt.print_success(f"✅ plugin enabled: {args.plugin}")',
    'fmt.print_success(f"✅ Rapor oluşturuldu (geçici: {tmp.name})")':
        'fmt.print_success(f"✅ report created (temporary: {tmp.name})")',
    'fmt.print_success(f"✅ {sub_arg} devre dışı.")':
        'fmt.print_success(f"✅ {sub_arg} disabled.")',
    'fmt.print_success(f"✅ {sub_arg} etkinleştirildi.")':
        'fmt.print_success(f"✅ {sub_arg} enabled.")',
    'fmt.print_success(f"Yedekleme başarıyla tamamlandı: {backup_file_path}")':
        'fmt.print_success(f"backup completed successfully: {backup_file_path}")',
    'fmt.print_success("✅ Hiç hukuk/mevzuat bulgusu bulunamadı.")':
        'fmt.print_success("✅ no legal/regulatory findings.")',
    'fmt.print_success("✅ Legal bulgu bulunamadı.")':
        'fmt.print_success("✅ no legal findings.")',
    'fmt.print_warning("Flake8 bulunamadı, atlanıyor.")':
        'fmt.print_warning("flake8 not found, skipping.")',
    'fmt.print_warning(f"Plugin devre dışı, etkinleştiriliyor: {args.plugin}")':
        'fmt.print_warning(f"plugin is disabled, enabling it: {args.plugin}")',
    'fmt.print_warning(f"Plugin keşfi sırasında hata (önemsiz): {e}")':
        'fmt.print_warning(f"error during plugin discovery (harmless): {e}")',
    'fmt.print_warning(f"{tool_name} bulunamadı, atlanıyor.")':
        'fmt.print_warning(f"{tool_name} not found, skipping.")',
    'fmt.print_warning("Mypy bulunamadı, atlanıyor.")':
        'fmt.print_warning("mypy not found, skipping.")',
    'f"Nesting depth limit aşımı: {max_depth} (Max: 3)",':
        'f"nesting depth limit exceeded: {max_depth} (max: 3)",',
    'f"\'{node.name}()\' docstring bölüm eksik: {\', \'.join(missing_sections)}",':
        'f\'docstring sections missing in \'{node.name}()\': \', \'.join(missing_sections)\',',
    '"""Fonksiyon adına göre chunk\'ları grupla."""':
        '"""Group chunks by function name."""',
    '"Fonksiyonu daha küçük yardımcı fonksiyonlara bölün.",':
        '"split the function into smaller helper functions.",',
    '"""Fonksiyonun satır sayısı."""': '"""Line count of the function."""',
    '"""Fonksiyon uzunluğu kontrolü (CODING-008)."""':
        '"""Function length check (CODING-008)."""',
    'f"OpenTelemetry tracing başlatıldı: service={service_name}, sampling={sampling_rate}"':
        'f"OpenTelemetry tracing started: service={service_name}, sampling={sampling_rate}"',
    'f"Parametre sayısı limit aşımı: {args_count} (Max: 5)",':
        'f"parameter count limit exceeded: {args_count} (max: 5)",',
    'f"Public async fonksiyon \'{node.name}()\' docstring içermiyor"':
        'f"public async function \'{node.name}()\' has no docstring"',
    'f"Public fonksiyon \'{node.name}()\' docstring içermiyor"':
        'f"public function \'{node.name}()\' has no docstring"',
    'f"Public sınıf \'{node.name}\' docstring içermiyor"':
        'f"public class \'{node.name}\' has no docstring"',
    'f"Sadece ve sadece yukarıdaki hataya sebep olan kısmı analiz edip orayı düzeltin. "':
        'f"analyze and fix ONLY the part that caused the error above. "',
    'f"({self._consecutive_failures} ardışık hata)"':
        'f"({self._consecutive_failures} consecutive failures)"',
    'f"{sev_counts.get(\'warning\', 0)} uyarı, "':
        'f"{sev_counts.get(\'warning\', 0)} warnings, "',
    'f"TALİMAT: Lütfen tüm kodu baştan yazmaya veya algoritmayı değiştirmeye çalışmayın. "':
        'f"INSTRUCTION: do NOT rewrite the whole code or change the algorithm. "',
    'f"Test fonksiyonu \'{node.name}()\' \'test_\' ile başlamıyor"':
        'f"test function \'{node.name()}\' does not start with \'test_\'"',
    'f"Test \'{node.name}()\' AAA pattern yorumları eksik: "':
        'f"AAA pattern comments missing in test \'{node.name()}\': "',
    'function_name: str = Field(default="", description="Fonksiyon adı")':
        'function_name: str = Field(default="", description="Function name")',
    '"""Geçmiş bug kayıtlarını JSON\'dan yükle."""':
        '"""Load past bug records from JSON."""',
    '"""Gerçek tam tarama (26 analizor).': '"""Real full scan (26 analyzers).',
    '"""Gerçek tam tarama (full-scan B): 26 analizorun tamamı tek komutta.':
        '"""Real full scan (full-scan B): all 26 analyzers in one command.',
    '"""Gerekli yapılandırma eksik olduğunda."""':
        '"""Raised when required configuration is missing."""',
    "# Gereksiz/büyük dosyaları ve dizinleri filtrele":
        "# filter out unnecessary/large files and directories",
    "GPU'da BGE-M3 ~3 GB VRAM kapliyor — birden fazla örnek = OOM.":
        "BGE-M3 on the GPU holds ~3 GB of VRAM — more than one instance = OOM.",
    "# Güvenlik Hataları": "# Security errors",
    '"""Güvenlik kuralları denetleyicisi (PII, injection, hardcoded secret)."""':
        '"""Security rule checker (PII, injection, hardcoded secrets)."""',
    "# Hata mesajında stack trace sızıntısını engelle":
        "# prevent stack-trace leaks in error messages",
    "# Herhangi bir modülde:": "# in any module:",
    "Her hata tipi spesifik bir sorunu temsil eder. Geniş except blokları yerine":
        "Each error type represents a specific problem. Instead of broad except blocks",
    "Her modül kendi logger'ını `logging.getLogger(__name__)` ile alır,":
        "Each module gets its own logger via `logging.getLogger(__name__)`,",
    "# Her rule_id için skor: 100'den başlar, ihlal başına düşer":
        "# score per rule_id: starts at 100, drops per violation",
    '"""Hibrit kod araması: BM25 + vektör + cache + enrichment."""':
        '"""Hybrid code search: BM25 + vector + cache + enrichment."""',
    "# HTML'i tarayıcıda açmak için geçici dosya":
        "# temporary file to open the HTML in a browser",
    '"""Hukuk/mevzuat analizörü (KVKK/GDPR/PII)."""':
        '"""Legal/regulatory analyzer (KVKK/GDPR/PII)."""',
    "# Indexleme Hataları": "# Indexing errors",
    '"""Index oluşturma veya yükleme sırasında oluşan hatalar."""':
        '"""Errors raised while building or loading the index."""',
    '"""In-memory blacklist\'te suren dolmus token\'ları temizle."""':
        '"""Purge expired tokens from the in-memory blacklist."""',
    "# IVF auto-switch: vektor sayisi eşiği aşındıysa uyar":
        "# IVF auto-switch: warn when the vector count crosses the threshold",
    "_IVF_AUTO_THRESHOLD = 10_000  # Flat'ten IVF'ye otomatik gecis eşiği":
        "_IVF_AUTO_THRESHOLD = 10_000  # automatic flat->IVF switch threshold",
    '"IVF\'ye geçiş önerilir"': '"switching to IVF is recommended"',
    '"""İhlalleri kural ID\'sine göre gruplar."""':
        '"""Group violations by rule ID."""',
    '"""İhlalleri önem seviyesine göre gruplar."""':
        '"""Group violations by severity."""',
    '"""İhlalleri rule_id\'ye göre gruplar, özet döner."""':
        '"""Group violations by rule_id and return a summary."""',
    "# # ile başlayan satırları da atla (shebang hariç)":
        "# also skip lines starting with # (except the shebang)",
    "incremental: Mevcut dizini güncellemek için True":
        "incremental: True to update the existing index",
    '"İsmi test_ ile başlatın: test_<fonk>_<durum>_<beklenti>",':
        '"name it with the test_ prefix: test_<func>_<case>_<expectation>",',
    "# JSON çıktı": "# JSON output",
    '"""JSON formatında tam rapor döner."""':
        '"""Return the full report as JSON."""',
    '"""JWT token\'ı kara listeye al (logout).':
        '"""Blacklist a JWT token (logout).',
    "# Kategori bazlı özet": "# per-category summary",
    '"Kayıtlı domain plugin bulunamadı. *_analyzer.py dosyaları keşfediliyor..."':
        '"no registered domain plugins; discovering *_analyzer.py files..."',
    '"""Kaynak kodu AST\'ye parse eder, hatada None döner."""':
        '"""Parse source code into an AST, returning None on error."""',
    "Kaynakları temizler ve kapatır.": "Clean up and close resources.",
    '"""Kimlik doğrulama hataları."""': '"""Authentication errors."""',
    '"""Kod derinliği (nesting depth) tespiti (CODING-010)."""':
        '"""Detect code nesting depth (CODING-010)."""',
    "Kod dizinini oluşturur veya günceller.": "Build or update the code index.",
    "Kod Indexleme Modülü v2.": "Code indexing module v2.",
    '"""Kod indeksini yükle, BM25\'i oluştur veya geri yükle.':
        '"""Load the code index; build or restore BM25.',
    '"""Kodlama standartlari uygunluk kontrolu (19. analizör)."""':
        '"""Coding-standards compliance check (analyzer 19)."""',
    '"""Kod metadata JSON dosyasını yükle."""': '"""Load the code metadata JSON."""',
    '"""Kod metni boş mu?"""': '"""Is the code text empty?"""',
    '"""Kod parçacığından CFG oluşturur."""': '"""Build a CFG from a code snippet."""',
    "Kod parçacıklarını arar.": "Search code snippets.",
    '"""Kod parçalama (chunking) sırasında oluşan hatalar."""':
        '"""Errors raised during code chunking."""',
    "# -- komut -> modul fonksiyon haritası --":
        "# -- command -> module function map --",
    '"""Kritik işlemi audit log\'a yazar.':
        '"""Write a critical operation to the audit log.',
    '"Kullanıcı girdisini güvenli şekilde işleyin.",':
        '"process user input safely.",',
    "kullanılmalıdır.": "should be used instead.",
    "Kullanım:": "Usage:",
    '**kwargs: Kelime argümanlari': "**kwargs: keyword arguments",
    '"""LLM bağlantısı veya yanıt hatası."""':
        '"""LLM connection or response error."""',
    '"""LLM\'e bağlantı kurulamadığında."""': '"""Raised when the LLM is unreachable."""',
    "# LLM Hataları": "# LLM errors",
    '"""LLM prompt injection tespit edildiğinde."""':
        '"""Raised when LLM prompt injection is detected."""',
    "LLM veya formatlanmış sonuç içeren string":
        "string containing the LLM output or the formatted result",
    "log_dir: Log dizini (dosya oluşturulacaksa).":
        "log_dir: log directory (when a file is created).",
    "log_file: Log dosyası yolu (None ise sadece stdout).":
        "log_file: log file path (stdout only when None).",
    '"""Logger döner; root henüz yapılandırılmadıysa varsayılan yapılandırma uygular.':
        '"""Return a logger; apply default configuration if the root logger is not set up.',
    'logger.info("Console exporter başlatıldı (endpoint belirtilmedi)")':
        'logger.info("console exporter started (no endpoint given)")',
    'logger.info(f"OTLP exporter başlatıldı: {endpoint}")':
        'logger.info(f"OTLP exporter started: {endpoint}")',
    'logger.warning("ConsoleSpanExporter bulunamadı")':
        'logger.warning("ConsoleSpanExporter not found")',
    "- logout() endpoint'i ile session sonlandırma":
        "- end sessions via the logout() endpoint",
    '"""Magic number tespiti için AST gezgini (CODING-002)."""':
        '"""AST visitor detecting magic numbers (CODING-002)."""',
    "# Markdown terminalde göster": "# render Markdown in the terminal",
    'message=f"Onaysız ihlal: {v.rule_id} — {v.message}",':
        'message=f"unapproved violation: {v.rule_id} — {v.message}",',
    '"Metadata bulunamadı. Önce indexleyin veya --scan/--code kullanın."':
        '"metadata not found — index first or use --scan/--code."',
    "# Metadata'dan tüm kodu tara": "# scan all code from metadata",
    "method: Arama yöntemi": "method: search method",
    "method: Arama yöntemi (hybrid, vector, bm25)":
        "method: search method (hybrid, vector, bm25)",
    "- method_used: Kullanılan arama yöntemi": "- method_used: search method used",
    "Mevcut dizini yükler.": "Load the existing index.",
    "# Mevcut handler'ları temizle (tekrar yapılandırma için)":
        "# clear existing handlers (for reconfiguration)",
    "- Mevzuat atiflari (Kanun, Yönetmelik, Tebliğ...)":
        "- regulatory citations (laws, regulations, communiqués...)",
    '"""Missing docstring tespiti için AST gezgini (CODING-003)."""':
        '"""AST visitor detecting missing docstrings (CODING-003)."""',
    '"""Missing type hints tespiti için AST gezgini (CODING-004)."""':
        '"""AST visitor detecting missing type hints (CODING-004)."""',
    '"""Module mapping kontrolü (TEST-004)."""':
        '"""Module mapping check (TEST-004)."""',
    '"Modülü daha küçük alt modüllere bölün.",':
        '"split the module into smaller submodules.",',
    'name="Eksik DEVIATION formatı"': 'name="malformed DEVIATION format"',
    "name: Logger ismi (None ise __name__ kullanılır).":
        "name: logger name (falls back to __name__ when None).",
    'name="Onaysız kural ihlali"': 'name="unapproved rule violation"',
    'node, f"Public async fonksiyon \'{node.name}()\' docstring içermiyor"':
        'node, f"public async function \'{node.name()}\' has no docstring"',
    'node, f"Public fonksiyon \'{node.name}()\' docstring içermiyor"':
        'node, f"public function \'{node.name()}\' has no docstring"',
    'node, f"Public sınıf \'{node.name}\' docstring içermiyor"':
        'node, f"public class \'{node.name}\' has no docstring"',
    'node, "NotImplementedError", "NotImplementedError fırlatılıyor"':
        'node, "NotImplementedError", "NotImplementedError raised"',
    "Okapi BM25 formulü:": "Okapi BM25 formula:",
    '"""Onaysız ihlal kontrolü (DEVIATION-001)."""':
        '"""Unapproved-violation check (DEVIATION-001)."""',
    '"""Onaysız ihlal kontrolü: otomatik ihlal var ama DEVIATION yok mu? (DEVIATION-001)."""':
        '"""Unapproved-violation check: automatic violation exists but no DEVIATION? (DEVIATION-001)."""',
    '"opentelemetry-exporter-otlp kurulu değil: "':
        '"opentelemetry-exporter-otlp is not installed: "',
    '"OpenTelemetry kurulu değil: pip install opentelemetry-api opentelemetry-sdk"':
        '"OpenTelemetry is not installed: pip install opentelemetry-api opentelemetry-sdk"',
    "# OpenTelemetry tracing başlat": "# start OpenTelemetry tracing",
    '"""OpenTelemetry tracing başlatır.': '"""Start OpenTelemetry tracing.',
    '"Ortam değişkeni (env) veya secrets manager kullanın.",':
        '"use environment variables or a secrets manager.",',
    '"""OWASP güvenlik taraması."""': '"""OWASP security scan."""',
    "# Önce tüm atama düğümlerini topla (hızlı parent lookup için)":
        "# first collect all assignment nodes (for fast parent lookup)",
    '"""Öneriyi doğrular ve sonuç ekran çıktılarını basar."""':
        '"""Validate a suggestion and print the result-screen output."""',
    '"""Özet rapor döner."""': '"""Return a summary report."""',
    '"Parametreleri bir dataclass veya dict altında birleştirin.",':
        '"merge the parameters into a dataclass or a dict.",',
    '"""Parametre sayısı kontrolü (CODING-009)."""':
        '"""Parameter count check (CODING-009)."""',
    "Parametre uyumu (farklı girdi sozlesmeleri nasil birlestirilir):":
        "Parameter compatibility (how different input contracts are merged):",
    '"Parametre ve dönüş tipi açıklamaları ekleyin.",':
        '"add parameter and return type annotations.",',
    "path: Dizine eklenecek kod dosyalarının yolu":
        "path: path of the code files to add to the index",
    "path: Metadata dosyasının yolu.": "path: path of the metadata file.",
    "# Per-endpoint limit var mı?": "# any per-endpoint limit?",
    '"""Placeholder kod tespiti için AST gezgini (CODING-006)."""':
        '"""AST visitor detecting placeholder code (CODING-006)."""',
    '"Placeholder kodu gerçek implementasyonla değiştirin.",':
        '"replace the placeholder code with a real implementation.",',
    '"Planlanan işi tamamlayın veya issue oluşturun.",':
        '"finish the planned work or open an issue.",',
    'print(f"🔍 Iyileştirilecek {len(funcs_to_improve)} adet fonksiyon belirlendi.")':
        'print(f"🔍 identified {len(funcs_to_improve)} functions to improve.")',
    'print(f"⚠️ SQLite\'a yazılırken hata oluştu: {e}")':
        'print(f"⚠️ error writing to SQLite: {e}")',
    'print("🧪 Testler koşturuluyor...")': 'print("🧪 running tests...")',
    "# Production mode: hata mesajlarinda stack trace sızıntısını engelle":
        "# production mode: prevent stack-trace leaks in error messages",
    '"""Profesyonel çok formatlı rapor üret (HTML/Markdown)."""':
        '"""Produce a professional multi-format report (HTML/Markdown)."""',
    "# Projede config attribute kullanımlarını tara":
        "# scan the project for config attribute usages",
    '"""Projedeki tüm DEVIATION yorumlarını toplar.':
        '"""Collect all DEVIATION comments in the project.',
    '"""Proje dizinini sıkıştırıp zaman damgası ile yedekler."""':
        '"""Archive the project directory with a timestamped backup."""',
    '"""Proje genelinde circular import kontrolü yapar."""':
        '"""Check the whole project for circular imports."""',
    '"""Proje genelinde circular import kontrolü yapar (CODING-005)."""':
        '"""Check the whole project for circular imports (CODING-005)."""',
    '"""Pydantic v2 validation hata formatı."""':
        '"""Pydantic v2 validation error format."""',
}


def main() -> int:
    """Sozlugu satir bazinda (strip + ayni girinti) lib/*.py dosyalarina uygula."""
    degisen = 0
    kalan = 0
    for dosya in LIB.rglob("*.py"):
        if "__pycache__" in str(dosya):
            continue
        satirlar = dosya.read_text(encoding="utf-8").splitlines(keepends=True)
        eski = list(satirlar)
        for i, satir in enumerate(satirlar):
            son = satir.rstrip("\n")
            girinti = len(son) - len(son.lstrip())
            anahtar = son.strip()
            if anahtar in CEVIRI:
                satirlar[i] = " " * girinti + CEVIRI[anahtar] + "\n"
        if satirlar != eski:
            dosya.write_text("".join(satirlar), encoding="utf-8")
            degisen += 1
    print(f"dosya degisti: {degisen}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
