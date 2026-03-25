from pathlib import Path
import json
from types import SimpleNamespace
import hashlib
from config import DATA_DIR


class Page:
    def __init__(self, title, url, text, outlinks):
        self.title: str = title
        self.url: str = url
        self.text: str = text
        self.outlinks: list[str] = outlinks
        self.id = self.get_hash(url)
        self.filename = f"{self.id}.json"

    @classmethod
    def load(cls, filename: Path) -> 'Page':
        if not filename.exists():
            raise FileNotFoundError(f"{filename} does not exist")
        # https://stackoverflow.com/questions/6578986/how-to-convert-json-data-into-a-python-object
        with open(filename, 'r') as f:
            data = json.load(f, object_hook=lambda d: SimpleNamespace(**d))
        return cls(data.title, data.url, data.text, data.outlinks)

    @classmethod
    def by_id(cls, id: str, dir: Path = DATA_DIR) -> 'Page':
        return cls.load(dir / f"{id}.json")

    @classmethod
    def in_dir(cls, dir: Path = DATA_DIR) -> list['Page']:
        return [cls.load(file) for file in dir.glob('*.json')]

    @staticmethod
    def get_hash(url: str) -> str:
        return hashlib.sha1(url.encode()).hexdigest()
        # return url.split('/')[-1]

    def to_dict(self) -> dict[str, str | list[str]]:
        return {
            'title': self.title,
            'url': self.url,
            'text': self.text,
            'outlinks': self.outlinks
        }

    def save(self, dir: Path = DATA_DIR) -> None:
        if not dir.exists():
            dir.mkdir()
        path = dir / self.filename
        data = self.to_dict()
        with open(path, 'w') as f:
            json.dump(data, f)

    def is_saved(self, dir: Path = DATA_DIR) -> bool:
        return (dir / self.filename).exists()


if __name__ == "__main__":
    p = Page('title', 'url', 'jejda kejda', ['outlink1', 'outlink2'])
    if not (DATA_DIR / p.filename).exists():
        assert not p.is_saved()
    p.save()
    p2 = Page.load(DATA_DIR / p.filename)
    assert p.title == p2.title
    assert p.url == p2.url
    assert p.outlinks == p2.outlinks
    assert p.is_saved()
    (DATA_DIR / p.filename).unlink()
