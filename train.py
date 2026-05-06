from ultralytics import YOLO

# Load a pre-trained YOLOv8 model (yolov8n.pt is the smallest and fastest)
model = YOLO('yolov8n.pt')

# Train the model on your custom dataset
# The data='pantry_data.yaml' points to your configuration file
results = model.train(data='pantry_data.yaml', epochs=75, imgsz=640)

print("Training complete!")
print("Your custom model is saved in the 'runs/detect/train/weights' folder as 'best.pt'")