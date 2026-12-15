from django import forms
from .models import Usuario

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = [
            'documento',
            'nombre',
            'apellido',
            'correo',
            'telefono',
            'direccion', 
            'estado',
        ]

#Etiquetas que muestran el HTML en el formulario

        labels = {
            'documento': 'Número de Documento',
            'nombre': 'Nombres',
            'apellido': 'Apellidos',
            'correo': 'Correo Electrónico Personal',
            'telefono': 'Teléfono/Celular',
            'direccion': 'Dirección',
            'estado': 'Estado',
        }

#Widgets o artefactos para personalizar los campos del formulario

        widgets = {
            'documento': forms.TextInput(attrs= {
                'class': 'form-control',
                'placeholder': 'Ej: 1234567890',
            }),

            'nombre': forms.TextInput(attrs=
                {'class': 'form-control',
                 'placeholder': 'Ej: Juan',
            }),

            'apellido': forms.TextInput(attrs={
                'class': 'form-control',
                 'placeholder': 'Ej: Pérez',
            }),

            'correo': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: juan.perez@example.com',
            }),

            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 3001234567',
            }),

            'direccion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Calle 123 # 45-67',
            }),

            'estado': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'role': 'switch',
            }),
        }

#Validacion personalizada en el servidor para asegurar solo digitos 

    def clean_documento(self):
        documento = self.cleaned_data.get('documento')
        if documento and not documento.isdigit():
            raise forms.ValidationError("El número de documento debe contener solo dígitos.")
        return documento

    def clean_telefono(self):
        telefono = self.cleaned_data.get('telefono')
        if telefono and not telefono.isdigit():
            raise forms.ValidationError("El número de teléfono debe contener solo dígitos.")
        return telefono