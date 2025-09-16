import cv2

# Dosya yolu
image_path = r"C:\Users\Zeki\Desktop\resim\manzara.webp"
image = cv2.imread(image_path)

if image is None:
    print("Resim bulunamadi")
    exit()

# Renk uzaylari
bgr_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
lab_image = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

#Yesil renk vurgulama
lower_green = (40, 40, 40)
upper_green = (80, 255, 255)
mask = cv2.inRange(hsv_image, lower_green, upper_green)
highlighted_image = cv2.bitwise_and(image, image, mask=mask)

print("Tuslar: o=Orijinal, r=RGB, h=HSV, g=Gray, l=LAB, v=highlighted_image ,q=cikis")

# Bos pencere
cv2.imshow("Pencere", image*0)

while True:
    key = cv2.waitKey(1) & 0xFF

    if key == ord('o'):
        cv2.imshow("Original image", image)
    elif key == ord('r'):
        cv2.imshow("BGR image", bgr_image)
    elif key == ord('h'):
        cv2.imshow("HSV image", hsv_image)
    elif key == ord('v'):
        cv2.imshow("Highlighted Green", highlighted_image)
    elif key == ord('g'):
        cv2.imshow("GRAY image", gray_image)
    elif key == ord('l'):
        cv2.imshow("LAB image", lab_image)
    elif key == ord('q'):
        break

cv2.destroyAllWindows()
