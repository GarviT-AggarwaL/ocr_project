import pytesseract
import cv2
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
def preprocess_image(image_path):
  
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return thresh


def extract_pan_info(image_path):
    img = preprocess_image(image_path)
    text = pytesseract.image_to_string(img)

   
    pan_match = re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", text)
    

    return {
        "Document": "PAN",
        "PAN Number": pan_match.group() if pan_match else None,
    }

def extract_aadhar_info(image_path):
    img = preprocess_image(image_path)
    text = pytesseract.image_to_string(img)
    print(text)

    aadhar_match = re.search(r"\b\d{4}\s\d{4}\s\d{4}\b", text)
    print(aadhar_match)
    return {
        "Document": "Aadhar",
        "Aadhar Number": aadhar_match.group() if aadhar_match else None}

def extract_dl_info(image_path):
    img = preprocess_image(image_path)
    text = pytesseract.image_to_string(img)

    dl_match = re.search(r"[A-Z]{2}\d{2}\s\d{11}", text)
    
    return {
        "Document": "Driving License",
        "DL Number": dl_match.group() if dl_match else None,
    }

def extract_info(image_path):
    img = preprocess_image(image_path)
    text = pytesseract.image_to_string(img)

    pan_match = re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", text)

    
    aadhar_match = re.search(r"\b\d{4}\s\d{4}\s\d{4}\b", text)

    
    dl_match = re.search(r"\b[A-Z]{2}\d{2}\s?\d{11}\b", text)

    if pan_match:
        return {"Document": "PAN", "PAN Number": pan_match.group()}
    elif aadhar_match:
        return {"Document": "Aadhaar", "Aadhaar Number": aadhar_match.group()}
    elif dl_match:
        return {"Document": "Driving License", "DL Number": dl_match.group()}
    else:
        return {"Document": "Unknown", "Info": None}
    


def draw_boxes(image_path, save_output=True):
    img = cv2.imread(image_path)

    
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    n_boxes = len(data['level'])
    for i in range(n_boxes):
        (x, y, w, h) = (data['left'][i], data['top'][i], data['width'][i], data['height'][i])
        text = data['text'][i]

        if text.strip() != "":  # draw only if text is not empty
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(img, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

    if save_output:
        cv2.imwrite("output_with_boxes.jpg", img)

    cv2.imshow("Bounding Boxes", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# ---------------- TEST ----------------
if __name__ == "__main__":
    img_path = r"Data\test1 (20).jpg" 
    info = extract_info(img_path)
    print(info)
    draw_boxes(img_path) 
    
