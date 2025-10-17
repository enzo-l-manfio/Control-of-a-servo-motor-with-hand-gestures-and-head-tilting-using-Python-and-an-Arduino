import cv2 as cv
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from pyfirmata import Arduino, SERVO

port = 'COM6'
#Substitute with the pc port where the Arduino is connected
servo_pin = 8
#Substitute with the pin where the servo is connected to the Arduino board

board = Arduino(port)
board.digital[servo_pin].mode = SERVO

base_options = python.BaseOptions(model_asset_path=r'C:\Users\Dell\gesture_recognizer.task')
#Substitute with the path of the .task file in your computer

options = vision.GestureRecognizerOptions(base_options=base_options)
recognizer = vision.GestureRecognizer.create_from_options(options)
results = []

video = cv.VideoCapture(0)

board.digital[servo_pin].write(90)

while True:
    sucesso, imagem = video.read()
    if not sucesso:
        break
    imagem = cv.flip(imagem, 1)
    imagem_rgb = cv.cvtColor(imagem, cv.COLOR_BGR2RGB)
    mp_imagem = mp.Image(image_format=mp.ImageFormat.SRGB, data=imagem_rgb)
    recognition_result = recognizer.recognize(mp_imagem)
    if recognition_result.gestures and recognition_result.gestures[0]:
        top_gesture = recognition_result.gestures[0][0]
        print(recognition_result.gestures[0][0].category_name)
        if recognition_result.gestures[0][0].category_name == 'Thumb_Up' :
            board.digital[servo_pin].write(180)
        elif recognition_result.gestures[0][0].category_name == 'Thumb_Down' :
            board.digital[servo_pin].write(0)
        elif recognition_result.gestures[0][0].category_name == 'Closed_Fist' :
            board.digital[servo_pin].write(90)
        elif recognition_result.gestures[0][0].category_name == 'Open_Palm' :
            break
    else:
        print("No gesture detected")

    cv.imshow("Image", imagem)
    cv.waitKey(1)

video.release()
board.exit()
cv.destroyAllWindows()