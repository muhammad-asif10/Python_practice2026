import PyPDF2
pdfFileObj = open("Scraping.pdf", 'rb')
pdfReader = PyPDF2.PdfReader(pdfFileObj)
print("Total Pages of this doc", len(pdfReader.pages))

pageObj =pdfReader.pages(1)
print(pageObj.extractText())