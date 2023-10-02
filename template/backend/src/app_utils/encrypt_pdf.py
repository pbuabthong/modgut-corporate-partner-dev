from PyPDF2 import PdfFileReader as pdfr2, PdfFileWriter as pdfw2
import logging
logging = logging.getLogger(__name__)

def encrypt_pdf(src_file, pwd, output_file):
    pdf_writer = pdfw2()
    
    pdf_writer.encrypt(user_pwd='', owner_pwd=pwd, permissions_flag=0b0100) #only bit 3 to allow low-resolution printing
    logging.info('{} is using "{}" for encryption.'.format(output_file, pwd))

    pdfFileObject = open(src_file, 'rb')
    pdfReader = pdfr2(pdfFileObject)

    with open(output_file, "wb") as out_file:
        pdf_writer.cloneDocumentFromReader(pdfReader)
        pdf_writer.write(out_file)