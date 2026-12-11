"""Glossary terms for notebook autolinking and the glossary appendix."""

GLOSSARY: list[dict] = [
    {
        "term": "kernel",
        "anchor": "gloss-kernel",
        "definition": (
            "The program that stays resident, schedules processes, "
            "and mediates access to memory, files, and devices."
        ),
        "aliases": ["kernels"],
    },
    {
        "term": "process",
        "anchor": "gloss-process",
        "definition": (
            "A running program: an address space, a set of open files, "
            "and at least one thread of execution, identified by a pid."
        ),
        "aliases": ["processes"],
    },
    {
        "term": "shell",
        "anchor": "gloss-shell",
        "definition": (
            "A program that reads commands, starts other programs, and "
            "connects their input and output. bash, tcsh, and zsh are shells."
        ),
        "aliases": ["shells"],
    },
    {
        "term": "pipe",
        "anchor": "gloss-pipe",
        "definition": (
            "A one-way byte stream connecting the standard output of one "
            "process to the standard input of the next. Created in the shell by |."
        ),
        "aliases": ["pipes"],
    },
    {
        "term": "filesystem",
        "anchor": "gloss-filesystem",
        "definition": (
            "The kernel's tree of named files. Directories are files that "
            "list other names. Devices and pipes appear in the same tree."
        ),
        "aliases": ["file system", "file systems"],
    },
    {
        "term": "standard input",
        "anchor": "gloss-stdin",
        "definition": (
            "The byte stream a program reads by default, file descriptor 0. "
            "The shell can attach it to the keyboard, a file, or a pipe."
        ),
        "aliases": ["stdin"],
    },
    {
        "term": "standard output",
        "anchor": "gloss-stdout",
        "definition": (
            "The byte stream a program writes by default, file descriptor 1. "
            "The shell can attach it to the terminal, a file, or a pipe."
        ),
        "aliases": ["stdout"],
    },
    {
        "term": "regular expression",
        "anchor": "gloss-regex",
        "definition": (
            "A small language that describes sets of strings. grep uses "
            "regular expressions to select lines."
        ),
        "aliases": ["regular expressions", "regex"],
    },
    {
        "term": "commit",
        "anchor": "gloss-commit",
        "definition": (
            "A snapshot in Git: a tree of files, the parent snapshots, "
            "an author, and a message. Identified by a content hash."
        ),
        "aliases": ["commits"],
    },
    {
        "term": "literate programming",
        "anchor": "gloss-literate",
        "definition": (
            "Donald Knuth's practice of writing a program and its explanation "
            "as one document, then extracting both the essay and the source."
        ),
        "aliases": [],
    },
    {
        "term": "test-driven development",
        "anchor": "gloss-tdd",
        "definition": (
            "A working habit of writing a failing automated check, then the "
            "smallest code that makes the check pass, then cleaning the code up."
        ),
        "aliases": ["TDD"],
    },
    {
        "term": "compiler",
        "anchor": "gloss-compiler",
        "definition": (
            "A program that translates source text into another form, "
            "usually machine code or an intermediate representation."
        ),
        "aliases": ["compilers"],
    },
]


def get_all_match_patterns() -> list[tuple[str, dict]]:
    """Longest terms first so aliases do not steal shorter matches."""
    pairs: list[tuple[str, dict]] = []
    for entry in GLOSSARY:
        pairs.append((entry["term"], entry))
        for alias in entry.get("aliases", []):
            pairs.append((alias, entry))
    pairs.sort(key=lambda item: len(item[0]), reverse=True)
    return pairs
