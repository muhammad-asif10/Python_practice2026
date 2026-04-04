import qrcode

while True:
# input all your network detail
    wifi_name = input("Enter Wifi SSID: ")
    wifi_password = input("Enter Wifi Password: ")
    security_type = input("Enter Wifi Security type: ") # Usually WPA or WPA2
    file_name = input("Enter QRCode file name with extension(.png, .jpg etc):")

# Create the specific Wi-Fi string format
    wifi_data = f"WIFI:T:{security_type};S:{wifi_name};P:{wifi_password};;"

# Generate the QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(wifi_data)
    qr.make(fit=True)

# Create and save the image
    img = qr.make_image(fill_color="black", back_color="white", format = 'png')
    img.save(file_name)

    print(f"QR Code generated successfully as {file_name}")