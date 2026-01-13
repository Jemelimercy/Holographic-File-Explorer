import cv2
import mediapipe as mp
import numpy as np
import math

# --- INITIALIZE MEDIAPIPE ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils 

# --- HELPER: HANDLE TRANSPARENCY ---
def make_transparent(img):
    if img is None: return None
    # Add Alpha channel if it doesn't have one
    if img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    
    # Removes white/light-gray backgrounds
    lower = np.array([240, 240, 240, 0])
    upper = np.array([255, 255, 255, 255])
    mask = cv2.inRange(img, lower, upper)
    img[mask > 0] = [0, 0, 0, 0]
    return img

def overlay_transparent(background, overlay, x, y):
    h, w = overlay.shape[:2]
    # Boundary check to prevent crashes
    if x < 0 or y < 0 or x + w > background.shape[1] or y + h > background.shape[0]:
        return background
    
    alpha = overlay[:, :, 3] / 255.0
    for c in range(0, 3):
        background[y:y+h, x:x+w, c] = (alpha * overlay[:, :, c] +
                                      (1 - alpha) * background[y:y+h, x:x+w, c])
    return background

class VirtualFile:
    def __init__(self, name, x, y, img):
        self.name = name
        self.x, self.y = x, y
        self.img = cv2.resize(img, (70, 70))
        self.w, self.h = 70, 70
        self.is_grabbed = False
        self.velocity = [0, 0]

    def draw(self, frame):
        overlay_transparent(frame, self.img, self.x, self.y)
        cv2.putText(frame, self.name, (self.x, self.y + self.h + 15), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)

    def update(self):
        if not self.is_grabbed:
            self.x += int(self.velocity[0])
            self.y += int(self.velocity[1])
            self.velocity[0] *= 0.85 # Friction
            self.velocity[1] *= 0.85

def main():
    # CAP_DSHOW is best for Windows 10 camera stability
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    # Load Assets (Spelling fixed: recycle.png)
    folder_raw = cv2.imread('folder.png')
    trash_raw = cv2.imread('recycle.png')
    
    folder_img = make_transparent(folder_raw)
    trash_img = make_transparent(trash_raw)
    
    if folder_img is None or trash_img is None:
        print("❌ Error: Images not found! Check folder.png and recycle.png")
        return

    trash_img = cv2.resize(trash_img, (100, 120))
    trash_pos = (520, 340) # Positioned for the bottom right
    
    # 10 File Setup
    file_names = ["Photos", "Code", "Games", "Music", "Projects", 
                  "Movies", "Notes", "Backup", "AI_Model", "Scripts"]
    files = []
    for i, name in enumerate(file_names):
        row = i // 5
        col = i % 5
        files.append(VirtualFile(name, 40 + col*110, 60 + row*120, folder_img))

    prev_pos = None
    msg_timer = 0 
    win_name = "Holographic Explorer Pro"
    cv2.namedWindow(win_name, cv2.WINDOW_NORMAL)

    print("🚀 System Starting. Press 'q' to quit.")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        
        frame = cv2.flip(frame, 1) # Mirror effect
        h, w, _ = frame.shape
        
        # --- DRAW TRASH ---
        overlay_transparent(frame, trash_img, trash_pos[0], trash_pos[1])

        # --- AI PROCESSING ---
        results = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
        if results.multi_hand_landmarks:
            for hand_lms in results.multi_hand_landmarks:
                # 1. Draw RED Landmarks (Wireframe)
                mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS,
                                     mp_draw.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2),
                                     mp_draw.DrawingSpec(color=(0, 0, 180), thickness=2))

                # 2. Get Finger Tips
                idx = hand_lms.landmark[8]
                thb = hand_lms.landmark[4]
                ix, iy = int(idx.x * w), int(idx.y * h)
                tx, ty = int(thb.x * w), int(thb.y * h)
                cx, cy = (ix + tx) // 2, (iy + ty) // 2
                
                dist = math.hypot(ix - tx, iy - ty)
                
                # Velocity for throwing
                if prev_pos:
                    vx, vy = cx - prev_pos[0], cy - prev_pos[1]
                else: vx, vy = 0, 0
                prev_pos = (cx, cy)

                # 3. Grab Logic (Pinch Distance)
                if dist < 40:
                    for f in files:
                        if (f.x < cx < f.x + f.w and f.y < cy < f.y + f.h) or f.is_grabbed:
                            f.is_grabbed = True
                            f.x, f.y = cx - f.w//2, cy - f.h//2
                            f.velocity = [vx, vy]
                            break
                else:
                    for f in files: f.is_grabbed = False

        # --- DRAW FILES ---
        for f in files[:]:
            f.update()
            f.draw(frame)
            # Trash Collision
            if math.hypot(f.x - trash_pos[0], f.y - trash_pos[1]) < 70:
                files.remove(f)
                msg_timer = 25 

        # --- NOTIFICATION ---
        if msg_timer > 0:
            cv2.putText(frame, "FILE PERMANENTLY DELETED", (w//2-180, h-50), 
                        cv2.FONT_HERSHEY_DUPLEX, 0.7, (0, 0, 255), 2)
            msg_timer -= 1

        cv2.imshow(win_name, frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()