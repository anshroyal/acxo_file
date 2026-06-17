#  converting image to PDF 

from PIL import Image 
from datetime import datetime as t






def img_to_pdf(img, pat):
    
    images = []
    
    for i in img :
        im = Image.open(i)
        images.append(im)
        
        if im.mode != "RGB":
            im.convert("RGB")
    
        if images:
            
            images[0].save(pat,format='PDF', save_all=True,append_images=images[1:])
