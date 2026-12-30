#!/usr/bin/env python3
"""ایڈمن مددگار: فائل کا sha256/size نکال کر manifest انٹری بنا دیتا ہے۔
استعمال:
  python3 admin_publish_helper.py slip 2027-01-RC6177.txt 2027 1 RC6177
  python3 admin_publish_helper.py form my-form.docx
پھر بنی ہوئی انٹری manifest.json میں شامل کر کے commit کر دیں۔"""
import hashlib, json, os, sys, datetime
kind, path = sys.argv[1], sys.argv[2]
data = open(path, "rb").read()
sha = hashlib.sha256(data).hexdigest(); size = len(data)
name = os.path.basename(path); today = datetime.date.today().isoformat()
if kind == "slip":
    year, month, rc = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    entry = {"id": f"{year}-{month:02d}-{rc.lower()}", "file": f"slips/{name}",
             "year": year, "month": month, "rc": rc,
             "labelUr": f"اجتماعی سلپ {rc} — {month}/{year}",
             "sha256": sha, "size": size, "added": today}
else:
    entry = {"id": os.path.splitext(name)[0].lower(), "file": f"forms/{name}",
             "titleUr": "فارم کا اردو عنوان یہاں لکھیں", "titleEn": "Form title",
             "categoryUr": "ایڈمن شامل کردہ", "provenance": "ایڈمن شامل کردہ",
             "version": 1, "sha256": sha, "size": size, "added": today}
print(json.dumps(entry, ensure_ascii=False, indent=2))
