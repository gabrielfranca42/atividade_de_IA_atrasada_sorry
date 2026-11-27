import os
import sys
import cv2
import numpy as np

# Caminho para a sua imagem com objetos (ex: moedas02.jpg)
caminho_imagem = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "moedas02.jpg")
sem_janela = "--no-gui" in sys.argv

# 1. Carregar a Imagem
img_original = cv2.imread(caminho_imagem)
if img_original is None:
    print(f"Erro: Não foi possível carregar a imagem em '{caminho_imagem}'")
    sys.exit(1)

img_para_desenhar = img_original.copy()

# 2. Pré-processamento
# a. Converter para Tons de Cinza
img_cinza = cv2.cvtColor(img_original, cv2.COLOR_BGR2GRAY)

# b. Aplicar Desfoque Gaussiano (kernel_size deve ser ímpar)
img_blur = cv2.GaussianBlur(img_cinza, (7, 7), 0)

# c. Limiarização com Otsu (objetos mais escuros que o fundo claro)
_, img_thresh = cv2.threshold(img_blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# 3. Encontrar Contornos externos
contornos, hierarquia = cv2.findContours(img_thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# 4. Contar Contornos
numero_de_objetos = len(contornos)
print(f"Número de objetos encontrados: {numero_de_objetos}")

# 5. Desenhar Contornos (para visualização)
cv2.drawContours(img_para_desenhar, contornos, -1, (0, 255, 0), 2)
cv2.putText(
    img_para_desenhar,
    f"Objetos: {numero_de_objetos}",
    (10, 30),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 0, 255),
    2,
)

if not sem_janela:
    cv2.imshow("1 - Cinza", img_cinza)
    cv2.imshow("2 - Desfoque", img_blur)
    cv2.imshow("3 - Limiarizada (Binaria)", img_thresh)
    cv2.imshow("4 - Contornos Desenhados", img_para_desenhar)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

