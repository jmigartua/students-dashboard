import os
import re
from PIL import Image
import unicodedata

# --- Configuration ---
# The folder where your original .gif images are stored.
IMAGE_FOLDER = "ikasleak_2025_2026_irudiakin"

# --- Consolidated Student Data ---
# A single list of all students in the exact order they appear in the HTML.
# Each entry contains the original list number ('id') and their name.
ALL_STUDENTS = [
    # Gradu Bikoitza: Fisika + Ingeniaritza Elektronikoa (10 students)
    {"id": 1, "name": "ARRIAGA ARIZMENDI, JULEN"},
    {"id": 2, "name": "GALLASTEGI VALENCIANO, DANEL"},
    {"id": 3, "name": "GALLEGO BEREZIARTUA, AITOR"},
    {"id": 4, "name": "GUTIERREZ URIA, ASIER"},
    {"id": 5, "name": "LAMIKIZ ARTETXE, ANNE"},
    {"id": 6, "name": "LARREA ARNAIZ, UNAI"},
    {"id": 7, "name": "NUÑEZ FERNANDEZ, ALAIA"},
    {"id": 8, "name": "QUINCOCES ORBEA, ENERITZ"},
    {"id": 9, "name": "SALAS PEREDA, HUGO"},
    {"id": 10, "name": "VIAN MENEZO, AIMAR"},

    # Ingeniaritza Elektronikoko Gradua (1 student)
    {"id": 1, "name": "LEGARRETA VALLE, UNAX"},

    # Fisikako Gradua (52 students)
    {"id": 1, "name": "ALBISU VILLANUEVA, BEÑAT"},
    {"id": 2, "name": "ALONSO ODRIOZOLA, ANER"},
    {"id": 3, "name": "ARBERAS LARRÍNAGA, BEÑAT"},
    {"id": 4, "name": "ARRIAGA SAINZ-MAZA, GARAZI"},
    {"id": 5, "name": "BARRENETXEA SANTIAGO, MARKEL"},
    {"id": 6, "name": "BELASKO ITURBE, KUNTZE"},
    {"id": 7, "name": "BELAUSTEGI EIZAGIRRE, UGAITZ"},
    {"id": 8, "name": "BILBAO ESCOBAR, XABIER"},
    {"id": 9, "name": "BIRDU URSACHI, IULIA"},
    {"id": 10, "name": "BLANCO ARRIZABALAGA, IKER"},
    {"id": 11, "name": "CALVO BERGAZ, ANE YU"},
    {"id": 12, "name": "CARRASCO GUERRERO, GONZALO"},
    {"id": 13, "name": "DE ALBILLOS EIZAGUIRRE, JAGOBA"},
    {"id": 14, "name": "DEL MORAL CELAYA OLATZ"},
    {"id": 15, "name": "ELORZA ELORZA, AMETZ"},
    {"id": 16, "name": "ESTEBANEZ GASTON NAHIA"},
    {"id": 17, "name": "ETXEBERRIA VILLAFAÑEZ, JONE XIAO"},
    {"id": 18, "name": "FERNÁNDEZ DE ARANGUIZ VIDAURRE, LAURA"},
    {"id": 19, "name": "GALICIA VICENTE, VICTOR"},
    {"id": 20, "name": "GANUZA SANCHEZ, XABIER MIKEL"},
    {"id": 21, "name": "GARATEA ANSOTEGUI, JAVIER"},
    {"id": 22, "name": "GOICOECHEA LABAYEN, ANE"},
    {"id": 23, "name": "GOICOECHEA SARACHAGA, ARANTZAZU"},
    {"id": 24, "name": "GOMEZ PEROSTERENA, UNAI"},
    {"id": 25, "name": "GUTIERREZ UNIBASO, PEIO"},
    {"id": 26, "name": "GUTIEZ RUIZ, JON"},
    {"id": 27, "name": "HIERRO PASTOR, EIDER"},
    {"id": 28, "name": "ISUSI GÓMEZ, NEREA"},
    {"id": 29, "name": "JAUREGI ORTEGA, LOREA"},
    {"id": 30, "name": "LARA MURUAMENDIARAZ, NAIARA"},
    {"id": 31, "name": "LEÑENA ERRASTI, ANE"},
    {"id": 32, "name": "LIZARRAGA PEREZ, IBON"},
    {"id": 33, "name": "LÓPEZ DE URALDE PEÑA, EGOITZ"},
    {"id": 34, "name": "LOPEZ SUAREZ, LANDER"},
    {"id": 35, "name": "MARIÑO CALZADA, IMANOL"},
    {"id": 36, "name": "MOLERES GUTIERREZ, LUKA"},
    {"id": 37, "name": "MONASTERIO URIARTE, MAIALEN"},
    {"id": 38, "name": "OCA GONZÁLEZ, ARETX"},
    {"id": 39, "name": "QUINTANA ANGULO, AINTZANE"},
    {"id": 40, "name": "RODRIGUEZ SAEZ DE VITERI, IBON"},
    {"id": 41, "name": "RUIZ GOMEZ, MAURO"},
    {"id": 42, "name": "SAENZ-AZKUNAGA URIBARRI, DANEL"},
    {"id": 43, "name": "SANTE INSUA ALVARO"},
    {"id": 44, "name": "SANTOS ZELAIA-ZUGADI, JONE"},
    {"id": 45, "name": "SUAREZ RUIZ, DIEGO"},
    {"id": 46, "name": "SUSO ENCINAS, NORA"},
    {"id": 47, "name": "TATO MORGADO, ADRIÁN"},
    {"id": 48, "name": "TREBIÑO ARTETXE, MAIDER"},
    {"id": 49, "name": "UBERUAGA OARBEASCOA, ANER"},
    {"id": 50, "name": "UNDABARRENA LOIZAGA, ZIHARA"},
    {"id": 51, "name": "VAZQUEZ ARZA, ANDONI"},
    {"id": 52, "name": "OTADUY GARITAONANDIA, GARAZI"},
]

