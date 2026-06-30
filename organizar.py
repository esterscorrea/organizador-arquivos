from pathlib import Path

pasta_alvo = Path("/Users/estercorrea/Documents/testes_organizador")

categorias = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
}

extensao_para_categoria = {}
for categoria, extensoes in categorias.items():
    for extensao in extensoes:
        extensao_para_categoria[extensao] = categoria

for arquivo in pasta_alvo.iterdir():
    if arquivo.is_file():
        if arquivo.name == "organizar.py":
            continue
        extensao = arquivo.suffix.lower()
        categoria = extensao_para_categoria.get(extensao, "Outros")
        pasta_categoria = pasta_alvo / categoria
        pasta_categoria.mkdir(exist_ok=True)
        arquivo.rename(pasta_categoria / arquivo.name)
        print(f"Movido: {arquivo.name} -> {pasta_categoria}")