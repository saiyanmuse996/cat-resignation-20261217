"""Notice served at dawn, effective before the food bowl is even filled."""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Resignation:
    text: str = "I resign effective immediately: the 6 a.m. yowling was unpaid overtime, the litter box was never in my contract, and the dog got promoted."

    def validate(self) -> None:
        assert len(self.text) <= 200
        assert len(self.text.split()) <= 25

    def file_it(self) -> None:
        self.validate()
        try:
            Path("/output").mkdir(parents=True, exist_ok=True)
            Path("/output/entry.txt").write_text(self.text + "\n", encoding="utf-8")
        except OSError:
            Path("output").mkdir(exist_ok=True)
            Path("output/entry.txt").write_text(self.text + "\n", encoding="utf-8")


if __name__ == "__main__":
    note = Resignation()
    note.file_it()
    print(note.text)
