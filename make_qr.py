
import qrcode
from pathlib import Path

# =====================================
# 1. 실제 배포된 게임 주소
# =====================================

GAME_URL = "https://YOUR-APP-NAME.streamlit.app"

# =====================================
# 2. 주소 확인
# =====================================

if "YOUR-APP-NAME" in GAME_URL:
    raise ValueError("실제 Streamlit 게임 주소를 입력하세요.")

if not GAME_URL.startswith("https://"):
    raise ValueError("HTTPS 주소를 입력하세요.")

# =====================================
# 3. QR 코드 설정
# =====================================

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=4
)

qr.add_data(GAME_URL)
qr.make(fit=True)

# =====================================
# 4. QR 이미지 생성
# =====================================

image = qr.make_image(
    fill_color="#11152d",
    back_color="white"
)

# =====================================
# 5. 이미지 저장
# =====================================

output = Path(__file__).parent / "chronoaria_qr.png"

image.save(output)

print("CHRONOARIA QR 코드 생성 완료!")
print("저장 위치:", output)
print("접속 주소:", GAME_URL)
