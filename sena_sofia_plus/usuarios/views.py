from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render
from django.views.generic import TemplateView

from usuarios.models import Usuario

from django

def dashboard(request):
    template = loader.get_template('dashboard.html')
    return HttpResponse(template.render({}, request))

def saludar(request):
    template = loader.get_template('saludar.html')
    return HttpResponse(template.render({}, request))

# Vista para listar todos los usuarios de la base de datos
def listar_usuarios(request):
    template = loader.get_template('usuarios.html')
    usuarios = Usuario.objects.all().values()

    context = {    #puente entre la vista y la plantilla
        'usuarios_html': usuarios
    }

    return HttpResponse(template.render(context, request))
    
# mostrar la infromacion del usuario en detalle 
def detalle_usuario(request, usuario_id):
    template = loader.get_template('detalle_usuario.html')
    usuario = Usuario.objects.get(id=usuario_id)

    context = {
        'usuario_html': usuario
    }

    return HttpResponse(template.render(context, request))    

#Vista del panel principal 

class DashboardView(TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = "Panel Principal"
        context['total_usuarios'] = Usuario.objects.count()
        context['usuarios_activos'] =  Usuario.objects.filter(estado=True).count()
        context['usuarios_inactivos'] =  Usuario.objects.filter(estado=False).count() 
        context['usuarios_recientes'] = Usuario.objects.all().count()  # Reemplaza con la lógica para obtener el total de aprendices
        return context