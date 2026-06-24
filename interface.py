import streamlit as st
from core import run_translation, run_spellcheck
from core import EXAMPLES_T, EXAMPLES_S, SPELL_LANGS, TARGET_LANGS

st.set_page_config(page_title="NLP Pipeline Demo", layout="centered")
st.title("Streamlit NLP Pipeline Demo")
st.caption("Text translator - Spelling Fix")

tab_t, tab_s = st.tabs(["Text translator", "Spelling Fix"])

# ================= TAB TRANSLATOR =================
with tab_t:
    st.session_state.setdefault("res_t", None)
    
    with st.expander("Example"):
        for ex in EXAMPLES_T:
            st.markdown(f"- {ex}")
            
    with st.form("form_translate"):
        text_t = st.text_area(
            "Câu cần dịch",
            height=90,
            placeholder="Nhập câu ở bất kỳ ngôn ngữ nào..."
        )
        target = st.selectbox("Dịch sang", list(TARGET_LANGS.keys()))
        submitted_t = st.form_submit_button("Dịch", type="primary")

    # Xử lý logic NGAY TRONG tab_t
    if submitted_t:
        st.session_state.res_t = run_translation(text_t, TARGET_LANGS[target])
    
    res = st.session_state.res_t
    if res:
        if res['ok']:
            st.caption(f"Nguồn: {res['source']} -> Dịch: {res['target']}")
            st.success(res['translated'])
            if res.get('note'):
                st.info(res['note'])
        else:
            st.warning(res["error"])


# ================= TAB SPELLING FIX =================
with tab_s:
    st.session_state.setdefault("res_s", None)
    
    with st.expander("Ví dụ"):
        for ex in EXAMPLES_S:
            st.markdown(f"- {ex}")
    
    st.caption(f"Hỗ trợ: {', '.join(sorted(SPELL_LANGS))}")
    
    with st.form('form_spell'):
        text_s = st.text_area(
            "Câu cần kiểm tra",
            height=90,
            placeholder="Nhập câu để check chính tả..."
        )
        submitted_s = st.form_submit_button("Kiểm tra", type="primary")
        
    # Xử lý logic NGAY TRONG tab_s
    if submitted_s:
        st.session_state.res_s = run_spellcheck(text_s)

    res = st.session_state.res_s
    if res:
        if res['ok']:
            st.caption(f"Ngôn ngữ: {res['language']}")
            st.success(res['fixed'])
            st.caption("Có lỗi chính tả" if res['changed'] else "Không phát hiện lỗi!")
        else:
            st.warning(res['error'])