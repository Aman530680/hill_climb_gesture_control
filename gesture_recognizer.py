import cv2
import mediapipe as mp
import time

from utils.mediapipe_utils import is_fist, is_open_hand
from utils.display_utils import draw_landmarks, display_status_text
from game_controller import press_gas, release_gas, press_brake, release_brake, stop_all_keys

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Initialize webcam
cap = cv2.VideoCapture(0)

# Variables to manage key presses
is_gas_pressed = False
is_brake_pressed = False

# Main loop
while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("Ignoring empty camera frame.")
        continue

    # Flip the image horizontally for a natural selfie-view display
    image = cv2.flip(image, 1)

    # Convert the image from BGR to RGB for MediaPipe
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Process the image and find hand landmarks
    results = hands.process(image_rgb)

    # Default status
    current_status = "Waiting for gesture..."

    # Check for hand landmarks
    if results.multi_hand_landmarks:
        # We only care about the first detected hand
        hand_landmarks = results.multi_hand_landmarks[0]
        
        # Draw the landmarks on the image
        draw_landmarks(image, results.multi_hand_landmarks)

        # Get the landmark list for easier access
        landmark_list = hand_landmarks.landmark

        # Check for gestures
        if is_fist(hand_landmarks, landmark_list):
            current_status = "Gas"
            if not is_gas_pressed:
                press_gas()
                release_brake() # Ensure brake is not pressed
                is_gas_pressed = True
                is_brake_pressed = False
        elif is_open_hand(hand_landmarks, landmark_list):
            current_status = "Brake"
            if not is_brake_pressed:
                press_brake()
                release_gas() # Ensure gas is not pressed
                is_brake_pressed = True
                is_gas_pressed = False
        else:
            # A hand is detected, but not a defined gesture
            current_status = "Hand detected, no action"
            stop_all_keys()
            is_gas_pressed = False
            is_brake_pressed = False
    else:
        # No hand detected
        stop_all_keys()
        is_gas_pressed = False
        is_brake_pressed = False

    # Display the status text on the image
    display_status_text(image, current_status)

    # Show the final image
    cv2.imshow('Hill Climb Gesture Control', image)

    # Break the loop on 'q' key press
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

# Clean up resources
cap.release()
cv2.destroyAllWindows()
stop_all_keys() # Important: Stop all key presses when the program exits