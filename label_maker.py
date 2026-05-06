import cv2
import os

# --- CONFIGURATION ---
# The list of classes is now hardcoded as requested.
CLASSES = [
    'nutella',      # Class ID 0
    'hersheys',     # Class ID 1
    'cup chicken',  # Class ID 2
    'cup veg',      # Class ID 3
    'cashews',      # Class ID 4
    'jam',          # Class ID 5
    'apricot',      # Class ID 6
    'honey',        # Class ID 7
    'dried dates',  # Class ID 8
    'walnuts',      # Class ID 9
    'rosemary'      # Class ID 10
]

# IMPORTANT: Remember to change these paths to 'val' when labeling your validation set
IMAGE_DIR = os.path.join('dataset', 'images', 'train') # Directory with images to label
LABEL_DIR = os.path.join('dataset', 'labels', 'train') # Directory to save labels


# --- SCRIPT (The rest of the script is the same) ---
os.makedirs(LABEL_DIR, exist_ok=True)
drawing = False
start_point = (-1, -1)
current_boxes = []
image_files = sorted([f for f in os.listdir(IMAGE_DIR) if f.endswith(('.jpg', '.jpeg', '.png'))])
current_file_index = 0
temp_img = None

def draw_boxes(image, boxes):
    """Draws all boxes on the image."""
    for box_info in boxes:
        cls_id, x, y, w, h = box_info
        img_h, img_w, _ = image.shape
        top_left = (int((x - w / 2) * img_w), int((y - h / 2) * img_h))
        bottom_right = (int((x + w / 2) * img_w), int((y + h / 2) * img_h))
        color = (0, 255, 0) # Green
        cv2.rectangle(image, top_left, bottom_right, color, 2)
        label = CLASSES[cls_id]
        cv2.putText(image, label, (top_left[0], top_left[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

def mouse_callback(event, x, y, flags, param):
    """Handles mouse events for drawing boxes."""
    global start_point, drawing, current_boxes, temp_img
    
    if event == cv2.EVENT_LBUTTONDOWN:
        start_point = (x, y)
        drawing = True
    
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            temp_img = img.copy()
            cv2.rectangle(temp_img, start_point, (x, y), (0, 0, 255), 2)
    
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        end_point = (x, y)
        
        print("\n" + "="*20)
        for i, class_name in enumerate(CLASSES):
            print(f"Press '{i}' for: {class_name}")
        print("="*20)
        
        key = cv2.waitKey(0) & 0xFF
        
        # This logic handles single and double-digit key presses
        key_char = chr(key)
        if key_char.isdigit():
            # This part is a bit tricky for double digits, we'll ask for them explicitly
            class_id_str = input(f"You pressed '{key_char}'. Enter the full class ID number and press Enter: ")
            try:
                class_id = int(class_id_str)
                if 0 <= class_id < len(CLASSES):
                    img_h, img_w, _ = img.shape
                
                    box_w = abs(end_point[0] - start_point[0])
                    box_h = abs(end_point[1] - start_point[1])
                    center_x = (start_point[0] + end_point[0]) / 2
                    center_y = (start_point[1] + end_point[1]) / 2
                    
                    norm_center_x = round(center_x / img_w, 6)
                    norm_center_y = round(center_y / img_h, 6)
                    norm_w = round(box_w / img_w, 6)
                    norm_h = round(box_h / img_h, 6)
                    
                    current_boxes.append([class_id, norm_center_x, norm_center_y, norm_w, norm_h])
                else:
                    print(f"Invalid class ID. Please enter a number between 0 and {len(CLASSES) - 1}.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        else:
            print("Invalid key pressed. Box not saved.")
        
        temp_img = img.copy()

cv2.namedWindow('Labeler')
cv2.setMouseCallback('Labeler', mouse_callback)

while current_file_index < len(image_files):
    filename = image_files[current_file_index]
    img_path = os.path.join(IMAGE_DIR, filename)
    label_path = os.path.join(LABEL_DIR, os.path.splitext(filename)[0] + '.txt')

    img = cv2.imread(img_path)
    if img is None:
        print(f"Error loading image: {img_path}")
        current_file_index += 1
        continue
    
    temp_img = img.copy()
    
    current_boxes = []
    if os.path.exists(label_path):
        with open(label_path, 'r') as f:
            for line in f.readlines():
                parts = line.strip().split()
                if len(parts) == 5:
                    current_boxes.append([int(parts[0])] + [float(p) for p in parts[1:]])

    while True:
        display_img = temp_img.copy()
        draw_boxes(display_img, current_boxes)
        cv2.imshow('Labeler', display_img)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('n'):
            with open(label_path, 'w') as f:
                for box in current_boxes:
                    f.write(f"{box[0]} {' '.join(map(str, box[1:]))}\n")
            print(f"Saved labels for {filename}")
            current_file_index += 1
            break
        elif key == ord('q'):
            cv2.destroyAllWindows()
            exit()
        elif key == ord('d'):
            if current_boxes:
                current_boxes.pop()
                temp_img = img.copy()
                print("Deleted last box.")

cv2.destroyAllWindows()
print("Labeling complete!")