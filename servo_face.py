import cv2 as cv
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from pyfirmata import Arduino, SERVO, util

port = 'COM6'
#Substitute with the pc port where the Arduino is connected
servo_pin = 8
#Substitute with the pin where the servo is connected to the Arduino board

board = Arduino(port)
board.digital[servo_pin].mode = SERVO
posição = 90
direção = 0
def rotacionar_servo(direção, posição):
    if direção > 0 and posição < 180:
        posição+=2
    elif direção < 0 and posição > 0 :
        posição -= 2
    board.digital[servo_pin].write(posição)
    return posição

board.digital[servo_pin].write(posição)

base_options = python.BaseOptions(model_asset_path=r'C:\Users\Dell\blaze_face_short_range (1).tflite')
#Substitute with the path of the .task file in your computer

options = vision.FaceDetectorOptions(base_options=base_options)
detector = vision.FaceDetector.create_from_options(options)

video = cv.VideoCapture(0)
mp_drawing = mp.solutions.drawing_utils

pontos_rosto = []
for _ in range(6):
    coordenadas = {'x': 0, 'y': 0}
    pontos_rosto.append(coordenadas)

while True:
    sucesso, frame = video.read()
    if not sucesso:
        break
    frame = cv.flip(frame, 1)
    h, w, _ = frame.shape
    frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    mp_frame = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
    detection_result = detector.detect(mp_frame)
    if detection_result :
        for id, coord in enumerate(detection_result.detections[0].keypoints) :
            x = coord.x * w
            y = coord.y * h
            pontos_rosto[id]['x'] = x
            pontos_rosto[id]['y'] = y
        if pontos_rosto[0]['x']<pontos_rosto[4]['x'] :
            print("ANTIHORARIO")
            direção = 1
        elif pontos_rosto[1]['x']>pontos_rosto[5]['x'] :
            print("HORARIO")
            direção = -1
        else :
            direção = 0
        posição = rotacionar_servo(direção, posição)
        print(posição)
    cv.imshow("video", frame)
    cv.waitKey(1)
video.release()
cv.destroyAllWindows()
board.exit()