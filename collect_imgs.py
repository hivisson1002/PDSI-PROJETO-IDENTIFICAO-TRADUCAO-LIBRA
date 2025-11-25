import os

import cv2


DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

number_of_classes = 13
dataset_size = 100
start_class = 8  # Começar da classe 8 para coletar apenas D, E, F, G, H

# Dicionário com as letras/palavras correspondentes
labels_dict = {0: 'A', 1: 'B', 2: 'L', 3: 'O', 4: 'I', 5: 'C', 6: 'TCHAU', 7: 'DESCULPA', 8: 'D', 9: 'E', 10: 'F', 11: 'G', 12: 'H'}

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Erro: Não foi possível abrir a câmera.")
    print("Tente mudar o índice (de 0 para 1 ou 2).")
    exit()
for j in range(start_class, number_of_classes):
    if not os.path.exists(os.path.join(DATA_DIR, str(j))):
        os.makedirs(os.path.join(DATA_DIR, str(j)))

    print('Collecting data for class {} - Letra {}'.format(j, labels_dict[j]))

    done = False
    while True:
        ret, frame = cap.read()
        # Mostra qual letra está sendo coletada
        cv2.putText(frame, 'Letra: {}'.format(labels_dict[j]), (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 3,
                    cv2.LINE_AA)
        cv2.putText(frame, 'Ready? Press "Q" ! :)', (50, 120), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 255, 0), 3,
                    cv2.LINE_AA)
        cv2.imshow('frame', frame)
        if cv2.waitKey(25) == ord('q'):
            break

    counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()
        # Mostra a letra e o progresso durante a captura
        cv2.putText(frame, 'Letra: {}'.format(labels_dict[j]), (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 3,
                    cv2.LINE_AA)
        cv2.putText(frame, 'Progresso: {}/{}'.format(counter, dataset_size), (50, 120), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2,
                    cv2.LINE_AA)
        cv2.imshow('frame', frame)
        cv2.waitKey(25)
        cv2.imwrite(os.path.join(DATA_DIR, str(j), '{}.jpg'.format(counter)), frame)

        counter += 1

cap.release()
cv2.destroyAllWindows()
