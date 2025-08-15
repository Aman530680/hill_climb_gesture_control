from pynput.keyboard import Key, Controller

keyboard = Controller()

def press_gas():
    """Simulates pressing the right arrow key."""
    keyboard.press(Key.right)

def release_gas():
    """Simulates releasing the right arrow key."""
    keyboard.release(Key.right)

def press_brake():
    """Simulates pressing the left arrow key."""
    keyboard.press(Key.left)

def release_brake():
    """Simulates releasing the left arrow key."""
    keyboard.release(Key.left)

def stop_all_keys():
    """Ensures no keys are being pressed."""
    keyboard.release(Key.right)
    keyboard.release(Key.left)