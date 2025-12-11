import firebase_admin
from firebase_admin import credentials
from firebase_admin import storage
from firebase_admin import db

cred = credentials.Certificate('FireBaseImage/qrsence-firebase-adminsdk-7k5ew-a7921ce000.json')
firebase_admin.initialize_app(cred, {
    'storageBucket': 'qrsence.appspot.com',
    'databaseURL': 'https://qrsence-default-rtdb.firebaseio.com/'
})