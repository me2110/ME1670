from dwg3 import crop, full
V = 'lib/vb_dw.png'; FR = (40, 125, 215, 262)
print(full(V, 'images/vb_dwg_full.png'))
from PIL import Image
a = crop(V, FR, [(51.6, 187, 10, 9), (115, 249.6, 10, 9)], 400, '/tmp/b1.png'); b = crop(V, (215, 105, 335, 225), [(275, 115.4, 14, 9)], 400 * 120 // 137, '/tmp/b2.png')
A, B = Image.open('/tmp/b1.png'), Image.open('/tmp/b2.png'); c = Image.new('RGB', (A.width + B.width + 10, max(A.height, B.height)), 'white')
c.paste(A, (0, 0)); c.paste(B, (A.width + 10, 0)); c.save('images/vb_dwg_block.png', optimize=True); print(c.size)
print(crop(V, FR, [(70.1, 167, 22, 9), (115, 231, 22, 9), (115, 210.6, 26, 9)], 560, 'images/vb_dwg_v.png'))
print(crop(V, FR, [(198, 186.5, 22, 9), (185.9, 205, 10, 9), (163, 174, 19, 9)], 560, 'images/vb_dwg_side.png'))
