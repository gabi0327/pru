from django.shortcuts import render

# Listas persistentes en memoria
personas_registradas = []


def inicio(request):
    global personas_registradas
    
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        carnet = request.POST.get('carnet', '').strip()
        
        if nombre and carnet:
            nueva_persona = {'nombre': nombre, 'carnet': carnet}
            personas_registradas.append(nueva_persona)
    
    return render(request, 'inicio.html', {'personas': personas_registradas})








from django.shortcuts import render
from django.core.files.storage import default_storage

# Listas en memoria


from django.shortcuts import render
from django.core.files.base import ContentFile
import base64

fotos_subidas = []  # Lista global para almacenar imágenes en memoria

def foto(request):
    global fotos_subidas

    if request.method == 'POST' and 'foto' in request.FILES:
        nueva_foto = request.FILES['foto']
        
        # Convertir la imagen a base64 para almacenarla en memoria
        imagen_bytes = nueva_foto.read()
        imagen_base64 = base64.b64encode(imagen_bytes).decode('utf-8')
        
        # Guardar en el arreglo (sin tocar el filesystem)
        fotos_subidas.append({
            'name': nueva_foto.name,
            'data': f"data:{nueva_foto.content_type};base64,{imagen_base64}"
        })

    return render(request, 'foto.html', {'fotos': fotos_subidas})


def admin(request):
    global personas_registradas, fotos_subidas
    
    # Nombre exacto de la imagen que quieres como fondo (ej: "mi-fondo.jpg")
    nombre_fondo = "o.jpg"  # Cambia esto al nombre real de tu imagen
    
    # Busca la imagen en el arreglo
    fondo = next(
        (foto for foto in fotos_subidas if nombre_fondo.lower() in foto['name'].lower()),
        None
    )
    
    return render(request, 'admin.html', {
        'personas': personas_registradas,
        'fotos': fotos_subidas,
        'fondo_pantalla': fondo['data'] if fondo else None,
        'nombre_fondo': fondo['name'] if fondo else None  # Pasamos también el nombre
    })



def p(request):    
    return render(request, 'p.html')




# views.py
# views.py