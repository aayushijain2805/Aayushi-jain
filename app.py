import streamlit as st
from PIL import Image

st.set_page_config(page_title="Bill Analyzer", layout="centered")
st.title("Bill Analyzer | बिल विश्लेषक")

uploaded_file = st.file_uploader("Upload Bill Image | बिल अपलोड करें", type=["png","jpg","jpeg"])

def analyze(text):
    text = text.lower()

    expense = "Office Expense / कार्यालय खर्च"
    capital = "Revenue / राजस्व"

    if any(word in text for word in ["machine","laptop","printer","furniture","ac","refrigerator"]):
        expense = "Fixed Asset / स्थायी संपत्ति"
        capital = "Capital / पूंजीगत"

    gst = "ITC Eligible / ITC योग्य"
    if any(word in text for word in ["hotel","food","restaurant","car","cab"]):
        gst = "ITC Blocked / ITC अवरुद्ध"

    tds = "No TDS / टीडीएस लागू नहीं"
    if any(word in text for word in ["consulting","professional","legal","audit"]):
        tds = "194J @10%"
    elif any(word in text for word in ["transport","freight","contract"]):
        tds = "194C @1% / 2%"

    return expense, capital, gst, tds

user_text = st.text_area("Paste bill text here (from Google OCR)")

if user_text:
    expense, capital, gst, tds = analyze(user_text)

    st.success("Analysis Result | विश्लेषण परिणाम")
    st.write("Expense Head:", expense)
    st.write("Capital / Revenue:", capital)
    st.write("GST ITC:", gst)
    st.write("TDS:", tds)
