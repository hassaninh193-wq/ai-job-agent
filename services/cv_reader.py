from pypdf import PdfReader


class CVReader:

    def extract(self, pdf_path):

        try:
            reader = PdfReader(pdf_path)

            text = ""

            for page in reader.pages:
                text += page.extract_text() or ""

            return text

        except Exception as e:
            return str(e)
