from .models import Personagem
from django import forms


class PersonagemForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = "__all__"
        labels = {
            "nome_do_personagem": "Nome do Personagem",
            "usuarios": "Usuário",
            "selecionar_atributos": "Atributo Primário",
            "inteligencia": "Inteligência",
            "forca": "Força",
            "agilidade": "Agilidade",
        }
        
        def clean(self):
            cleaned_data = super().clean()
            
            inteligencia = cleaned_data.get("inteligencia") or 0
            forca = cleaned_data.get("forca") or 0
            agilidade = cleaned_data.get("agilidade") or 0
            
            total = inteligencia + forca + agilidade
            
            if total > 10:
                raise forms.ValidationError(
                    "Você só pode distribuir 10 pontos"
                )
            return cleaned_data