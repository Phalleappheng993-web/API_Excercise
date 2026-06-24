from django.shortcuts import render

# Create your views here.
# reports/views.py

from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from students.models import Student
from academics.models import Grade
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

@login_required
def generate_transcript_pdf(request, student_id):
    # ទាញយកទិន្នន័យសិស្ស
    student = get_object_or_404(Student, pk=student_id)
    
    # បង្កើត HttpResponse ជាមួយនឹង PDF Header
    response = HttpResponse(content_type='application/pdf')
    response['content-disposition'] = f'attachment; filename="transcript_{student.student_id}.pdf"'

    # បង្កើត SimpleDocTemplate របស់ ReportLab
    doc = SimpleDocTemplate(response, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story = []
    
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#1A365D'),
        alignment=1, # Center
        spaceAfter=20
    )
    
    normal_style = styles['Normal']
    
    # បញ្ចូលចំណងជើង និងព័ត៌មានសិស្ស
    story.append(Paragraph("OFFICIAL ACADEMIC TRANSCRIPT", title_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph(f"<b>Student Name:</b> {student.user.get_full_name()}", normal_style))
    story.append(Paragraph(f"<b>Student ID:</b> {student.student_id}", normal_style))
    story.append(Paragraph(f"<b>Gender:</b> {student.get_gender_display()}", normal_style))
    story.append(Spacer(1, 20))

    # ទាញយកពិន្ទុរបស់សិស្ស
    grades = Grade.objects.filter(student=student)
    
    # រៀបចំទិន្នន័យដាក់ចូលក្នុង Table
    data = [['Subject Code', 'Subject Name', 'Term', 'Score']]
    total_score = 0
    count = 0
    
    for g in grades:
        data.append([g.subject.code, g.subject.name, g.term, str(g.score)])
        total_score += g.score
        count += 1

    # គណនាពិន្ទុមធ្យមភាគ (GPA/Average)
    average_score = total_score / count if count > 0 else 0
    data.append(['', '', 'Average Score:', f"{average_score:.2f}"])

    # បង្កើត និងដំឡើង Style ឱ្យ Table
    table = Table(data, colWidths=[100, 200, 120, 80])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2B6CB0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (1, 1), (1, -1), 'LEFT'), # ឈ្មោះមុខវិជ្ជាតម្រឹមខាងឆ្វេង
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('BACKGROUND', (0, 1), (-1, -2), colors.HexColor('#F7FAFC')),
        ('GRID', (0, 0), (-1, -2), 1, colors.HexColor('#E2E8F0')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('LINEABOVE', (2, -1), (3, -1), 1.5, colors.HexColor('#1A365D')),
    ]))
    
    story.append(table)
    
    # Build PDF
    doc.build(story)
    return response