import firebase_admin
from firebase_admin import credentials
from firebase_admin import storage

cred = credentials.Certificate('firebase/qrsence-firebase-adminsdk-7k5ew-a7921ce000.json')
firebase_admin.initialize_app(cred, {
    'storageBucket': 'qrsence.appspot.com'
})

bucket = storage.bucket()

class QRManager:
    #filename means the QR picture
    #id must came from student id hehe
    def upload_QR(id ,filename):
        file = filename
        blob = bucket.blob(file)
        blob.upload_from_filename(f"{id}.png")

        blob.make_public()

        return blob.public_url

    def get_QR(id):
        qrFileName = f"{id}.png"
        destination = "qrcodes/"+qrFileName
        blob = bucket.blob(qrFileName)
        blob.download_to_filename(destination)

    def delete_QR(id):
        qrFileName = f"{id}.png"
        blob = bucket.blob(qrFileName)
        blob.delete()


