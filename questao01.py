import cv2
 # Carregar imagem
img = cv2.imread("image.png")
 # Exibir imagem em uma janela
cv2.imshow("Minha Imagem", img)
 # Espera até pressionar uma tecla
cv2.waitKey(0)
cv2.destroyAllWindows()