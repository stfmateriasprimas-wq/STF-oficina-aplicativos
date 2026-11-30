# -*- coding: utf-8 -*-
"""
STF GROUP · Compilador Oficial del Manual de Operaciones & Ingeniería en PDF
Genera el documento corporativo en HTML de alta fidelidad y compila el archivo
'assets/manual/Manual_Oficial_STF_Aplicativos.pdf' utilizando Chrome Headless.
"""

import os
import subprocess
import shutil
import time

def build_pdf():
    from generate_manual_html import html_content
    
    html_path = os.path.abspath("manual_document.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        chrome_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    temp_pdf = os.path.join(os.environ.get("TEMP", "."), "Manual_Oficial_STF_Aplicativos_temp.pdf")
    final_pdf = os.path.abspath(r"assets\manual\Manual_Oficial_STF_Aplicativos.pdf")
    
    if os.path.exists(temp_pdf):
        try: os.remove(temp_pdf)
        except Exception: pass
    
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    print(f"Compilando PDF desde {url}...")
    
    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={temp_pdf}",
        url
    ]
    
    subprocess.run(cmd, capture_output=True)
    time.sleep(2)
    
    if os.path.exists(temp_pdf) and os.path.getsize(temp_pdf) > 0:
        shutil.copy2(temp_pdf, final_pdf)
        size_mb = os.path.getsize(final_pdf) / (1024 * 1024)
        print(f"✓ Manual Oficial generado exitosamente: {final_pdf} ({size_mb:.2f} MB)")
        try:
            os.remove(temp_pdf)
            os.remove(html_path)
        except Exception: pass
        return True
    else:
        print("Error: No se pudo compilar el archivo PDF.")
        return False

if __name__ == "__main__":
    build_pdf()
