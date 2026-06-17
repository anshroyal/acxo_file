import streamlit as st 
import os 
import tempfile 


from datetime import datetime as t
from img_to_pdf import img_to_pdf as pdf

os.makedirs('temp',exist_ok=True)
st.set_page_config(
    page_title='PDF Acxo',

)

st.title("PDF Acxo")


st.write("convert image to PDF ")
files = st.file_uploader(label="upload images ",accept_multiple_files=True,label_visibility='visible',type=['jpg','png'] )
st.write(" ")
nam = st.text_input(label="Give your File name ",label_visibility="visible")

if st.button("Upload"):
    flo = []
    for i in files :
         flo.append(i)
         l = len(flo)
        
    if files :  
     
     fgi = f"{nam}pdf_{t.now():%H}.pdf"  
     st.success(f"{l} images Uploaded sucessfully...")
     fol = tempfile.gettempdir()
     path = os.path.join(fol,fgi)
     pdf(files, path)
     
     with open(path , 'rb') as f :
            st.download_button(label='Download',data=f.read(),file_name=os.path.basename(path), mime='application/pdf')
          
              

            
            
     
        
        
    else :
      st.warning(body="No file selected ",icon='🚨')
