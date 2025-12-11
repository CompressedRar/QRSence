from FireBaseImage.FirebaseConfig import *

bucket = storage.bucket()

class ProfileManager:
    #filename means the path of profile picture ['file']
    #id must came from student id hehe
    def upload_Profile(id ,filepath):
        file = f"{id}.png"
        blob = bucket.blob(file)
        blob.upload_from_filename(filepath)

        blob.make_public()

        return blob.public_url

    def get_Profile(id):
        qrFileName = f"{id}.png"
        destination = "qrcodes/"+qrFileName
        blob = bucket.blob(qrFileName)
        blob.download_to_filename(destination)

    def delete_Profile(id):
        qrFileName = f"{id}.png"
        blob = bucket.blob(qrFileName)
        blob.delete()

    def upload_Report(id ,filepath):
        file = f"{id}"
        blob = bucket.blob(file)
        blob.upload_from_filename(filepath)

        blob.make_public()

        return blob.public_url

