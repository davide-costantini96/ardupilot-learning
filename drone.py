quota = int(input("Quota attuale (m):"))
batteria = int(input("Batteria (%):"))

if quota > 120:
    print ("QUOTA ILLEGALE")
if batteria < 20:
    print ("RITORNO A CASA")
if quota <= 120 and batteria >= 20:
    print("VOLO CONSENTITO")

