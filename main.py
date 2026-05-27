import cv2
import numpy as np
import os
from paddleocr import PaddleOCR
from korcen import korcen

print("PaddleOCR을 초기화합니다. 처음 실행 시 모델 파일을 다운로드할 수 있습니다...")
ocr = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
    lang='korean'
)
print("PaddleOCR 초기화 완료.")

def blur_area(image, box, kernel_size=51):
    points = np.array(box).astype(int)
    x_min, y_min = np.min(points, axis=0)
    x_max, y_max = np.max(points, axis=0)
    
    x_min = max(0, x_min)
    y_min = max(0, y_min)
    x_max = min(image.shape[1], x_max)
    y_max = min(image.shape[0], y_max)
    
    roi = image[y_min:y_max, x_min:x_max]
    
    if roi.size == 0:
        return image
        
    if kernel_size % 2 == 0:
        kernel_size += 1
        
    blurred_roi = cv2.GaussianBlur(roi, (kernel_size, kernel_size), 0)
    
    image[y_min:y_max, x_min:x_max] = blurred_roi
    
    return image

def censor_swear_words_in_image(image_path, output_path, blur_level=51):
    if not os.path.exists(image_path):
        print(f"오류: 이미지 파일 '{image_path}'를 찾을 수 없습니다.")
        return

    img = cv2.imread(image_path)
    if img is None:
        print(f"오류: 이미지 파일 '{image_path}'를 읽을 수 없습니다.")
        return
        
    print(f"이미지 '{image_path}'에서 텍스트를 인식합니다...")
    
    result = ocr.predict(image_path)
    
    if not result or not result[0]:
        print("이미지에서 텍스트를 찾지 못했습니다.")
        cv2.imwrite(output_path, img)
        print(f"텍스트가 없어 원본 이미지를 '{output_path}'에 저장했습니다.")
        return

    print("텍스트 인식 완료. 욕설을 확인하고 흐림 처리를 시작합니다.")
    
    result_data = result[0]
    
    boxes = result_data['rec_polys']
    texts = result_data['rec_texts']
    scores = result_data['rec_scores']

    for box, text, score in zip(boxes, texts, scores):
        if korcen.check(text):
            print(f"욕설 감지: '{text}' (신뢰도: {score:.2f}) -> 흐림 처리")
            img = blur_area(img, box, kernel_size=blur_level)
        else:
            print(f"일반 텍스트: '{text}' (신뢰도: {score:.2f})")

    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    cv2.imwrite(output_path, img)
    print(f"\n흐림 처리가 완료된 이미지를 '{output_path}'에 저장했습니다.")

if __name__ == "__main__":
    input_image = "example.png"
    output_image = "./output/censored_blurred.png"
    intensity = 11
    
    censor_swear_words_in_image(input_image, output_image, blur_level=intensity)
