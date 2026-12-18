import logging

import cv2
import numpy as np

logger = logging.getLogger(__name__)


def decode_qr_image(pil_image):
    """Decode QR content from a PIL image without opening or executing its contents."""
    try:
        rgb = np.array(pil_image.convert("RGB"))
        bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
        detector = cv2.QRCodeDetector()
        decoded, _points, _ = detector.detectAndDecode(bgr)
        return decoded.strip() if decoded else None
    except cv2.error as exc:
        logger.warning("OpenCV QR decode failed: %s", exc)
        return None
