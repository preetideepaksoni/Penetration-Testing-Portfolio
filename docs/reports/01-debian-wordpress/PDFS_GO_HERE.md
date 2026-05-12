# 📄 Place the original PDFs in this folder

Copy your two Spanish PDFs into this directory with the exact filenames below
(this matches the links in the parent README and engagement summary):

| Filename | Source |
|---|---|
| `technical-report-ES.pdf` | Your `Final Project-técnica.pdf` (renamed) |
| `executive-report-ES.pdf` | Your `Proyecto Final-ejecutiva.pdf` (renamed) |

Once both PDFs are in place, you can delete this `PDFS_GO_HERE.md` file.

## Quick commands

**Windows PowerShell:**
```powershell
Copy-Item "C:\path\to\Final Project-técnica.pdf" `
  "C:\Users\Usuario\Downloads\Penetration-Testing-Portfolio\docs\reports\01-debian-wordpress\technical-report-ES.pdf"

Copy-Item "C:\path\to\Proyecto Final-ejecutiva.pdf" `
  "C:\Users\Usuario\Downloads\Penetration-Testing-Portfolio\docs\reports\01-debian-wordpress\executive-report-ES.pdf"
```

(Repeat for `02-aquacero-ubuntu` — same filenames, different folder, if you'd like a separate PDF per engagement.
If both engagements live in the same PDFs, you can place a copy of the same files in both folders.)
