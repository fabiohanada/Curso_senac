from django.http import HttpResponse

def pagina_inicial(request):
    return HttpResponse("<h1>Bem-vindo ao Sistema de Cadastros!</h1>")