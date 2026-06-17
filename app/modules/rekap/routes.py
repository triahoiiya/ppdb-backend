"""
Routes untuk rekap data pendaftar dan siswa diterima
- GET /rekap/pendaftar       → semua pendaftar
- GET /rekap/diterima        → siswa diterima (verified)
- GET /rekap/export/excel    → export Excel
- GET /rekap/export/pdf      → export PDF
"""
from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.session import get_db
from typing import Optional
import io
from datetime import datetime

router = APIRouter()

# ── Helper: ambil data ────────────────────────────────────────────────────

def get_data(db: Session, status: Optional[str] = None, tahun_ajaran: Optional[str] = None):
    q = """
        SELECT
            s.id,
            s.nik,
            s.nama_lengkap,
            s.jenis_kelamin,
            s.agama,
            s.tempat_lahir,
            s.tanggal_lahir,
            p.nomor_pendaftaran,
            p.tahun_ajaran,
            p.tanggal_daftar,
            p.status,
            p.verified_at,
            a.kabupaten,
            a.provinsi,
            a.jarak_km
        FROM siswa s
        INNER JOIN pendaftaran p ON s.id = p.id_siswa
        LEFT JOIN alamat a ON s.id = a.id_siswa
        WHERE 1=1
    """
    params = {}
    if status:
        q += " AND p.status = :status"
        params['status'] = status
    if tahun_ajaran:
        q += " AND p.tahun_ajaran = :tahun_ajaran"
        params['tahun_ajaran'] = tahun_ajaran
    q += " ORDER BY p.tanggal_daftar DESC"
    rows = db.execute(text(q), params).fetchall()
    result = []
    for i, r in enumerate(rows, 1):
        result.append({
            "no": i,
            "id": r[0],
            "nik": r[1] or "-",
            "nama_lengkap": r[2] or "-",
            "jenis_kelamin": "Laki-laki" if r[3] == "L" else "Perempuan",
            "agama": r[4] or "-",
            "tempat_lahir": r[5] or "-",
            "tanggal_lahir": str(r[6]) if r[6] else "-",
            "nomor_pendaftaran": r[7] or "-",
            "tahun_ajaran": r[8] or "-",
            "tanggal_daftar": str(r[9])[:10] if r[9] else "-",
            "status": r[10] or "-",
            "tanggal_verifikasi": str(r[11])[:10] if r[11] else "-",
            "kabupaten": r[12] or "-",
            "provinsi": r[13] or "-",
            "jarak_km": f"{float(r[14]):.1f} km" if r[14] else "-",
        })
    return result

# ── Endpoints JSON ────────────────────────────────────────────────────────

@router.get("/pendaftar")
def rekap_pendaftar(
    tahun_ajaran: Optional[str] = None,
    db: Session = Depends(get_db)
):
    data = get_data(db, tahun_ajaran=tahun_ajaran)
    return {
        "total": len(data),
        "tahun_ajaran": tahun_ajaran,
        "data": data
    }

@router.get("/diterima")
def rekap_diterima(
    tahun_ajaran: Optional[str] = None,
    db: Session = Depends(get_db)
):
    data = get_data(db, status="verified", tahun_ajaran=tahun_ajaran)
    return {
        "total": len(data),
        "tahun_ajaran": tahun_ajaran,
        "data": data
    }

# ── Export Excel ──────────────────────────────────────────────────────────

