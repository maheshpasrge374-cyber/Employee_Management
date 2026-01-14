import qrcode
from io import BytesIO
from django.core.files import File
from PIL import Image

def generate_qr_code(data):
    """
    Generate QR code from URL string or data dictionary
    If data is a string (URL), use it directly
    If data is a dict, convert to string format
    """
    if isinstance(data, dict):
        data_string = "\n".join([f"{key}:{value}" for key, value in data.items()])
    else:
        # Assume it's a URL string
        data_string = data
    
    print(f"QR Code Data: {data_string}")
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data_string)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img_io = BytesIO()
    img.save(img_io, format='PNG')
    img_file = File(img_io, name='qr_code.png')
    return img_file