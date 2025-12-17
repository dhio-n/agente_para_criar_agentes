from crewai.tools import BaseTool
from pathlib import Path

class FileWriterUTF8Tool(BaseTool):
    name: str = "Salvar arquivo UTF-8"
    description: str = "Salva o conteúdo em arquivo texto usando UTF-8 corretamente."

    def _run(self, content: str, filename: str = "artigo.md") -> str:
        output_dir = Path("outputs")
        output_dir.mkdir(exist_ok=True)

        path = output_dir / filename
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)

        return f"Arquivo salvo com sucesso em UTF-8: {path}"