@router.get("/export/excel")
def export_excel(
    tipe: str = Query("semua", description="semua | diterima"),
    tahun_ajaran: Optional[str] = None,
    db: Session = Depends(get_db)
):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

    status = "verified" if tipe == "diterima" else None
    data = get_data(db, status=status, tahun_ajaran=tahun_ajaran)

    wb = openpyxl.Workbook()
    ws = wb.active
    judul = "Rekap Siswa Diterima" if tipe == "diterima" else "Rekap Semua Pendaftar"
    ws.title = judul[:31]

    # Judul
    ws.merge_cells("A1:N1")
    ws["A1"] = judul.upper()
    ws["A1"].font = Font(bold=True, size=14)
    ws["A1"].alignment = Alignment(horizontal="center")

    ws.merge_cells("A2:N2")
    ws["A2"] = f"Tahun Ajaran: {tahun_ajaran or 'Semua'} | Dicetak: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    ws["A2"].alignment = Alignment(horizontal="center")
    ws["A2"].font = Font(size=10, italic=True)

    # Header
    headers = ["No", "Nomor Daftar", "NIK", "Nama Lengkap", "L/P", "Agama",
               "Tempat Lahir", "Tgl Lahir", "Kabupaten", "Provinsi",
               "Tgl Daftar", "Status", "Tgl Verifikasi", "Tahun Ajaran"]
    header_fill = PatternFill("solid", fgColor="0B1929")
    thin = Side(style="thin")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for col, h in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col, value=h)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border

    # Data
    for row_idx, row in enumerate(data, 5):
        vals = [
            row["no"], row["nomor_pendaftaran"], row["nik"], row["nama_lengkap"],
            row["jenis_kelamin"], row["agama"], row["tempat_lahir"], row["tanggal_lahir"],
            row["kabupaten"], row["provinsi"], row["tanggal_daftar"],
            row["status"].upper(), row["tanggal_verifikasi"], row["tahun_ajaran"]
        ]
        fill = PatternFill("solid", fgColor="F0F4F8") if row_idx % 2 == 0 else None
        for col_idx, val in enumerate(vals, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.border = border
            cell.alignment = Alignment(vertical="center")
            if fill:
                cell.fill = fill

    # Auto width
    col_widths = [5, 18, 18, 28, 12, 12, 16, 12, 18, 16, 12, 12, 14, 12]
    for i, w in enumerate(col_widths, 1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w

    ws.row_dimensions[4].height = 20

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)

    filename = f"rekap_{tipe}_{(tahun_ajaran or 'semua').replace('/', '-')}.xlsx"
    return StreamingResponse(
        buf,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

# ── Export PDF ────────────────────────────────────────────────────────────

@router.get("/export/pdf")
def export_pdf(
    tipe: str = Query("semua", description="semua | diterima"),
    tahun_ajaran: Optional[str] = None,
    db: Session = Depends(get_db)
):
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib import colors
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT

    status = "verified" if tipe == "diterima" else None
    data = get_data(db, status=status, tahun_ajaran=tahun_ajaran)

    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=landscape(A4),
                            leftMargin=1.5*cm, rightMargin=1.5*cm,
                            topMargin=1.5*cm, bottomMargin=1.5*cm)

    styles = getSampleStyleSheet()
    judul_txt = "REKAP SISWA DITERIMA" if tipe == "diterima" else "REKAP SEMUA PENDAFTAR"
    navy = colors.HexColor("#0B1929")
    gold = colors.HexColor("#C8A554")

    title_style = ParagraphStyle("title", fontSize=14, fontName="Helvetica-Bold",
                                  alignment=TA_CENTER, textColor=navy, spaceAfter=4)
    sub_style = ParagraphStyle("sub", fontSize=9, fontName="Helvetica",
                                alignment=TA_CENTER, textColor=colors.grey, spaceAfter=12)

    elements = [
        Paragraph(judul_txt, title_style),
        Paragraph(f"Tahun Ajaran: {tahun_ajaran or 'Semua'} &nbsp;|&nbsp; Total: {len(data)} siswa &nbsp;|&nbsp; Dicetak: {datetime.now().strftime('%d/%m/%Y %H:%M')}", sub_style),
        Spacer(1, 0.3*cm),
    ]

    # Table header
    col_headers = ["No", "Nomor Daftar", "NIK", "Nama Lengkap", "L/P",
                   "Tempat Lahir", "Tgl Lahir", "Kabupaten", "Tgl Daftar", "Status"]
    col_widths_pdf = [1*cm, 3.5*cm, 4*cm, 5*cm, 1.5*cm, 3.5*cm, 2.5*cm, 3.5*cm, 2.5*cm, 2.5*cm]

    table_data = [col_headers]
    for row in data:
        table_data.append([
            str(row["no"]),
            row["nomor_pendaftaran"],
            row["nik"],
            row["nama_lengkap"],
            "L" if row["jenis_kelamin"] == "Laki-laki" else "P",
            row["tempat_lahir"],
            row["tanggal_lahir"],
            row["kabupaten"],
            row["tanggal_daftar"],
            row["status"].upper(),
        ])

    table = Table(table_data, colWidths=col_widths_pdf, repeatRows=1)
    table.setStyle(TableStyle([
        # Header
        ("BACKGROUND", (0, 0), (-1, 0), navy),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F0F4F8")]),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 7.5),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCCC")),
        ("ROWHEIGHT", (0, 0), (-1, -1), 18),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    elements.append(table)

    doc.build(elements)
    buf.seek(0)

    filename = f"rekap_{tipe}_{(tahun_ajaran or 'semua').replace('/', '-')}.pdf"
    return StreamingResponse(
        buf,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
