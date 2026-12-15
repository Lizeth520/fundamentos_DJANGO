from django.http import HttpResponse
from django.template import loader
from usuarios.models import Usuario


# Vista para listar todos los aprendices de la base de datos
def listar_aprendices(request):
    template = loader.get_template('aprendices.html')
    aprendices = Usuario.objects.filter(id__range=(18, 28)).values()

    context = {  # puente entre la vista y la plantilla
        'aprendices_html': aprendices,
        'total_aprendices': aprendices.count(),
    }

    return HttpResponse(template.render(context, request))


# Vista para mostrar el detalle de un aprendiz
def detalle_aprendiz(request, aprendiz_id):
    template = loader.get_template('detalle_aprendiz.html')
    aprendiz = Usuario.objects.get(id=aprendiz_id)
    context = {
        'aprendiz_html': aprendiz
    }

    return HttpResponse(template.render(context, request))