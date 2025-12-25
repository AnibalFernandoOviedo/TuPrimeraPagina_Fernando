from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Esta ruta maneja el panel de control de Django
    path('admin/', admin.site.urls),
    
    # Esta ruta le dice al proyecto que use las URLs que creamos en la app blog
    path('blog/', include('blog.urls')),
]

# ESTO ES LO MÁS IMPORTANTE PARA EL AVATAR:
# Si estamos en modo desarrollo (DEBUG=True), le decimos a Django
# que permita ver las imágenes guardadas en la carpeta MEDIA.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)