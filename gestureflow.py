
import numpy as np
import pyautogui

from gestures import angle


class GestureFlow:
    def __init__(self):
        self.enabled = False

        self.screen_width, self.screen_height = pyautogui.size()

        self.prev_x = None
        self.prev_y = None

        self.smoothing = 0.25

        self.pinch_active = False

        # Pinch hysteresis
        self.pinch_start = 0.32
        self.pinch_release = 0.48

        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0

    def toggle(self):
        self.enabled = not self.enabled

        self.release()

        self.prev_x = None
        self.prev_y = None

        print(
            "GestureFlow:",
            "ON" if self.enabled else "OFF"
        )

    def release(self):
        if self.pinch_active:
            pyautogui.mouseUp()
            self.pinch_active = False

    def pointing_gesture(self, p):
        """
        Index finger extended.
        Middle, ring and pinky folded.
        """

        fingers = []

        for mcp, pip, dip, tip in (
            (5, 6, 7, 8),
            (9, 10, 11, 12),
            (13, 14, 15, 16),
            (17, 18, 19, 20),
        ):
            bend = angle(p[mcp], p[pip], p[tip])

            reach = np.linalg.norm(
                p[tip] - p[0]
            ) / max(
                np.linalg.norm(p[pip] - p[0]),
                1e-6
            )

            extended = bend > 155 and reach > 1.12

            folded = bend < 120 and reach < 1.10

            fingers.append((extended, folded))

        index_extended = fingers[0][0]

        other_fingers_folded = (
            fingers[1][1]
            and fingers[2][1]
            and fingers[3][1]
        )

        return index_extended and other_fingers_folded

    def update(self, points, frame_width, frame_height):
        if not self.enabled:
            return

        if points is None:
            self.release()
            return

        p = np.asarray(points, dtype=float)

        if p.shape != (21, 3):
            self.release()
            return

        if not np.isfinite(p).all():
            self.release()
            return

        # Detect pointing gesture
        pointing = self.pointing_gesture(p)

        # Convert normalized landmarks into image pixels
        image_points = p[:, :2] * np.array(
            [frame_width, frame_height]
        )

        # Thumb-index pinch distance
        pinch_distance = np.linalg.norm(
            image_points[4] - image_points[8]
        )

        # Normalize by palm size
        palm_size = np.linalg.norm(
            image_points[9] - image_points[0]
        )

        if palm_size < 1:
            self.release()
            return

        pinch_ratio = pinch_distance / palm_size

        if self.pinch_active:
            pinch = pinch_ratio < self.pinch_release
        else:
            pinch = pinch_ratio < self.pinch_start

        # Cursor moves only during pointing or pinch
        if pointing or pinch:

            # Mirror horizontally to match webcam preview
            x = 1.0 - p[8, 0]
            y = p[8, 1]

            # Restrict cursor to usable camera region
            x = np.clip((x - 0.1) / 0.8, 0, 1)
            y = np.clip((y - 0.1) / 0.8, 0, 1)

            target_x = int(
                x * (self.screen_width - 1)
            )

            target_y = int(
                y * (self.screen_height - 1)
            )

            if self.prev_x is None:
                self.prev_x = target_x
                self.prev_y = target_y

            current_x = int(
                self.prev_x
                + self.smoothing * (
                    target_x - self.prev_x
                )
            )

            current_y = int(
                self.prev_y
                + self.smoothing * (
                    target_y - self.prev_y
                )
            )

            self.prev_x = current_x
            self.prev_y = current_y

            pyautogui.moveTo(current_x, current_y)

        # Pinch starts -> mouse down
        if pinch and not self.pinch_active:
            pyautogui.mouseDown()
            self.pinch_active = True

        # Pinch ends -> mouse up
        elif not pinch and self.pinch_active:
            pyautogui.mouseUp()
            self.pinch_active = False

        # If hand is not pointing or pinching, release
        if not pointing and not pinch:
            self.release()
