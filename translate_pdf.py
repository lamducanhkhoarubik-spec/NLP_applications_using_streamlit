import streamlit as st
from docx import Document
from pypdf import PdfReader
import io


# Import từ file core của bạn
from core import run_translation, TARGET_LANGS

st.set_page_config(page_title="Document Translator", layout="centered")
st.title("📄 Document Translator Pipeline")
st.caption("Hỗ trợ dịch thuật văn bản lớn (.txt, .docx, .pdf) không lo nuốt token")

# ================= HÀM CHUNKING VĂN BẢN ĐỂ TRÁNH QUÁ TẢI API =================
def split_text_into_chunks(text, max_chars=2000):
    """Chia văn bản lớn thành các chunk nhỏ dựa theo dấu xuống dòng hoặc dấu chấm"""
    paragraphs = text.split('\n')
    chunks = []
    current_chunk = []
    current_length = 0
    
    for para in paragraphs:
        if current_length + len(para) + 1 > max_chars:
            chunks.append('\n'.join(current_chunk))
            current_chunk = [para]
            current_length = len(para)
        else:
            current_chunk.append(para)
            current_length += len(para) + 1
            
    if current_chunk:
        chunks.append('\n'.join(current_chunk))
    return chunks

def extract_text_from_file(uploaded_file):
    file_ext = uploaded_file.name.split(".")[-1].lower()
    if file_ext == "txt":
        return io.StringIO(uploaded_file.getvalue().decode("utf-8")).read()
    elif file_ext == "docx":
        doc = Document(uploaded_file)
        return "\n".join([para.text for para in doc.paragraphs])
    elif file_ext == "pdf":
        pdf_reader = PdfReader(uploaded_file)
        return "\n".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])
    return None

st.session_state.setdefault("doc_res", None)

with st.form("form_document_translate"):
    uploaded_file = st.file_uploader("Tải file văn bản của bạn lên", type=["txt", "docx", "pdf"])
    target = st.selectbox("Dịch sang ngôn ngữ", list(TARGET_LANGS.keys()))
    submitted_doc = st.form_submit_button("Bắt đầu dịch file", type="primary")

# ================= LOGIC XỬ LÝ (MAP-REDUCE CHUNKS) =================
if submitted_doc:
    if uploaded_file is not None:
        with st.spinner("🔄 Đang trích xuất văn bản từ file..."):
            file_text = extract_text_from_file(uploaded_file)
        
        if file_text and file_text.strip():
            # Tự động băm nhỏ dữ liệu đầu vào trước khi truyền cho model của Researcher
            chunks = split_text_into_chunks(file_text, max_chars=2000)
            translated_chunks = []
            source_lang = "Auto"
            is_success = True
            error_msg = ""
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for idx, chunk in enumerate(chunks):
                status_text.text(f"🔤 Model đang dịch phần {idx + 1}/{len(chunks)}...")
                # Gọi hàm dịch từ file core cho từng chunk nhỏ
                res_chunk = run_translation(chunk, TARGET_LANGS[target])
                
                if res_chunk and res_chunk.get('ok'):
                    translated_chunks.append(res_chunk['translated'])
                    source_lang = res_chunk.get('source', source_lang)
                else:
                    is_success = False
                    error_msg = res_chunk.get('error', 'Lỗi không xác định khi dịch chunk.') if res_chunk else "API trả về None"
                    break
                progress_bar.progress((idx + 1) / len(chunks))
            
            progress_bar.empty()
            status_text.empty()
            
            if is_success:
                st.session_state.doc_res = {
                    "ok": True,
                    "source": source_lang,
                    "target": target,
                    "translated": "\n\n".join(translated_chunks)
                }
            else:
                st.session_state.doc_res = {"ok": False, "error": error_msg}
        else:
            st.error("❌ File rỗng hoặc không thể trích xuất văn bản.")
    else:
        st.error("❌ Vui lòng chọn file trước.")

# ================= RENDER OUTPUT =================
res = st.session_state.doc_res
if res:
    st.write("---")
    if res['ok']:
        st.subheader("✨ Kết quả dịch thuật hoàn chỉnh:")
        st.caption(f"Nguồn: {res['source']} ➡️ Đích: {res['target']}")
        
        st.text_area(label="Văn bản đã dịch", value=res['translated'], height=400, disabled=True)
        
        st.download_button(
            label="📥 Tải file kết quả (.txt)",
            data=res['translated'],
            file_name=f"translated_{target}.txt",
            mime="text/plain"
        )
    else:
        st.error(f"❌ Lỗi từ Hệ thống/Model: {res['error']}")