from datetime import datetime, timedelta
import cv2

def scanner_qrcode():
    temps_total_ecoule = timedelta()
    liste = []
    liste_tps = []

    while True:
        cap = cv2.VideoCapture(1)  # le numéro correspond à numéro de la webcam utilisée
        # Initialize the cv2 QRCode detector
        detector = cv2.QRCodeDetector()

        while True:
            tps1 = datetime.now()
            _, img = cap.read()
            # Detect and decode
            data, bbox, _ = detector.detectAndDecode(img)
            # Check if there is a QRCode in the image
            if data:
                a = data
                tps2 = datetime.now()
                temps_ecoule = tps2 - tps1
                temps_total_ecoule += temps_ecoule
                print("Temps ecoule :", temps_ecoule)
                print("Temps total écoule :", temps_total_ecoule)
                break

            cv2.imshow("QRCODEscanner", img)
            if cv2.waitKey(1) == ord("q"):
                break

        if a not in liste:
            liste.append(a)
            liste_tps.append(temps_total_ecoule)

    print(liste)
    print(liste_tps)
    cap.release()
    cv2.destroyAllWindows()

scanner_qrcode()
