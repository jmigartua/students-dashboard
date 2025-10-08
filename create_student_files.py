import os
import re
import unicodedata
import shutil

# --- CONFIGURATION ---
BASE_DIR = "students"
DEGREE_COLORS = {
    "Gradu Bikoitza": "#CF4446",
    "Ingeniaritza Elektronikoa": "#005f73",
    "Fisikako Gradua": "#4a4e69"
}

# --- COMPLETE STUDENT DATA ---
student_data = {
    "Gradu Bikoitza": [
        {"id": 1, "name": "ARRIAGA ARIZMENDI, JULEN", "nan": "79298781W", "email": "jarriaga010@ikasle.ehu.eus"},
        {"id": 2, "name": "GALLASTEGI VALENCIANO, DANEL", "nan": "72601594R", "email": "dgallastegi001@ikasle.ehu.eus"},
        {"id": 3, "name": "GALLEGO BEREZIARTUA, AITOR", "nan": "58064692L", "email": "agallego043@ikasle.ehu.eus"},
        {"id": 4, "name": "GUTIERREZ URIA, ASIER", "nan": "79054964P", "email": "agutierrez202@ikasle.ehu.eus"},
        {"id": 5, "name": "LAMIKIZ ARTETXE, ANNE", "nan": "72593262H", "email": "alamikiz003@ikasle.ehu.eus"},
        {"id": 6, "name": "LARREA ARNAIZ, UNAI", "nan": "79479553V", "email": "ularrea015@ikasle.ehu.eus"},
        {"id": 7, "name": "NUÑEZ FERNANDEZ, ALAIA", "nan": "73284566B", "email": "anunez077@ikasle.ehu.eus"},
        {"id": 8, "name": "QUINCOCES ORBEA, ENERITZ", "nan": "79423072R", "email": "equincoces001@ikasle.ehu.eus"},
        {"id": 9, "name": "SALAS PEREDA, HUGO", "nan": "79241412H", "email": "hsalas002@ikasle.ehu.eus"},
        {"id": 10, "name": "VIAN MENEZO, AIMAR", "nan": "79116567V", "email": "avian003@ikasle.ehu.eus"},
    ],
    "Ingeniaritza Elektronikoa": [
        {"id": 1, "name": "LEGARRETA VALLE, UNAX", "nan": "58009184X", "email": "ulegarreta003@ikasle.ehu.eus"},
    ],
    "Fisikako Gradua": [
        {"id": 1, "name": "ALBISU VILLANUEVA, BEÑAT", "nan": "73276404Z", "email": "balbisu001@ikasle.ehu.eus"},
        {"id": 2, "name": "ALONSO ODRIOZOLA, ANER", "nan": "34342533Z", "email": "aalonso268@ikasle.ehu.eus"},
        {"id": 3, "name": "ARBERAS LARRÍNAGA, BEÑAT", "nan": "44689592V", "email": "barberas002@ikasle.ehu.eus"},
        {"id": 4, "name": "ARRIAGA SAINZ-MAZA, GARAZI", "nan": "79296802R", "email": "garriaga002@ikasle.ehu.eus"},
        {"id": 5, "name": "BARRENETXEA SANTIAGO, MARKEL", "nan": "79183725S", "email": "mbarrenetxea008@ikasle.ehu.eus"},
        {"id": 6, "name": "BELASKO ITURBE, KUNTZE", "nan": "79172723F", "email": "kbelasko001@ikasle.ehu.eus"},
        {"id": 7, "name": "BELAUSTEGI EIZAGIRRE, UGAITZ", "nan": "79401777G", "email": "ubelaustegi002@ikasle.ehu.eus"},
        {"id": 8, "name": "BILBAO ESCOBAR, XABIER", "nan": "20981245R", "email": "xbilbao015@ikasle.ehu.eus"},
        {"id": 9, "name": "BIRDU URSACHI, IULIA", "nan": "79495014E", "email": "ibirdu001@ikasle.ehu.eus"},
        {"id": 10, "name": "BLANCO ARRIZABALAGA, IKER", "nan": "72597020G", "email": "iblanco049@ikasle.ehu.eus"},
        {"id": 11, "name": "CALVO BERGAZ, ANE YU", "nan": "58009122V", "email": "acalvo094@ikasle.ehu.eus"},
        {"id": 12, "name": "CARRASCO GUERRERO, GONZALO", "nan": "79401360R", "email": "gcarrasco008@ikasle.ehu.eus"},
        {"id": 13, "name": "DE ALBILLOS EIZAGUIRRE, JAGOBA", "nan": "34348787N", "email": "jdealbillos001@ikasle.ehu.eus"},
        {"id": 14, "name": "DEL MORAL CELAYA OLATZ", "nan": "79298851A", "email": "odelmoral001@ikasle.ehu.eus"},
        {"id": 15, "name": "ELORZA ELORZA, AMETZ", "nan": "58012206L", "email": "aelorza046@ikasle.ehu.eus"},
        {"id": 16, "name": "ESTEBANEZ GASTON NAHIA", "nan": "58009949Q", "email": "nestebanez004@ikasle.ehu.eus"},
        {"id": 17, "name": "ETXEBERRIA VILLAFAÑEZ, JONE XIAO", "nan": "79143143M", "email": "jetxeberria027@ikasle.ehu.eus"},
        {"id": 18, "name": "FERNÁNDEZ DE ARANGUIZ VIDAURRE, LAURA", "nan": "53981456L", "email": "lfernandezdear001@ikasle.ehu.eus"},
        {"id": 19, "name": "GALICIA VICENTE, VICTOR", "nan": "20233023S", "email": "vgalicia001@ikasle.ehu.eus"},
        {"id": 20, "name": "GANUZA SANCHEZ, XABIER MIKEL", "nan": "73468162K", "email": "xganuza002@ikasle.ehu.eus"},
        {"id": 21, "name": "GARATEA ANSOTEGUI, JAVIER", "nan": "79176390V", "email": "jgaratea002@ikasle.ehu.eus"},
        {"id": 22, "name": "GOICOECHEA LABAYEN, ANE", "nan": "73422151X", "email": "agoicoechea048@ikasle.ehu.eus"},
        {"id": 23, "name": "GOICOECHEA SARACHAGA, ARANTZAZU", "nan": "79436954Z", "email": "agoicoechea049@ikasle.ehu.eus"},
        {"id": 24, "name": "GOMEZ PEROSTERENA, UNAI", "nan": "72596846Z", "email": "ugomez030@ikasle.ehu.eus"},
        {"id": 25, "name": "GUTIERREZ UNIBASO, PEIO", "nan": "79077280Z", "email": "pgutierrez032@ikasle.ehu.eus"},
        {"id": 26, "name": "GUTIEZ RUIZ, JON", "nan": "79113453P", "email": "jgutiez002@ikasle.ehu.eus"},
        {"id": 27, "name": "HIERRO PASTOR, EIDER", "nan": "58007875N", "email": "ehierro006@ikasle.ehu.eus"},
        {"id": 28, "name": "ISUSI GÓMEZ, NEREA", "nan": "73281139B", "email": "nisusi005@ikasle.ehu.eus"},
        {"id": 29, "name": "JAUREGI ORTEGA, LOREA", "nan": "16102610B", "email": "ljauregi006@ikasle.ehu.eus"},
        {"id": 30, "name": "LARA MURUAMENDIARAZ, NAIARA", "nan": "58019324F", "email": "nlara003@ikasle.ehu.eus"},
        {"id": 31, "name": "LEÑENA ERRASTI, ANE", "nan": "72596329A", "email": "alenena001@ikasle.ehu.eus"},
        {"id": 32, "name": "LIZARRAGA PEREZ, IBON", "nan": "79239801V", "email": "ilizarraga015@ikasle.ehu.eus"},
        {"id": 33, "name": "LÓPEZ DE URALDE PEÑA, EGOITZ", "nan": "58009196E", "email": "elopezdeuralde003@ikasle.ehu.eus"},
        {"id": 34, "name": "LOPEZ SUAREZ, LANDER", "nan": "79181030B", "email": "llopez165@ikasle.ehu.eus"},
        {"id": 35, "name": "MARIÑO CALZADA, IMANOL", "nan": "58017988M", "email": "imarino005@ikasle.ehu.eus"},
        {"id": 36, "name": "MOLERES GUTIERREZ, LUKA", "nan": "79364052E", "email": "lmoleres001@ikasle.ehu.eus"},
        {"id": 37, "name": "MONASTERIO URIARTE, MAIALEN", "nan": "79298735W", "email": "mmonasterio009@ikasle.ehu.eus"},
        {"id": 38, "name": "OCA GONZÁLEZ, ARETX", "nan": "46374159H", "email": "aoca005@ikasle.ehu.eus"},
        {"id": 39, "name": "QUINTANA ANGULO, AINTZANE", "nan": "79124818B", "email": "aquintana033@ikasle.ehu.eus"},
        {"id": 40, "name": "RODRIGUEZ SAEZ DE VITERI, IBON", "nan": "58060633P", "email": "irodriguez282@ikasle.ehu.eus"},
        {"id": 41, "name": "RUIZ GOMEZ, MAURO", "nan": "79077028S", "email": "mruiz183@ikasle.ehu.eus"},
        {"id": 42, "name": "SAENZ-AZKUNAGA URIBARRI, DANEL", "nan": "44349979E", "email": "dsaenzazkunaga001@ikasle.ehu.eus"},
        {"id": 43, "name": "SANTE INSUA ALVARO", "nan": "16096227E", "email": "asante001@ikasle.ehu.eus"},
        {"id": 44, "name": "SANTOS ZELAIA-ZUGADI, JONE", "nan": "79138217R", "email": "jsantos043@ikasle.ehu.eus"},
        {"id": 45, "name": "SUAREZ RUIZ, DIEGO", "nan": "72857065B", "email": "dsuarez006@ikasle.ehu.eus"},
        {"id": 46, "name": "SUSO ENCINAS, NORA", "nan": "79144157F", "email": "nsuso003@ikasle.ehu.eus"},
        {"id": 47, "name": "TATO MORGADO, ADRIÁN", "nan": "79077966X", "email": "atato002@ikasle.ehu.eus"},
        {"id": 48, "name": "TREBIÑO ARTETXE, MAIDER", "nan": "58064205S", "email": "mtrebino001@ikasle.ehu.eus"},
        {"id": 49, "name": "UBERUAGA OARBEASCOA, ANER", "nan": "79174180S", "email": "auberuaga002@ikasle.ehu.eus"},
        {"id": 50, "name": "UNDABARRENA LOIZAGA, ZIHARA", "nan": "46366436T", "email": "zundabarrena001@ikasle.ehu.eus"},
        {"id": 51, "name": "VAZQUEZ ARZA, ANDONI", "nan": "79423733H", "email": "avazquez092@ikasle.ehu.eus"},
        {"id": 52, "name": "OTADUY GARITAONANDIA, GARAZI", "nan": "79226386B", "email": "gotaduy002@ikasle.ehu.eus"},
    ]
}

