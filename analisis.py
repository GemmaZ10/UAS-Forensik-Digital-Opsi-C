from pathlib import Path
import hashlib, json, sqlite3, struct, zlib
from datetime import datetime, timedelta, timezone
root=Path(__file__).resolve().parent
ev=root/"salinan_kerja"
print("=== INTEGRITAS ===")
manifest=json.loads((root/"hash_asli.json").read_text(encoding="utf-8"))
for entry in manifest:
    b=(ev/entry["file"]).read_bytes()
    ok=hashlib.md5(b).hexdigest()==entry["md5"] and hashlib.sha256(b).hexdigest()==entry["sha256"]
    print(entry["file"], "COCOK" if ok else "BERBEDA", hashlib.sha256(b).hexdigest())
print("\n=== HEADER EMAIL ===")
print((ev/"email.eml").read_text(encoding="utf-8").split("\n\n",1)[0])
print("\n=== HISTORY ===")
epoch=datetime(1601,1,1,tzinfo=timezone.utc)
with sqlite3.connect((ev/"History").as_uri()+"?mode=ro",uri=True) as c:
    for url,t in c.execute("SELECT url,last_visit_time FROM urls ORDER BY last_visit_time"):
        print(epoch+timedelta(microseconds=t),url)
print("\n=== PESAN LSB ===")
# Decoder khusus PNG RGB 8-bit tanpa filter yang dibuat untuk latihan ini.
b=(ev/"lampiran.png").read_bytes()
pos=8; compressed=b""; width=height=0
while pos<len(b):
    size=struct.unpack(">I",b[pos:pos+4])[0]; tag=b[pos+4:pos+8]; data=b[pos+8:pos+8+size]
    if tag==b"IHDR": width,height,depth,color,*_=struct.unpack(">IIBBBBB",data)
    if tag==b"IDAT": compressed+=data
    pos+=size+12
if depth!=8 or color!=2: raise ValueError("Format PNG tidak didukung")
raw=zlib.decompress(compressed); pixels=bytearray()
stride=width*3+1
for y in range(height):
    row=raw[y*stride:(y+1)*stride]
    if row[0]!=0: raise ValueError("Filter PNG tidak didukung")
    pixels.extend(row[1:])
bits=[p&1 for p in pixels]
decoded=bytes(sum(bits[i+j]<<(7-j) for j in range(8)) for i in range(0,len(bits)-7,8))
length=struct.unpack(">I",decoded[:4])[0]
print(decoded[4:4+length].decode("utf-8"))
print("\n=== METADATA SIMULASI ===")
print((ev/"metadata_simulasi.json").read_text(encoding="utf-8"))
