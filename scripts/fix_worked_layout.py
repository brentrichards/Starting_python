from pathlib import Path

path = Path(__file__).resolve().parent.parent / "README.md"
text = path.read_text(encoding="utf-8")
text = text.replace(
    "└── worked_examples/ # selected runnable tutor references",
    "└── worked_examples/ # aligned Foundations and Expeditions references",
)
path.write_text(text, encoding="utf-8")
print("Updated the repository layout description.")