def sanitize_name_for_folder(name_str):
    clean_name = name_str.strip().lower()
    if "," in clean_name:
        parts = clean_name.split(',')
        surnames_part = parts[0].strip()
        name_part = parts[1].strip()
        clean_name = f"{surnames_part}_{name_part}"
    clean_name = re.sub(r'\s+', '_', clean_name)
    nfkd_form = unicodedata.normalize('NFKD', clean_name)
    return "".join([c for c in nfkd_form if not unicodedata.combining(c)])

def format_display_title(name_str):
    if "," in name_str:
        parts = name_str.split(',')
        surnames = parts[0].strip().title()
        name = parts[1].strip().title()
        return f"{name}, {surnames}"
    else:
        return name_str.title()

def create_student_files():
    if os.path.exists(BASE_DIR):
        print(f"--- Deleting existing '{BASE_DIR}' folder for a clean rebuild. ---")
        shutil.rmtree(BASE_DIR)
    os.makedirs(BASE_DIR)
    
    global_counter = 1
    
    print("--- Starting File and Folder Generation ---")
    for degree, students in student_data.items():
        print(f"\nProcessing Degree: {degree}")
        
        for sublist_counter, student in enumerate(students, 1):
            sanitized_name = sanitize_name_for_folder(student["name"])
            folder_name = f"{global_counter:02d}_{sublist_counter:02d}_{sanitized_name}"
            folder_path = os.path.join(BASE_DIR, folder_name)
            os.makedirs(folder_path, exist_ok=True)
            
            image_filename = f"{student['id']:02d}_{sanitized_name}.jpg"
            image_path = f"../../ikasleak_2025_2026_irudiakin/{image_filename}"
            
            banner_color = DEGREE_COLORS.get(degree, "#333333")
            display_title = format_display_title(student["name"])

            # --- THE ONLY CHANGE IS HERE: 'image' is now at the top level ---
            file_content = f"""---
title: "{display_title}"
image: "{image_path}"
title-block-banner: "{banner_color}"
student:
  name: "{student['name']}"
  global_id: {global_counter}
  sublist_id: {sublist_counter}
  nan: "{student['nan']}"
  email: "{student['email']}"
  degree: "{degree}"

format:
  html:
    template-partials:
      - ../../_partials/title-block.html    # exact name, do not change
    css: ../../styles.css
    toc: false
---

This is the student’s page body. Add any per-student content here (biography, links, etc.).


### Kalifikazioak (Grades)
  
- **1. Ebaluazioa:** 
- **2. Ebaluazioa:** 
- **Ariketak:** 
- **Finala:** 

---

### Oharrak (Comments)

- 

---

### Kontsultak (Meetings/Questions)

- **Data:** 
  - **Gaia:** 
  - **Oharrak:** 
"""
            file_path = os.path.join(folder_path, "index.qmd")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(file_content)

            print(f"  [OK] Created: {file_path}")
            global_counter += 1
            
    print("\n--- Script Finished Successfully ---")
    print(f"Total students processed: {global_counter - 1}")

if __name__ == "__main__":
    create_student_files()