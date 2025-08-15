import math

def is_fist(hand_landmarks, landmark_list):
    """
    Checks if the hand gesture is a closed fist.
    A fist is recognized if the fingertips are close to the palm.
    """
    if not hand_landmarks:
        return False
    
    # Landmark indices for fingertips
    # Tip of Thumb: 4, Index: 8, Middle: 12, Ring: 16, Pinky: 20
    # Base of fingers (MCP joints): Index: 5, Middle: 9, Ring: 13, Pinky: 17
    
    # We'll check if the distance between the fingertip and its corresponding MCP joint
    # is below a certain threshold.
    
    fingers = [8, 12, 16, 20] # Index, Middle, Ring, Pinky tips
    bases = [5, 9, 13, 17]   # Corresponding MCP joints
    
    is_closed = True
    for finger_tip, finger_base in zip(fingers, bases):
        tip_y = landmark_list[finger_tip].y
        base_y = landmark_list[finger_base].y
        
        # A simple check: is the fingertip below its base?
        # This works for a hand viewed from above.
        if tip_y < base_y:
            is_closed = False
            break
            
    return is_closed

def is_open_hand(hand_landmarks, landmark_list):
    """
    Checks if the hand gesture is an open hand.
    An open hand is recognized if all fingertips are extended.
    """
    if not hand_landmarks:
        return False
        
    # An open hand is the opposite of a fist. We check if all fingertips are above their bases.
    
    fingers = [8, 12, 16, 20] # Index, Middle, Ring, Pinky tips
    bases = [5, 9, 13, 17]   # Corresponding MCP joints
    
    is_open = True
    for finger_tip, finger_base in zip(fingers, bases):
        tip_y = landmark_list[finger_tip].y
        base_y = landmark_list[finger_base].y
        
        # Check if the fingertip is above its base.
        if tip_y > base_y:
            is_open = False
            break
    
    return is_open