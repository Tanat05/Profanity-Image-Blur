# 이미지 욕설 검열기 (Image Swear Word Censor)

이 프로젝트는 이미지 내의 텍스트를 인식하고, 인식된 텍스트 중 욕설이나 부적절한 표현을 자동으로 감지하여 흐림(Blur) 처리하는 도구입니다.

특히, 한국어 욕설 감지를 위해 **[korcen](https://github.com/sh95111/korcen)** 라이브러리를 메인으로 사용하여 강력한 필터링 기능을 제공합니다.

## 주요 기능

- **OCR 텍스트 인식**: PaddleOCR을 사용하여 이미지 내의 다양한 텍스트를 정확하게 추출합니다.
- **욕설 감지**: `korcen` 라이브러리를 활용하여 한국어 욕설 및 비속어를 정교하게 필터링합니다.
- **자동 흐림 처리**: 감지된 욕설 영역을 OpenCV를 사용하여 자동으로 블러 처리하여 가립니다.

## 설치 방법

필요한 라이브러리를 설치해야 합니다. PaddleOCR은 PaddlePaddle 프레임워크를 기반으로 하므로, 환경에 맞는 버전을 설치해야 합니다.

```bash
# 기본 의존성 설치
pip install korcen paddleocr opencv-python numpy

# PaddlePaddle 설치 (CPU 버전 예시)
pip install paddlepaddle
```

## 사용 방법

1. 검열하려는 이미지를 준비합니다 (기본 설정: `example.png`).
2. `main.py` 파일을 실행합니다.

```bash
python main.py
```

3. 실행이 완료되면 `./output/censored_blurred.png` 경로에 결과물이 저장됩니다.

### 코드 설정 변경 (`main.py`)

`main.py` 하단에서 입력 파일명, 출력 경로 및 블러 강도를 조절할 수 있습니다.

```python
if __name__ == "__main__":
    input_image = "example.png"          # 입력 이미지 경로
    output_image = "./output/censored_blurred.png"  # 출력 이미지 경로
    intensity = 11                        # 블러 강도 (홀수여야 함)

    censor_swear_words_in_image(input_image, output_image, blur_level=intensity)
```

## 기술 스택

- **[korcen](https://github.com/sh95111/korcen)**: 한국어 비속어 필터링 라이브러리 (메인 로직)
- **PaddleOCR**: 다국어 OCR 엔진
- **OpenCV**: 이미지 처리 및 블러링
- **NumPy**: 수치 계산 및 배열 처리
