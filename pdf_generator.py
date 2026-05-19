from fpdf import FPDF


def create_pdf(plan):

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Weekly Meal Plan", ln=True)

    for day, meals in plan.items():

        pdf.cell(200, 10, txt=day, ln=True)

        for meal, item in meals.items():
            pdf.cell(200, 8, txt=f"{meal}: {item}", ln=True)

    file_path = "meal_plan.pdf"

    pdf.output(file_path)

    return file_path