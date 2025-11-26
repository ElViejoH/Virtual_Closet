import cv2
import numpy as np

def procesar_prenda_completo(image_path):
    """
    Ejecuta el pipeline de visión artificial sobre una imagen y devuelve la categorización.
    
    Args:
        image_path (str): Ruta al archivo de imagen de la prenda.
        
    Returns:
        dict: Un diccionario con las categorías y valores extraídos.
    """
    
    # --- CARGAR IMAGEN ---
    img_bgr = cv2.imread(image_path)
    
    if img_bgr is None:
        return {"error": f"Error: No se encontró la imagen en '{image_path}'."}

    # Convertir a escala de grises
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # --- PASO 1: SEGMENTACIÓN (OTSU) ---
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    val, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    kernel = np.ones((5,5), np.uint8)
    thresh_clean = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=2)
    
    # --- PASO 2: GEOMETRÍA (BOUNDING BOX & RATIO) ---
    contours, _ = cv2.findContours(thresh_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    ratio = 0
    label_tipo = "Desconocido"
    center_x, center_y = img_bgr.shape[1]//2, img_bgr.shape[0]//2
    
    if contours:
        c = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(c)
        
        ratio = h / float(w)
        
        # Clasificación geométrica (simplificada)
        if ratio < 0.9:
            label_tipo = "Calzado/Accesorio"
        elif 0.9 <= ratio < 1.3:
            label_tipo = "Camiseta/Top"
        else:
            label_tipo = "Pantalón/Vestido"
            
        center_x, center_y = x + w//2, y + h//2
    
    
    # --- PASO 3: TEXTURA (LAPLACIANO) ---
    half_size = 100
    y1 = max(0, center_y - half_size)
    y2 = min(img_bgr.shape[0], center_y + half_size)
    x1 = max(0, center_x - half_size)
    x2 = min(img_bgr.shape[1], center_x + half_size)
    
    texture_roi = gray[y1:y2, x1:x2]
    
    laplacian_var = 0
    label_material = "No Analizado"
    
    if texture_roi.size > 0:
        laplacian_var = cv2.Laplacian(texture_roi, cv2.CV_64F).var()
        # Clasificación de textura (simplificada)
        label_material = "Liso (Algodón/Seda)" if laplacian_var < 100 else "Texturizado (Lana/Denim)"
    
    
    # --- PASO 4: COLOR (COLOR DOMINANTE - PROMEDIO) ---
    # Convertir a HSV y usar la máscara para obtener píxeles
    img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    mask_bool = thresh_clean > 0
    pixels_prenda = img_hsv[mask_bool]
    
    color_dominante = "Indefinido"
    if len(pixels_prenda) > 0:
        # Calcular el color promedio en HSV
        avg_hsv = np.mean(pixels_prenda, axis=0)
        
        # Mapeo simple de Hue (0-179 en OpenCV) a color
        h = avg_hsv[0]
        if (h <= 5) or (h >= 165):
            color_dominante = "Rojo"
        elif (h > 5) and (h <= 22):
            color_dominante = "Naranja"
        elif (h > 22) and (h <= 38):
            color_dominante = "Amarillo"
        elif (h > 38) and (h <= 75):
            color_dominante = "Verde"
        elif (h > 75) and (h <= 130):
            color_dominante = "Azul"
        elif (h > 130) and (h <= 165):
            color_dominante = "Morado"
            
        # Revisión de blanco/negro/gris (basado en Saturation/Value)
        s = avg_hsv[1]
        v = avg_hsv[2]
        
        if v < 50:
            color_dominante = "Negro"
        elif s < 30 and v > 200:
            color_dominante = "Blanco"
        elif s < 30:
            color_dominante = "Gris"


    # --- RETORNAR RESULTADOS ---
    return {
        "success": True,
        "path": image_path,
        "type": label_tipo,
        "material": label_material,
        "color": color_dominante,
        "ratio": round(ratio, 2),
        "laplacian_var": round(laplacian_var, 2)
    }