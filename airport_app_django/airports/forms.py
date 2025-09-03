from django import forms

# Validaciones adicionales para los codigos IATA

class AiportDistanceForm(forms.Form):
    aeropuerto_origen = forms.CharField(
        max_length=3,
        min_length=3,
        widget=forms.TextInput(attrs={ # AStributos HTML para el input
            'class': 'form-control',
            'placeholder': 'EJ: BOG',
            'pattern': '[A-Z]{3}',
            'title': 'Ingrese codigo IATA de 3 letras'
        }),
        label='Aeropuerto de Origen (Codigo IATA)'
    )
    
    aeropuerto_destino = forms.CharField(
        max_length=3,
        min_length=3,
        widget=forms.TextInput(attrs={ # AStributos HTML para el input
            'class': 'form-control',
            'placeholder': 'EJ: BOG',
            'pattern': '[A-Z]{3}',
            'title': 'Ingrese codigo IATA de 3 letras'
        }),
        label='Aeropuerto de Origen (Codigo IATA)'
    )
    
    def clean_aeropuerto_origen(self): # Validar que el codigo contenga solo letras
        codigo = self.cleaned_data['aeropuerto_origen'].upper()
        if not codigo.isalpha(): # Solo letras
            raise forms.ValidationError('El codigo debe contener solo letras.')
        return codigo
    
    def clean_aeropuerto_destino(self): # Validar que el codigo contenga solo letras
        codigo = self.cleaned_data['aeropuerto_origen'].upper()
        if not codigo.isalpha(): # Solo letras
            raise forms.ValidationError('El codigo debe contener solo letras.')
        return codigo