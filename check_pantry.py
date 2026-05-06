# check_pantry.py
import cv2
from ultralytics import YOLO
from automate import order_item_on_amazon  # <--- Importing your new script

# --- CONFIG --
model = YOLO("yolov8n.pt") 
reference_items = {'nutella', 'maggi', 'jam', 'oats'} 

def start_monitoring():
    # The images you uploaded
    image_files = [
        "current_shelf.jpg", 
        "current_shelf(2).jpg", 
        "current_shelf(3).jpg", 
        "current_shelf(4).jpg"
    ]
    
    print("👀 ShelfSight is running...")
    
    found_missing_item = False # Flag to stop after one order

    for img_path in image_files:
        if found_missing_item: 
            break # Stop processing other images if we already ordered something
            
        print(f"\n📂 Loading: {img_path}")
        frame = cv2.imread(img_path)
        
        if frame is None:
            print(f"   ❌ File not found: {img_path}")
            continue

        # 1. Detect
        results = model(frame, verbose=False)
        detected_items = set()
        
        for result in results:
            for box in result.boxes:
                cls_id = int(box.cls[0])
                # Use name if available, else ID
                name = model.names[cls_id] if model.names else str(cls_id)
                detected_items.add(name)

        print(f"   -> Detected: {detected_items}")

        # 2. Check Missing
        missing_items = reference_items - detected_items
        
        if missing_items:
            # Just pick the FIRST missing item to order
            item_to_order = list(missing_items)[0]
            
            print(f"🚨 MISSING DETECTED: {item_to_order}")
            print(f"🚀 Triggering Automation for: {item_to_order}")
            
            # --- CALL THE AUTOMATION SCRIPT ---
            order_item_on_amazon(item_to_order)
            
            found_missing_item = True # Set flag to stop loop
        else:
            print("✅ Shelf looks good.")

if __name__ == "__main__":
    start_monitoring()