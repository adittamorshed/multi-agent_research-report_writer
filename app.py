import streamlit as st
from crewai import Crew, Process
from fpdf import FPDF
from agents import researcher, analyst, writer, editor
from tasks import research_task, analysis_task, write_task, edit_task

st.set_page_config(page_title="Multi-Agent Research Writer", page_icon="📝", layout="wide")

st.title("🤖 Multi-Agent Research & Report Writer")
st.caption("Ostad Capstone Demo | Powered by CrewAI & Gemini 2.5 Flash")

topic = st.text_input("Enter a research topic:", placeholder="e.g., Generative AI in Healthcare Diagnostics and Patient Care")

def create_pdf(text_content):
    """Safely converts Markdown output to standard PDF format."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Helvetica", size=10)
    
    clean_text = text_content.replace("#", "").replace("**", "").replace("*", "-")
    
    for line in clean_text.split("\n"):
        encoded_line = line.encode('latin-1', 'ignore').decode('latin-1')
        pdf.multi_cell(pdf.epw, 6, encoded_line)
        
    # Safe output conversion for Streamlit download
    out = pdf.output()
    return bytes(out) if isinstance(out, (bytearray, memoryview)) else out.encode('latin-1')

if st.button("🚀 Generate Executive Report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        status_box = st.status("🧠 Initializing Agents & Starting Pipeline...", expanded=True)
        final_report = None
        
        try:
            report_crew = Crew(
                agents=[researcher, analyst, writer, editor],
                tasks=[research_task, analysis_task, write_task, edit_task],
                max_rpm=10,  # Adjusted to match agents and prevent long stalls
                process=Process.sequential,
                verbose=True
            )
            
            status_box.write("🔍 **Agents Active:** Researching, Analyzing, Writing & Editing...")
            result = report_crew.kickoff(inputs={"topic": topic})
            final_report = result.raw
            
            status_box.update(label="✅ Agents completed all tasks!", state="complete", expanded=False)
            
        except Exception as e:
            status_box.update(label="❌ Pipeline Execution Error", state="error", expanded=True)
            st.error(f"Execution Error: {str(e)}")

        if final_report:
            st.success("Report Generation Complete!")
            st.markdown("### 📄 Final Executive Report")
            st.markdown(final_report)
            
            try:
                pdf_bytes = create_pdf(final_report)
                st.download_button(
                    label="📥 Download Report as PDF",
                    data=pdf_bytes,
                    file_name=f"Report_{topic.replace(' ', '_')}.pdf",
                    mime="application/pdf"
                )
            except Exception as pdf_err:
                st.warning(f"Could not render PDF file, but report is available above. Error: {str(pdf_err)}") 