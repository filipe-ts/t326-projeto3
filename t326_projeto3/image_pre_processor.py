import cv2 as cv
import numpy as np
from pathlib import Path


class ImagePreProcessor:
    def __init__(self, image_path: str | Path | None = None):
        if isinstance(image_path, str):
            image_path = Path(image_path).resolve()
        elif isinstance(image_path, Path) and image_path.exists():
            image_path = image_path.resolve()
        else:
            image_path = None

        self.image_path: Path | None = image_path
        self.image: np.ndarray | None = cv.imread(str(self.image_path), cv.IMREAD_COLOR) if self.image_path else None
        self.pre_processed_image: np.ndarray | None = self._image_pre_processor() if self.image is not None else None

    def _image_pre_processor(self):
        img = self.image
        if img.dtype != np.uint8:
            img = (img * 255).astype(np.uint8)

        lab: np.ndarray = cv.cvtColor(img, cv.COLOR_BGR2LAB)
        l, a, b = cv.split(lab)

        clahe = cv.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l_eq = clahe.apply(l)

        lab_eq = cv.merge((l_eq, a, b))
        img_eq = cv.cvtColor(lab_eq, cv.COLOR_LAB2BGR)

        img_eq_compressed = cv.resize(img_eq, (256, 256), interpolation=cv.INTER_AREA)
        img_eq_compressed_filtered = cv.medianBlur(img_eq_compressed, 5)

        return img_eq_compressed_filtered

    def write(self, output_path: str | Path):
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cv.imwrite(str(output_path), self.pre_processed_image)

    def read(self, image_path: str | Path):
        self.__init__(image_path)

    def execute(self, input_path: str | Path, output_path: str | Path):
        self.read(input_path)
        self.write(output_path)
