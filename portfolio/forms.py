
from django import forms
from .models import Projet, Experience


class ProjetForm(forms.ModelForm):

    class Meta:
        model = Projet

        fields = [
            'nom',
            'description',
            'technologie',
            'competences'
        ]

        widgets = {
            'nom': forms.TextInput(attrs={
                'placeholder': 'Nom du projet',
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Décris ton projet...',
                'rows': 4,
                'class': 'form-control'
            }),

            'technologie': forms.TextInput(attrs={
                'placeholder': 'Python, Django, HTML...',
                'class': 'form-control'
            }),
        }

    def clean_nom(self):
        nom = self.cleaned_data['nom']

        if len(nom.strip()) < 3:
            raise forms.ValidationError(
                "Le nom doit contenir au moins 3 caractères."
            )

        return nom

class ExperienceForm(forms.ModelForm):

    class Meta:
        model = Experience

        fields = [
            'poste',
            'entreprise',
            'description',
            'date_debut',
            'date_fin'
        ]

        widgets = {
            'poste': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Étudiant en Génie Logiciel'
            }),

            'entreprise': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Institut Matemfen'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Décris ton expérience...'
            }),

            'date_debut': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'date_fin': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
