# Paste code here
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def create_pdf_report():

    pdf = SimpleDocTemplate(
        "report/Iris_Executive_Report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Iris Flower Classification",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            "Executive Summary",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            "This project applies Machine Learning techniques to classify Iris flower species and generate biological insights from floral measurements.",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    content.append(
        Paragraph(
            "Key Findings",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            "- Petal Length is the strongest predictor.<br/>"
            "- Petal Width is the second strongest predictor.<br/>"
            "- Setosa is clearly distinguishable from other species.<br/>"
            "- Versicolor and Virginica exhibit overlap.",
            styles["BodyText"]
        )
    )

    pdf.build(content)

    print(
        "Executive PDF Report Generated."
    )