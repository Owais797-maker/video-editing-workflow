import sys, qrcode, qrcode.image.svg, io, pathlib
D = pathlib.Path(__file__).parent
FB = sys.argv[1] if len(sys.argv) > 1 else "https://animalhealth.pk"
q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(FB); q.make()
buf = io.BytesIO(); q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(buf)
svg = buf.getvalue().decode(); svg = svg[svg.index('<svg'):]
fbtxt = FB.replace("https://", "").replace("www.", "").rstrip("/")
html = (D / "shopper.tpl.html").read_text().replace("{{QR}}", svg).replace("{{FB}}", fbtxt)
(D / "shopper.html").write_text(html)
import subprocess
subprocess.run(["node", str(D / "render.js"), str(D)], check=True)
