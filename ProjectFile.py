import cv2

print("Welcome to Image Convertor (Color to Black&White)")
print("Press 1 --just show image\nPress 2 --Want to save image")
userin = int(input("Enter 1 & 2 only: "))
if userin == 1:
    imgname = input("Enter image location or if same path than image name (With extention .jpg .png): ")
    image = cv2.imread(imgname)
    if image is not None:
        greay = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        cv2.imshow("Your gray type image ",greay)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("ERROR: Image are not loaded.")
elif userin == 2:
    imgname = input("Enter image location or if same path than image name (With extention .jpg .png): ")
    image = cv2.imread(imgname)
    filename = 'Converted images\\'
    name = input("Enter filename with extention to save ")
    filename = filename + name
    if image is not None:
        greay = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        success = cv2.imwrite(filename,greay)
        if success:
            print(f"Image save successfull with name of {name} in Converted images folder")
        else:
            print("Image not save")
    else:
        print("ERROR: Image are not loaded. ")
else:
    print(f"{userin}, mere ko chutiya smjha hai. Ye 1 ya 2 nhi hai ! , bhak")

print("Thanks for use me!")
print("See you soon")