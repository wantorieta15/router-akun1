# REVISER (tahap 2, sesi 7722c6d5-8281-469a-bba2-0fb7984e6f6e):
# Rewrite struktural dari entri builder (sesi 7e56d51a-b013-4a99-aa00-859d211eba82).
# Teks entri TIDAK DIUBAH sama sekali -- LINE di bawah ini byte-identik
# dengan versi builder (test-run sha256 entry.txt harus tetap
# d452c45046ee7b36ce93043a751b8a8ac0880dd62ca830a1882359ac4c035b1e).
# Yang berubah hanya struktur: logika tulis dipindah ke class
# RouterAlibiEntry + helper module-level, supaya alur output
# (resolve dir -> path -> tulis -> chmod 0o644) eksplisit dan teruji.
"""The Router's Alibi -- entry program.

Writes one comedic line, spoken in the voice of a WiFi router
explaining why it dropped the connection at exactly the wrong moment,
to entry.txt in the output directory.

The line is written directly with open() and chmod 0o644 so the
grader (a different uid) can read it.
"""

import os

LINE = (
    "Your job interview froze at 'tell me about yourself.' "
    "I was busy buffering. The microwave flirted with me. "
    "I chose the microwave."
)


def build_entry_text():
    """Return the exact entry line (unchanged from the builder version)."""
    return LINE


class RouterAlibiEntry:
    """Owns resolving the output path and writing entry.txt."""

    def __init__(self, out_dir=None):
        self.out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    @staticmethod
    def validate(text):
        """Guard: the entry must be one non-empty line before writing."""
        if not text or "\n" in text.strip():
            raise ValueError("entry must be a single non-empty line")
        return text

    def entry_path(self):
        os.makedirs(self.out_dir, exist_ok=True)
        return os.path.join(self.out_dir, "entry.txt")

    def write(self):
        path = self.entry_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.validate(build_entry_text()))
        os.chmod(path, 0o644)
        return path


def main():
    RouterAlibiEntry().write()


if __name__ == "__main__":
    main()
