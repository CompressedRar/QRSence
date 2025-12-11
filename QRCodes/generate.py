from qrcode import *


class QRGenerator:
    #targetData = data to be encrypted
    def createQR(id ,targetData):
        img = make(targetData)
        path = f"./QRCodes/generatedQR/{id}.png"
        img.save(path)
        return path

        