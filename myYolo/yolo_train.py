from ultralytics import YOLO

model = YOLO(r"yolo11n.pt")

if __name__ == "__main__":
    model.train(data=r"D:\Desktop\face_ai\dataset\mydata.yaml",epochs=100)