import streamlit as st
import re
import time
from src.preprocessing import clean_text, split_into_sentences
from src.algorithms import StringMatcher

# 1. Page Configuration & Base Structural Setup
st.set_page_config(
    page_title="CoreIntegrity AI — Enterprise Plagiarism Suite",
    layout="wide",
    page_icon="🛡️",
    initial_sidebar_state="expanded"
)

# 2. Premium Light Mode Engine with Complete Button Reset
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Application Canvas Reset - White Background & Black Text */
    .stApp {
        background-color: #ffffff !important;
        color: #000000 !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* Top Banner Header Block */
    .nav-container {
        background: #f8f9fa !important;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 25px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .nav-title {
        color: #0f172a !important;
        font-size: 28px;
        font-weight: 700;
        letter-spacing: -0.5px;
        margin: 0;
    }
    .nav-subtitle {
        color: #475569 !important;
        font-size: 13px;
        margin-top: 6px;
        font-weight: 500;
    }

    /* Consistent Light Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #f8f9fa !important;
        border-right: 1px solid #e2e8f0 !important;
    }
    section[data-testid="stSidebar"] * {
        color: #000000 !important;
    }

    /* Textareas and Inputs Restyling */
    div[data-baseweb="textarea"] textarea {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        font-size: 14px !important;
    }
    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
    }
    
    /* Clean File Uploader Dropzone Styling */
    div[data-testid="stFileUploadDropzone"] {
        background-color: #f8f9fa !important;
        border: 1px dashed #cbd5e1 !important;
        border-radius: 8px !important;
        padding: 15px !important;
    }
    div[data-testid="stFileUploadDropzone"] p {
        color: #334155 !important;
    }
    div[data-testid="stFileUploadDropzone"] button {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #cbd5e1 !important;
    }

    /* Explicit Black Font Colors for Labels */
    label[data-testid="stWidgetLabel"] p {
        color: #000000 !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }
    
    /* TOTAL BUTTON FIX: Force Light Background and Clear Typography across all states */
    div.stButton > button {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        padding: 12px 20px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important;
        transition: all 0.2s ease !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }
    
    /* Active Tab Accent Styling (Crisp High-Contrast Corporate Blue) */
    div.stButton > button[kind="primary"] {
        background-color: #2563eb !important;
        color: #ffffff !important;
        border: 1px solid #2563eb !important;
        box-shadow: 0 2px 4px rgba(37, 99, 235, 0.15) !important;
    }

    /* Interactive Hover Logic for All System Buttons */
    div.stButton > button:hover {
        background-color: #f1f5f9 !important;
        color: #000000 !important;
        border-color: #94a3b8 !important;
    }
    div.stButton > button[kind="primary"]:hover {
    background-color: #000000 !important;
    color: #ffffff !important;
    border-color: #000000 !important;
}

    /* Structural Visual Panels */
    .panel-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        padding: 22px;
        border-radius: 12px;
        margin-bottom: 15px;
    }
    
    /* Result Analytics Metric Cards */
    .metric-card {
        background: #f8f9fa;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }
    .metric-value {
        font-size: 30px;
        font-weight: 700;
        margin-top: 5px;
        color: #000000;
    }
    .metric-label {
        color: #475569;
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1.2px;
    }
</style>
""", unsafe_allow_html=True)

# 3. Interactive Sidebar Controls & Page Routing Setup
with st.sidebar:
    # Stylized SVG Inline Shield vector to permanently replace the broken image link
    st.markdown("""
        <div style='display: flex; align-items: center; gap: 12px; padding: 10px 0px; margin-bottom: 10px;'>
            <svg width="32" height="32" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 22C12 22 20 18 20 12V5L12 2L4 5V12C4 18 12 22 12 22Z" fill="#2563EB" stroke="#1D4ED8" stroke-width="2" stroke-linejoin="round"/>
                <path d="M9 11L11 13L15 9" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <div>
                <h2 style='color:#000000; margin:0; font-weight:700; font-size:20px; letter-spacing:-0.5px;'>CoreIntegrity AI</h2>
                <p style='color:#475569; margin:0; font-size:12px; font-weight:500;'>Enterprise DSA Engine Node</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    st.divider()
    
    if "active_tab" not in st.session_state:
        st.session_state.active_tab = "📊 Real-Time Audit"
        
    st.markdown('<p style="color:#475569; font-size:11px; font-weight:700; letter-spacing:1px; margin-bottom:12px;">🧭 NAVIGATION HUB</p>', unsafe_allow_html=True)
    
    # Render Navigation Elements with custom primary/secondary logic for visual contrast
    if st.button("📊 Real-Time Audit Workspace", use_container_width=True, type="primary" if st.session_state.active_tab == "📊 Real-Time Audit" else "secondary"):
        st.session_state.active_tab = "📊 Real-Time Audit"
        
    if st.button("🗂️ Bulk Processing Engine", use_container_width=True, type="primary" if st.session_state.active_tab == "🗂️ Bulk Processing" else "secondary"):
        st.session_state.active_tab = "🗂️ Bulk Processing"
        
    if st.button("🧬 Algorithmic Sandbox Engine", use_container_width=True, type="primary" if st.session_state.active_tab == "🧬 Sandbox" else "secondary"):
        st.session_state.active_tab = "🧬 Sandbox"

    st.divider()
    st.markdown('<p style="color:#475569; font-size:11px; font-weight:700; letter-spacing:1px; margin-bottom:12px;">🛠️ GLOBAL CONFIGURATION</p>', unsafe_allow_html=True)
    
    sensitivity_threshold = st.slider(
        "Verification Matching Window (Min Chars)", 
        min_value=10, 
        max_value=100, 
        value=25,
        help="Configures the character length needed to flag a matching text sequence."
    )

# 4. Global Top Navigation Header Render
st.markdown(f"""
<div class="nav-container">
    <div class="nav-title">🛡️ CoreIntegrity Academic Protection Suite</div>
    <div class="nav-subtitle">Enterprise Text Verification Engine &nbsp;•&nbsp; Active Module: {st.session_state.active_tab[2:]}</div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# MODULE 1: REAL-TIME AUDIT WORKSPACE
# ==========================================
if st.session_state.active_tab == "📊 Real-Time Audit":
    st.markdown("<h3 style='font-weight:700; color:#000000; margin-bottom:5px;'>📝 Live Document Inspection Matrix</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#475569; font-size:14px; margin-bottom:20px;'>Compare suspect submissions against reference corpuses with immediate metrics feedback loops.</p>", unsafe_allow_html=True)
    
    algo_selection = st.selectbox(
        "Select Active Algorithmic Routing Engine Pipeline:",
        ["Knuth-Morris-Pratt (KMP) — Linear Time Matcher", "Rabin-Karp (Rolling Hash) — Probabilistic Matcher", "Naive Brute-Force Matcher — Standard Baseline"]
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='panel-card'>", unsafe_allow_html=True)
        st.markdown("<p style='font-weight:700; font-size:15px; color:#2563eb; margin-top:0; margin-bottom:12px;'>📄 Authoritative Source Document Corpus Reference</p>", unsafe_allow_html=True)
        source_input = st.text_area("Source input text field container", height=220, label_visibility="collapsed", key="src_field_v5")
        src_file = st.file_uploader("Upload reference corpus text file (.txt)", type=["txt"], key="src_up_v5")
        if src_file:
            source_input = src_file.read().decode("utf-8")
        st.markdown("</div>", unsafe_allow_html=True)
            
    with col2:
        st.markdown("<div class='panel-card'>", unsafe_allow_html=True)
        st.markdown("<p style='font-weight:700; font-size:15px; color:#7c3aed; margin-top:0; margin-bottom:12px;'>📝 Untrusted Target Submission Copy Document</p>", unsafe_allow_html=True)
        suspect_input = st.text_area("Suspect input text field container", height=220, label_visibility="collapsed", key="susp_field_v5")
        susp_file = st.file_uploader("Upload target suspect text file (.txt)", type=["txt"], key="susp_up_v5")
        if susp_file:
            suspect_input = susp_file.read().decode("utf-8")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Master Execution Sweep Trigger
    if st.button("⚡ Execute Deep Inspection Scan Engine", use_container_width=True):
        if not source_input.strip() or not suspect_input.strip():
            st.error("❌ Process Halting Error: Target input memory fields cannot remain unpopulated.")
        else:
            with st.spinner("Processing documents..."):
                cleaned_source = clean_text(source_input)
                suspect_phrases = split_into_sentences(suspect_input)
                
                matched_phrases = []
                total_phrases = len(suspect_phrases)
                flagged_count = 0
                
                start_clock = time.perf_counter()
                
                for phrase in suspect_phrases:
                    if len(phrase) < sensitivity_threshold:
                        continue
                    
                    is_plagiarized = False
                    if "Knuth-Morris-Pratt" in algo_selection:
                        is_plagiarized = StringMatcher.kmp_search(cleaned_source, phrase)
                    elif "Rabin-Karp" in algo_selection:
                        is_plagiarized = StringMatcher.rabin_karp_search(cleaned_source, phrase)
                    else:
                        is_plagiarized = StringMatcher.naive_search(cleaned_source, phrase)
                        
                    if is_plagiarized:
                        flagged_count += 1
                        matched_phrases.append(phrase)
                        
                latency_time = (time.perf_counter() - start_clock) * 1000
                plagiarism_index = (flagged_count / total_phrases * 100) if total_phrases > 0 else 0.0

                # Render Upgraded Metric Cards Display Grid
                st.markdown("<h4 style='font-weight:700; margin-top:20px; margin-bottom:15px; color:#000000;'>📊 Verification Output Audit Metrics</h4>", unsafe_allow_html=True)
                m_col1, m_col2, m_col3, m_col4 = st.columns(4)
                
                with m_col1:
                    text_color = "#dc2626" if plagiarism_index > 30 else "#d97706" if plagiarism_index > 10 else "#16a34a"
                    st.markdown(f"""
                    <div class="metric-card" style="border-left: 4px solid {text_color};">
                        <div class="metric-label">Plagiarism Index</div>
                        <div class="metric-value" style="color: {text_color};">{plagiarism_index:.2f}%</div>
                    </div>
                    """, unsafe_allow_html=True)
                with m_col2:
                    st.markdown(f"""
                    <div class="metric-card" style="border-left: 4px solid #2563eb;">
                        <div class="metric-label">Copied / Checked Blocks</div>
                        <div class="metric-value" style="color:#2563eb;">{flagged_count} <span style='font-size:16px; color:#475569;'>/ {total_phrases}</span></div>
                    </div>
                    """, unsafe_allow_html=True)
                with m_col3:
                    st.markdown(f"""
                    <div class="metric-card" style="border-left: 4px solid #7c3aed;">
                        <div class="metric-label">Algorithmic Latency</div>
                        <div class="metric-value" style="color:#7c3aed;">{latency_time:.3f} <span style='font-size:16px; color:#475569;'>ms</span></div>
                    </div>
                    """, unsafe_allow_html=True)
                with m_col4:
                    st.markdown(f"""
                    <div class="metric-card" style="border-left: 4px solid #16a34a;">
                        <div class="metric-label">Active Routine Status</div>
                        <div class="metric-value" style="font-size:22px; color:#16a34a; line-height:45px;">COMPLETED</div>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown("<br><h4 style='font-weight:700; margin-bottom:10px; color:#000000;'>🔍 Target File Highlight Mapping Visualizer</h4>", unsafe_allow_html=True)
                
                highlighted_display = suspect_input
                for match in matched_phrases:
                    regex_compiled = re.compile(re.escape(match), re.IGNORECASE)
                    highlighted_display = regex_compiled.sub(f" :red[**{match}**] ", highlighted_display)
                
                st.info(highlighted_display)


# ==========================================
# MODULE 2: BULK PROCESSING ENGINE
# ==========================================
elif st.session_state.active_tab == "🗂️ Bulk Processing":
    st.markdown("<h3 style='font-weight:700; color:#000000;'>📂 Batch Operations Management Hub</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#475569; font-size:14px; margin-bottom:20px;'>Process multi-tenant submissions concurrently against a verified database node.</p>", unsafe_allow_html=True)
    
    bulk_source = st.file_uploader("Upload Central Database Reference Corpus Master Target File (.txt)", type=["txt"])
    bulk_submissions = st.file_uploader("Select Batch Target Academic Submissions (.txt files)", type=["txt"], accept_multiple_files=True)
    
    if st.button("⚙️ Initialize Concurrent Verification Cycles", use_container_width=True):
        if not bulk_source or not bulk_submissions:
            st.error("❌ System Configuration Fault: Ensure both fields are provided.")
        else:
            master_text = clean_text(bulk_source.read().decode("utf-8"))
            st.markdown("### 📈 Computed Batch Run Results Table")
            
            for file_node in bulk_submissions:
                sub_raw = file_node.read().decode("utf-8")
                sub_phrases = split_into_sentences(sub_raw)
                
                copied = 0
                for ph in sub_phrases:
                    if len(ph) >= sensitivity_threshold and StringMatcher.kmp_search(master_text, ph):
                        copied += 1
                        
                score = (copied / len(sub_phrases) * 100) if len(sub_phrases) > 0 else 0.0
                
                if score > 35:
                    st.error(f"❌ **{file_node.name}** &nbsp;•&nbsp; Cross Match Index: `{score:.2f}%` &nbsp;•&nbsp; [CRITICAL VIOLATION RISK]")
                elif score > 15:
                    st.warning(f"⚠️ **{file_node.name}** &nbsp;•&nbsp; Cross Match Index: `{score:.2f}%` &nbsp;•&nbsp; [MODERATE RISK MARGIN]")
                else:
                    st.success(f"✅ **{file_node.name}** &nbsp;•&nbsp; Cross Match Index: `{score:.2f}%` &nbsp;•&nbsp; [PASSED ENVELOPE CHECKS]")


# ==========================================
# MODULE 3: ALGORITHM SANDBOX
# ==========================================
elif st.session_state.active_tab == "🧬 Sandbox":
    st.markdown("<h3 style='font-weight:700; color:#000000;'>🧬 Rigorous Performance Benchmark Suite</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#475569; font-size:14px; margin-bottom:20px;'>Run stress tests across standard brute-force and sub-linear algorithms side-by-side.</p>", unsafe_allow_html=True)
    
    bench_source = st.text_area("Reference Benchmark Test Framework Corpus Vector", "The quick brown fox jumps over the lazy dog repeatedly inside the matrix system framework assembly module sequence loop.", height=100)
    bench_pattern = st.text_input("Search Target Input Text Pattern Substring", "jumps over the lazy dog")
    
    if st.button("🔥 Execute Multi-Core Algorithm Performance Sweep", use_container_width=True):
        cleaned_b_src = clean_text(bench_source)
        cleaned_b_pat = clean_text(bench_pattern)
        
        # 1. KMP Loop Run
        t0 = time.perf_counter()
        for _ in range(1000):
            res_kmp = StringMatcher.kmp_search(cleaned_b_src, cleaned_b_pat)
        t1 = time.perf_counter()
        kmp_time = (t1 - t0) * 1000
        
        # 2. Rabin Karp Loop Run
        t0 = time.perf_counter()
        for _ in range(1000):
            res_rk = StringMatcher.rabin_karp_search(cleaned_b_src, cleaned_b_pat)
        t2 = time.perf_counter()
        rk_time = (t2 - t0) * 1000
        
        # 3. Naive Loop Run
        t0 = time.perf_counter()
        for _ in range(1000):
            res_naive = StringMatcher.naive_search(cleaned_b_src, cleaned_b_pat)
        t3 = time.perf_counter()
        naive_time = (t3 - t0) * 1000
        
        st.markdown("### 📊 Calculated Execution Metrics (Across 1,000 Sweeps)")
        st.table([
            {"Algorithmic Engine Module": "Knuth-Morris-Pratt (KMP)", "Time Complexity Metric": "O(n + m) Deterministic Shift", "Total Combined Compute Runtime": f"{kmp_time:.4f} ms", "Efficiency Classification": "🏆 Elite Production Grade"},
            {"Algorithmic Engine Module": "Rabin-Karp Rolling Hash Engine", "Time Complexity Metric": "O(n + m) Average Case Window", "Total Combined Compute Runtime": f"{rk_time:.4f} ms", "Efficiency Classification": "⚡ High Performance"},
            {"Algorithmic Engine Module": "Naive Brute-Force Matcher Iteration", "Time Complexity Metric": "O(n * m) Quadratic Fallback", "Total Combined Compute Runtime": f"{naive_time:.4f} ms", "Efficiency Classification": "⚠️ System Bottleneck Warning"}
        ])