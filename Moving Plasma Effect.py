import cv2
import numpy as np
import math

h, w = 400, 400
t = 0

while True:
    frame = np.zeros((h, w, 3), dtype=np.uint8)
    for y in range(h):
        for x in range(w):
            r = int((math.sin(x / 20 + t) + math.sin(y / 25 + t)) * 127 + 128)
            g = int((math.sin(x / 25 + t) + math.cos(y / 25 + t)) * 127 + 128)
            b = int((math.cos(x / 20 + t) + math.sin(y / 25 + t)) * 127 + 128)
            r = np.clip(r, 0, 255)
            g = np.clip(g, 0, 255)
            b = np.clip(b, 0, 255)

            frame[y, x] = [b, g, r]

    cv2.imshow("Plasma", frame)
    t += 0.1
    if cv2.waitKey(1) & 0xFF == 27:  # ESC para sair
        break

cv2.destroyAllWindows()
