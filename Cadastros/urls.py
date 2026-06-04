from Produtos import views
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
 path('admin/', admin.site.urls),
 path('', views.pagina_inicial, name='home'), # Adicione esta linha (aspas vazias = página inicial)
]
# Permite servir arquivos de mídia no ambiente de desenvolvimento
if settings.DEBUG:
 urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)