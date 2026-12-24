import cv2
import numpy as np
import time
import pygame


sound_file_path = r"C:\Users\USER\Downloads\testing.wav"

pygame.mixer.init()
alarm_sound = pygame.mixer.Sound(sound_file_path)


camera = cv2.VideoCapture(0)

success, previous_frame = camera.read()

if not success:
    print("دوربین باز نشد")
    camera.release()
    pygame.mixer.quit()
    exit()


motion_history = {}


while True:

    success, current_frame = camera.read()

    if not success:
        break

    processed_frame = current_frame.copy()

    height, width, channels = previous_frame.shape

    block_size = 10
    x_count = width // block_size
    y_count = height // block_size

    current_time = time.time()


    for x in range(x_count):

        for y in range(y_count):

            difference = (
                np.mean(
                    previous_frame[
                        y * block_size:(y + 1) * block_size,
                        x * block_size:(x + 1) * block_size,
                        :
                    ],
                    axis=2
                )
                -
                np.mean(
                    current_frame[
                        y * block_size:(y + 1) * block_size,
                        x * block_size:(x + 1) * block_size,
                        :
                    ],
                    axis=2
                )
            )

            mean_difference = np.mean(np.abs(difference))

            position = (y * block_size, x * block_size)


            if mean_difference >= 65:

                if position not in motion_history:

                    print("حرکت تشخیص داده شد!")

                    alarm_sound.play()

                    motion_history[position] = current_time


    for (y, x), start_time in motion_history.items():

        if current_time - start_time < 2:

            processed_frame[
                y:y + block_size,
                x:x + block_size,
                :
            ] = [0, 0, 0]


    expired_motion = []

    for position, start_time in motion_history.items():

        if current_time - start_time >= 10:

            expired_motion.append(position)


    for position in expired_motion:

        del motion_history[position]


    cv2.imshow("Motion Detection", processed_frame)


    previous_frame = current_frame.copy()


    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


camera.release()
cv2.destroyAllWindows()
pygame.mixer.quit()