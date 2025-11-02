
import os
from gtts import gTTS
from pydub.generators import Sine
from pydub import AudioSegment
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import zipfile

# ====== 1. Kịch bản gốc (voice script) ======
voice_text = """Cuối tuần thêm niềm vui – cùng Agribank nhận ưu đãi rộn ràng!
Chỉ với thẻ Agribank JCB, bạn có thể tận hưởng ưu đãi hấp dẫn vào mỗi cuối tuần!
Tận hưởng giảm giá đến 30%, hoặc ưu đãi đến 1 triệu đồng tại các thương hiệu bạn yêu thích:
Trung Nguyên Legend, Koi Thé, Nitori, AEON eShop, PNJ, Pandora...
Chương trình áp dụng vào Thứ 7 và Chủ nhật, từ ngày 13/09/2025 đến 31/03/2026 – dành riêng cho chủ thẻ Agribank JCB.
Agribank – đồng hành cùng bạn, tận hưởng trọn vẹn cuối tuần hạnh phúc!
"""

# ====== 2. Tạo voice (AI nữ miền Nam) ======
tts = gTTS(text=voice_text, lang='vi')
voice_path = "Voice_Agribank_HappyWeekend.mp3"
tts.save(voice_path)

# ====== 3. Tạo nhạc nền cơ bản ======
music = AudioSegment.silent(duration=60000)
tone = Sine(440).to_audio_segment(duration=60000).apply_gain(-10)
music = music.overlay(tone)
music_path = "Music_Agribank_Theme.mp3"
music.export(music_path, format="mp3")

# ====== 4. Storyboard PDF ======
story_pdf = "Storyboard_Agribank.pdf"
c = canvas.Canvas(story_pdf, pagesize=A4)
c.setFont("Helvetica-Bold", 14)
c.drawString(100, 800, "STORYBOARD - Happy Weekend cùng Agribank (60s)")
c.setFont("Helvetica", 11)
lines = [
"0-5s: Logo Agribank, nền đỏ-vàng, hiệu ứng sáng dần.",
"6-15s: Thẻ Agribank JCB + icon mua sắm, cà phê, túi quà.",
"16-35s: Các thương hiệu: Trung Nguyên, Koi Thé, Nitori, AEON eShop, PNJ, Pandora.",
"36-50s: Người dùng quẹt thẻ, chữ 'Thứ 7 & Chủ nhật hạnh phúc cùng Agribank'.",
"51-60s: Logo + tagline: 'Happy Weekend cùng Agribank – Ưu đãi rộn ràng, cuối tuần trọn vẹn!'."
]
y = 770
for line in lines:
    c.drawString(100, y, line)
    y -= 20
c.save()

# ====== 5. Hướng dẫn PDF ======
guide_pdf = "HuongDan_GhepVideo.pdf"
c = canvas.Canvas(guide_pdf, pagesize=A4)
c.setFont("Helvetica-Bold", 14)
c.drawString(100, 800, "HƯỚNG DẪN GHÉP VIDEO AGRIBANK HAPPY WEEKEND")
c.setFont("Helvetica", 11)
steps = [
"1. Mở Canva hoặc CapCut → tạo video 1920x1080.",
"2. Nền đỏ (#800000), điểm nhấn vàng (#D4AF37).",
"3. Tải file Voice_Agribank_HappyWeekend.mp3 và Music_Agribank_Theme.mp3.",
"4. Chèn voice trùng storyboard, giảm nhạc nền còn 35%.",
"5. Thêm logo Agribank watermark góc dưới phải.",
"6. Xuất MP4 60s – đăng Facebook Ads với tiêu đề:",
"   'Ưu đãi cuối tuần cực hấp dẫn cùng Agribank!'"
]
y = 770
for step in steps:
    c.drawString(100, y, step)
    y -= 20
c.save()

# ====== 6. Gom tất cả file vào ZIP ======
zip_filename = "Agribank_HappyWeekend_60s.zip"
with zipfile.ZipFile(zip_filename, "w") as zipf:
    zipf.write(voice_path)
    zipf.write(music_path)
    zipf.write(story_pdf)
    zipf.write(guide_pdf)
    if os.path.exists("logo-agribank.png"):
        zipf.write("logo-agribank.png")

print(f"Gói file '{zip_filename}' đã được tạo thành công!")
