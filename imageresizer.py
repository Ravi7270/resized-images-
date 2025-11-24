from PIL import Image
import os

def resize(im,new_width):
    width,hight = im.size
    ratio =hight/width
    new_height = int(ratio* new_width)
    resized_image = im.resize((new_width,new_height))
    return resized_image


files = os. listdir("images")
extention = ['jpeg','jpg','png','gif']
for file in files:
    ext = file.split(".")[-1]
    if ext in extention:
        im= Image.open("images/"+file)
        im_resized = resize(im,300)
        # filepath= f"images/{file}.jpg"
        # im_resized.save(filepath)



# im = Image.open("images/1.png")

# im_resized=resize(im,200)
# im_resized.show()