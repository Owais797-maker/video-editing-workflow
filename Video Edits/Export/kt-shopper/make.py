import sys, qrcode, qrcode.image.svg, io, pathlib, subprocess
D = pathlib.Path(__file__).parent
FB = sys.argv[1] if len(sys.argv) > 1 else "https://www.facebook.com/animalhealthkhi"
q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(FB); q.make()
buf = io.BytesIO(); q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(buf)
svg = buf.getvalue().decode(); svg = svg[svg.index('<svg'):]
def qr(u):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(u); q.make()
    b = io.BytesIO(); q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(b); t = b.getvalue().decode(); return t[t.index('<svg'):]
fbtxt = FB.replace("https://", "").replace("www.", "").rstrip("/")
for side, tpl in [("urdu", "shopper.tpl.html"), ("english", "shopper-en.tpl.html"), ("urdu-red", "shopper-red.tpl.html"), ("english-red", "shopper-en-red.tpl.html"), ("minimal", "shopper-min.tpl.html"), ("logo", "shopper-logo.tpl.html"), ("theme", "shopper-post.tpl.html"), ("theme-en", "shopper-post-en.tpl.html")]:
    (D / f"shopper-{side}.html").write_text((D / tpl).read_text().replace("{{QR}}", svg).replace("{{FB}}", fbtxt).replace("{{QRTT}}", qr("https://www.tiktok.com/@ktvet1")).replace("{{QRFB}}", qr(FB)))
    subprocess.run(["node", str(D / "render.js"), str(D), side], check=True)