def sanitize_name(name_str):
    """Cleans the student name and formats it for a filename."""
    name_str = name_str.strip().lower()
    
    surnames = []
    name = ""

    if "," in name_str:
        parts = name_str.split(',')
        surnames_part = parts[0].strip()
        name_part = parts[1].strip()
        surnames = re.split(r'\s+', surnames_part)
        name = [name_part]
    else:
        # If no comma, assume the last word is the name
        parts = re.split(r'\s+', name_str)
        surnames = parts[:-1]
        name = parts[-1:]

    # Combine, replace multiple spaces, and join with underscores
    full_name_parts = surnames + name
    clean_name = "_".join(part for part in full_name_parts if part)
    
    # Remove accents/diacritics for better filename compatibility
    nfkd_form = unicodedata.normalize('NFKD', clean_name)
    return "".join([c for c in nfkd_form if not unicodedata.combining(c)])

def process_all_images():
    """Processes all students, renaming and converting their images based on sequential order."""
    
    # Loop through the master list with an index (0, 1, 2, ...)
    for sequential_index, student_data in enumerate(ALL_STUDENTS):
        
        original_list_id = student_data["id"]
        student_name = student_data["name"]
        
        # The source filename is based on the sequential index (00, 01, 02, ...)
        original_filename = f"svuw0000 ({sequential_index:02d}).gif"
        original_filepath = os.path.join(IMAGE_FOLDER, original_filename)
        
        # The new filename is based on the student's original list number
        new_id_str = f"{original_list_id:02d}"
        new_filename_base = sanitize_name(student_name)
        new_filename = f"{new_id_str}_{new_filename_base}.jpg"
        new_filepath = os.path.join(IMAGE_FOLDER, new_filename)
        
        # Check if the original file exists
        if not os.path.exists(original_filepath):
            print(f"⚠️  WARNING: Source file not found: {original_filepath}")
            continue
            
        # Convert and save the image
        try:
            with Image.open(original_filepath) as img:
                # Convert to RGB to handle palette-based GIFs and ensure JPG compatibility
                rgb_im = img.convert('RGB')
                rgb_im.save(new_filepath)
                print(f"✅  SUCCESS: {original_filename}  ->  {new_filename}")
        except Exception as e:
            print(f"❌  ERROR processing file {original_filename}: {e}")

if __name__ == "__main__":
    print("Starting student image renaming and conversion process...")
    print(f"Looking for images in folder: '{IMAGE_FOLDER}/'")
    
    if not os.path.isdir(IMAGE_FOLDER):
        print(f"\n❌ FATAL ERROR: The directory '{IMAGE_FOLDER}' does not exist.")
        print("Please create it and place your original .gif files inside.")
    else:
        process_all_images()
        print("\nScript finished.")