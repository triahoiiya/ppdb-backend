import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings


def send_email(to_email: str, subject: str, body: str, html_body: str = None):
    """
    Mengirim email menggunakan SMTP Gmail
    
    Args:
        to_email: Email tujuan
        subject: Subject email
        body: Isi email (plain text)
        html_body: Isi email (HTML) - optional
    
    Returns:
        bool: True jika berhasil, False jika gagal
    """
    try:
        # Buat message
        msg = MIMEMultipart('alternative')
        msg['From'] = f"{settings.SMTP_FROM_NAME} <{settings.SMTP_FROM_EMAIL}>"
        msg['To'] = to_email
        msg['Subject'] = subject
        
        # Attach plain text
        part1 = MIMEText(body, 'plain')
        msg.attach(part1)
        
        # Attach HTML jika ada
        if html_body:
            part2 = MIMEText(html_body, 'html')
            msg.attach(part2)
        
        # Koneksi ke SMTP server
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()  # Enable TLS
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(msg)
        
        print(f"✅ Email berhasil dikirim ke {to_email}")
        return True
        
    except Exception as e:
        print(f"❌ Gagal mengirim email: {str(e)}")
        return False


def send_reply_email(to_email: str, to_name: str, reply_message: str, original_message: str = None):
    """
    Mengirim balasan email ke pengirim pesan kontak
    
    Args:
        to_email: Email penerima
        to_name: Nama penerima
        reply_message: Isi balasan dari admin
        original_message: Pesan asli dari pengirim (optional)
    
    Returns:
        bool: True jika berhasil
    """
    subject = "Balasan dari PPDB SDN 02 Simpang Kapuak"
    
    # Plain text body
    body = f"""
Halo {to_name},

Terima kasih telah menghubungi kami. Berikut balasan dari tim PPDB SDN 02 Simpang Kapuak:

{reply_message}

---
Salam hangat,
Tim PPDB SDN 02 Simpang Kapuak
Email: {settings.SMTP_FROM_EMAIL}
"""
    
    # HTML body
    html_body = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .header {{ background: #2563eb; color: white; padding: 20px; border-radius: 8px 8px 0 0; }}
        .content {{ background: #f9fafb; padding: 30px; border: 1px solid #e5e7eb; }}
        .reply {{ background: white; padding: 20px; border-left: 4px solid #2563eb; margin: 20px 0; }}
        .footer {{ background: #f3f4f6; padding: 15px; text-align: center; font-size: 12px; color: #6b7280; border-radius: 0 0 8px 8px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h2 style="margin: 0;">PPDB SDN 02 Simpang Kapuak</h2>
        </div>
        <div class="content">
            <p>Halo <strong>{to_name}</strong>,</p>
            <p>Terima kasih telah menghubungi kami. Berikut balasan dari tim PPDB SDN 02 Simpang Kapuak:</p>
            
            <div class="reply">
                {reply_message.replace(chr(10), '<br>')}
            </div>
"""
    
    if original_message:
        html_body += f"""
            <p style="margin-top: 30px; color: #6b7280; font-size: 14px;">
                <strong>Pesan Anda:</strong><br>
                <em>{original_message.replace(chr(10), '<br>')}</em>
            </p>
"""
    
    html_body += """
        </div>
        <div class="footer">
            <p style="margin: 5px 0;">Salam hangat,<br><strong>Tim PPDB SDN 02 Simpang Kapuak</strong></p>
            <p style="margin: 5px 0;">Email: """ + settings.SMTP_FROM_EMAIL + """</p>
        </div>
    </div>
</body>
</html>
"""
    
    return send_email(to_email, subject, body, html_body)
