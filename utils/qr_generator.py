# utils/qr_generator.py
import qrcode
import io
import base64

def make_qr_data_url(text):
    img = qrcode.make(text)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b = base64.b64encode(buf.getvalue()).decode()
    return "data:image/png;base64," + b
