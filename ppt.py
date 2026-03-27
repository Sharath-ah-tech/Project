from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor


def create_ppt():
    prs = Presentation()

    # --- Helper Functions ---
    def add_title_slide(prs, title, subtitle, footer):
        slide_layout = prs.slide_layouts[0]  # Title Slide
        slide = prs.slides.add_slide(slide_layout)
        slide.shapes.title.text = title
        slide.placeholders[1].text = subtitle

        # Add Footer
        left = Inches(0.5)
        top = Inches(7.0)
        width = Inches(9.0)
        height = Inches(0.5)
        textbox = slide.shapes.add_textbox(left, top, width, height)
        tf = textbox.text_frame
        tf.text = footer
        p = tf.paragraphs[0]
        p.font.size = Pt(10)
        p.font.color.rgb = RGBColor(100, 100, 100)
        p.alignment = PP_ALIGN.CENTER

    def add_bullet_slide(prs, title, bullets):
        slide_layout = prs.slide_layouts[1]  # Title and Content
        slide = prs.slides.add_slide(slide_layout)
        slide.shapes.title.text = title
        body = slide.placeholders[1].text_frame
        body.clear()
        for bullet in bullets:
            p = body.add_paragraph()
            p.text = bullet
            p.level = 0

    def add_two_column_slide(prs, title, left_header, left_text, right_header, right_text):
        slide_layout = prs.slide_layouts[
            5]  # Two Content (or Title Only if 5 not available, adjusting to 1 usually safer for generic)
        # Using Title Only (6) to manually place textboxes for better control
        slide_layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(slide_layout)
        slide.shapes.title.text = title

        # Left Column
        left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(4.5), Inches(5))
        ltf = left_box.text_frame
        ltf.word_wrap = True
        p = ltf.add_paragraph()
        p.text = left_header
        p.font.bold = True
        p.font.size = Pt(14)
        for item in left_text:
            p = ltf.add_paragraph()
            p.text = item
            p.level = 0
            p.font.size = Pt(11)

        # Right Column
        right_box = slide.shapes.add_textbox(Inches(5.0), Inches(1.5), Inches(4.5), Inches(5))
        rtf = right_box.text_frame
        rtf.word_wrap = True
        p = rtf.add_paragraph()
        p.text = right_header
        p.font.bold = True
        p.font.size = Pt(14)
        for item in right_text:
            p = rtf.add_paragraph()
            p.text = item
            p.level = 0
            p.font.size = Pt(11)

    # --- Slide 1 ---
    add_title_slide(prs, "CODEPERFECT AUDITOR", "Agentic AI for Medical Coding Accuracy",
                    "ICD-10 & CPT Validation | Revenue Integrity & Compliance")

    # --- Slide 2 ---
    add_bullet_slide(prs, "Problem Statement", [
        "Medical coding is manual and error-prone.",
        "Missed diagnoses lead to revenue loss.",
        "Incorrect coding increases audit risk.",
        "No real-time validation before claim submission."
    ])

    # --- Slide 3 ---
    add_bullet_slide(prs, "Target Segment / Market Size", [
        "Hospitals and healthcare providers to conduct safe and accurate medical coding.",
        "The solutions of AI Auditing Services also enable a secure environment for billing compliance.",
        "Organizations to manage revenue cycles remotely.",
        "It’s projected that the adoption of AI in healthcare compliance will grow significantly in the coming years."
    ])

    # --- Slide 4 ---
    add_bullet_slide(prs, "SOLUTION / IDEA IN A NUTSHELL", [
        "In this proposed model, we present a methodology to eliminate manual errors and ensure revenue integrity by developing a comprehensive agentic AI system.",
        "The system reads unstructured clinical notes automatically and validates ICD-10 and CPT codes.",
        "Provides sentence-level justification for corrections to aid human auditors."
    ])

    # --- Slide 5 ---
    add_bullet_slide(prs, "System Overview", [
        "Initially, the model will ingest clinical notes from EHR systems using data pipelines.",
        "Later, AI agents will extract diagnoses and procedures using Natural Language Processing.",
        "Every human-entered code will be cross-verified against the AI-generated standard.",
        "If any discrepancy is detected, an alert will be raised with supporting evidence before billing submission."
    ])

    # --- Slide 6 ---
    add_bullet_slide(prs, "OverFlow Mechanism", [
        "Clinical documents flow into the AI system for processing.",
        "Coding Logic Agent generates standard codes based on clinical text.",
        "Auditor Agent compares human codes with AI-generated codes.",
        "Alerts are raised with supporting evidence if a mismatch is found."
    ])

    # --- Slide 7 ---
    add_two_column_slide(prs, "Comparison Chart",
                         "1. Accuracy Improvement",
                         ["AI-assisted coding reduces human error significantly.",
                          "This feature helps ensure higher specificity in ICD-10 coding."],
                         "Implementation",
                         ["The model is trained on vast medical datasets to predict precise codes.",
                          "Using NLP, the system understands clinical context better than manual checks."])

    # --- Slide 8 ---
    add_two_column_slide(prs, "1. Clinical Reader Agent",
                         "Feature Description",
                         ["Reads unstructured surgical and discharge notes.",
                          "Extracts diagnoses, procedures, and comorbidities."],
                         "Implementation",
                         ["NLP-based medical entity recognition is used to process text.",
                          "Converts free-text into structured clinical data for analysis."])

    # Save
    prs.save('CodePerfect_Auditor.pptx')
    print("Presentation created successfully: CodePerfect_Auditor.pptx")


if __name__ == "__main__":
    create_ppt()