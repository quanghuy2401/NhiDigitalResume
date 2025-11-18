from pathlib import Path

import streamlit as st
from PIL import Image


# ----- Path settings

current_dir = Path(__file__).parent if "__file__" in locals() else Path.cwd()
css_file = current_dir / "styles" / "main.css"
resume_file = current_dir / "sources" / "1.pdf"
profile_pic = current_dir / "sources" / "profile-pic.png"


# ----- general settings

Page_title = "Digital Resume | Helen Vo"
Name = "Helen Vo"

Description = "PHARMACY ASSISTANT , MEDICAL ASSISTANT , CHEMISTRY TEACHING ASSISTANT"

Email = "vonguyendungnhi@gmail.com"

Social_media = {
    "Instagram" :"https://www.instagram.com/_di.hl_/",
    "LinkedIn" : "https://www.linkedin.com/in/nhi-vo-7430a6237/", 
    "FaceBook" : "https://www.facebook.com/dung.nhi.864326",
}

Projects = {
    "Conduct several laboratory research: LDH of Lactobacillus Crispatus, Genes of Lactobacillus species, Enzyme Kinetics, Protein Analysis"
    "Independently doing science project under mentorship of specialized professor: Antiviral Nucleosides ( 03/2022 - 06/2022)"
    "Handle complex materials"
    "Perform complex procedures: Protein purification, SDS-PAGE, PCR, gDNA isolation from E.Coli, Analyze sanger sequence, NMR, Gel electrophoresis, Column Chromatography"
    "Adept at using science tools and software (Pymol, Galaxy, Mestranova,...)"

}


st.set_page_config(page_title= Page_title, page_icon= None)



# ----- Load CSS PDF and Profile picture

with open(css_file) as f:
    st.markdown("<style>{}</style>".format(f.read()), unsafe_allow_html=True)

with open(resume_file, "rb") as pdf_file:
    PDFbyte = pdf_file.read()


# HERO SECTION 
col1, col2 = st.columns(2, gap="small")

with col1:
    st.image(profile_pic, width=300)

    st.markdown(
        """
        <div style='display:flex; align-items:left; justify-content:left; gap:25px; margin-top:10px; white-space:nowrap;'>
            <span style='font-size:14px;'>📍 Auburn, WA 98001</span>
            <span style='font-size:14px;'>📞 (206) 928-4217</span>
            <span style='font-size:14px;'>✉️ vongyuendungnhi@gmail.com</span>
        </div>
        """,
        unsafe_allow_html=True
    )




with col2:
    st.title(Name)
    st.write(Description)
    st.download_button(
        label=" Download Resume",
        data= PDFbyte,
        file_name=resume_file.name,
        mime="application/octet-stream",
    )

# --- SUMMARY 

st.subheader("Summary")
st.write(
    """
        Successfully graduating from Seattle University with Bachelor's degree in
        Biochemistry with broaden knowledge about laboratory skills, Protocol, and
        research development. Highly accomplished in conducting laboratory
        procedures and proposing research about medicines. Capable of handling
        complex situations and approaching multidisciplinary fields. Ability to
        adapt changes and new skills. Seeking for OPT relating to medical or
laboratory field.
    """
)


#---- SOCIAL MEDIA LINKS

cols = st.columns(len(Social_media))

for index, (platform , link ) in enumerate ( Social_media.items()):
    cols[index].write(f"[{platform}]({link})", unsafe_allow_html= True)


# --- CERTIFICATIONS ----


