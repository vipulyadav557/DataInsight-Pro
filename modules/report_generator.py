from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from modules.data_analysis import dataset_summary, descriptive_statistics

def generate_pdf_report(df, output_path, dataset_name="Dataset", chart_paths=None):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(output_path), pagesize=A4)
    styles = getSampleStyleSheet()
    story = [Paragraph("DataInsight Pro - Data Analysis Report", styles["Title"]),
             Paragraph(f"Dataset: {dataset_name}", styles["Heading2"]), Spacer(1, 12)]
    summary = dataset_summary(df)
    rows = [["Metric", "Value"]] + [[k.replace("_", " ").title(), str(v)] for k, v in summary.items()]
    table = Table(rows, hAlign="LEFT")
    table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#2563eb")),
                               ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                               ("GRID", (0,0), (-1,-1), .4, colors.grey),
                               ("PADDING", (0,0), (-1,-1), 6)]))
    story += [table, Spacer(1, 14), Paragraph("Descriptive Statistics", styles["Heading2"])]
    stats = descriptive_statistics(df).reset_index().fillna("").astype(str)
    data = [stats.columns.tolist()] + stats.head(18).values.tolist()
    stat_table = Table(data, repeatRows=1)
    stat_table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#dbeafe")),
                                    ("GRID",(0,0),(-1,-1),.3,colors.grey),("FONTSIZE",(0,0),(-1,-1),7),
                                    ("VALIGN",(0,0),(-1,-1),"TOP")]))
    story += [stat_table, Spacer(1, 12)]
    for chart in (chart_paths or []):
        if Path(chart).exists():
            story += [Image(str(chart), width=460, height=270), Spacer(1, 10)]
    doc.build(story)
    return output_path
