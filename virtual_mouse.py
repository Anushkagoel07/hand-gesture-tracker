
def update(self, points):
    if not self.enabled:
        return

    if points is None or len(points) < 21:
        self.release()
        return

    # Raw normalized coordinates
    thumb = points[4][:2]
    index = points[8][:2]

    # Cursor movement: mirror only the X coordinate
    cursor_x = 1.0 - index[0]
    cursor_y = index[1]

    # Map camera coordinates to screen coordinates
    cursor_x = np.clip((cursor_x - 0.1) / 0.8, 0, 1)
    cursor_y = np.clip((cursor_y - 0.1) / 0.8, 0, 1)

    target_x = int(cursor_x * (self.screen_width - 1))
    target_y = int(cursor_y * (self.screen_height - 1))

    # Smooth movement
    if self.previous_x is None:
        self.previous_x = target_x
        self.previous_y = target_y

    current_x = int(
        self.previous_x
        + self.smoothing * (target_x - self.previous_x)
    )

    current_y = int(
        self.previous_y
        + self.smoothing * (target_y - self.previous_y)
    )

    self.previous_x = current_x
    self.previous_y = current_y

    pyautogui.moveTo(current_x, current_y)

    # Calculate pinch using RAW coordinates
    pinch_distance = np.linalg.norm(thumb - index)

    # Normalize by palm size for different hand distances
    palm_size = np.linalg.norm(points[0][:2] - points[9][:2])

    if palm_size < 0.001:
        self.release()
        return

    pinch_ratio = pinch_distance / palm_size

    # Hysteresis prevents repeated click/release flickering
    if not self.pinch_active and pinch_ratio < 0.35:
        pyautogui.mouseDown()
        self.pinch_active = True

    elif self.pinch_active and pinch_ratio > 0.50:
        pyautogui.mouseUp()
        self.pinch_active = False
