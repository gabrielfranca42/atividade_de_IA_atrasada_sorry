# Desafio 1: Contador de Objetos (Visão Computacional)

Atividade de contagem de objetos usando OpenCV (`cv2.threshold` com Otsu + `cv2.findContours`).

## Instalação

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Como executar

```bash
python contador_objetos.py
```

Para testar sem abrir janelas gráficas:

```bash
python contador_objetos.py --no-gui
```

Você também pode passar o caminho de outra imagem:

```bash
python contador_objetos.py caminho/para/sua_imagem.jpg
```

